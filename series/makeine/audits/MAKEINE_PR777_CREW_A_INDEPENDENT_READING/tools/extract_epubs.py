"""Crew A deterministic EPUB extraction (ROUTINE_FAST).

For each EPUB: unzip into 01_extraction/<KEY>/raw/, parse OPF spine, and emit
  - <KEY>/spine.tsv   : spine index, idref, href, media-type, linear, n_paragraphs, n_chars, images
  - <KEY>/text/sNNN.txt : one paragraph per line, prefixed by locator  <KEY>:sNNN:pNNNN<TAB>text
    ruby is rendered as base〘reading〙 (《》 in output are SOURCE characters) so wording and ruby are both preserved.
  - <KEY>/images.tsv : every <img>/<image> reference in reading order with its spine position
Locator scheme: <KEY>:s<spine index, 3 digits>:p<paragraph index within spine item, 4 digits>
Paragraph = each block-level element (<p>, <h1-6>, <div> without block children) with non-empty text.
"""
import sys, os, zipfile, hashlib, re, json, posixpath
from bs4 import BeautifulSoup, NavigableString, Tag

BLOCK = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "div", "li", "blockquote", "td"}


def render(node):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            if c.__class__.__name__ in ("Comment",):
                continue
            out.append(str(c))
        elif isinstance(c, Tag):
            n = c.name.lower() if c.name else ""
            if n == "ruby":
                base = "".join(render_base(x) for x in c.children)
                rt = "".join(x.get_text() for x in c.find_all("rt"))
                out.append(f"{base}〘{rt}〙" if rt else base)
            elif n in ("rt", "rp", "script", "style"):
                continue
            elif n == "br":
                out.append("\n")
            elif n in ("img", "image"):
                src = c.get("src") or c.get("xlink:href") or c.get("href") or ""
                out.append(f"[IMG:{src}]")
            else:
                out.append(render(c))
    return "".join(out)


def render_base(c):
    if isinstance(c, NavigableString):
        return str(c)
    if isinstance(c, Tag) and c.name and c.name.lower() in ("rt", "rp"):
        return ""
    if isinstance(c, Tag):
        return render(c)
    return ""


def blocks(body):
    res = []
    def walk(node):
        for c in node.children:
            if isinstance(c, Tag):
                n = (c.name or "").lower()
                if n in BLOCK and not any((d.name or "").lower() in BLOCK for d in c.find_all(True)):
                    res.append(c)
                elif n in ("img", "svg", "image") :
                    res.append(c)
                else:
                    walk(c)
    walk(body)
    return res


def main(epub, key, outroot):
    od = os.path.join(outroot, key)
    os.makedirs(os.path.join(od, "text"), exist_ok=True)
    z = zipfile.ZipFile(epub)
    bad = z.testzip()
    container = z.read("META-INF/container.xml").decode("utf-8")
    opf_path = re.search(r'full-path="([^"]+)"', container).group(1)
    opf = BeautifulSoup(z.read(opf_path), "xml")
    base = posixpath.dirname(opf_path)
    manifest = {i["id"]: (i["href"], i.get("media-type", ""), i.get("properties", "")) for i in opf.find_all("item")}
    meta = {
        "title": [t.get_text() for t in opf.find_all("title")],
        "creator": [t.get_text() for t in opf.find_all("creator")],
        "publisher": [t.get_text() for t in opf.find_all("publisher")],
        "date": [t.get_text() for t in opf.find_all("date")],
        "language": [t.get_text() for t in opf.find_all("language")],
        "identifier": [t.get_text() for t in opf.find_all("identifier")],
        "page_progression": opf.find("spine").get("page-progression-direction"),
        "zip_crc_first_bad": bad,
        "n_manifest": len(manifest),
        "n_images_manifest": sum(1 for v in manifest.values() if v[1].startswith("image/")),
    }
    spine_rows, img_rows = [], []
    allnorm = hashlib.sha256()
    for si, ir in enumerate(opf.find("spine").find_all("itemref")):
        idref = ir["idref"]
        href, mt, props = manifest[idref]
        full = posixpath.normpath(posixpath.join(base, href))
        raw = z.read(full)
        soup = BeautifulSoup(raw, "lxml")
        body = soup.body or soup
        lines, nchar, imgs = [], 0, []
        for pi, b in enumerate([b for b in blocks(body)]):
            t = render(b) if (b.name or "").lower() not in ("img", "image") else f"[IMG:{b.get('src') or b.get('xlink:href') or ''}]"
            if (b.name or "").lower() == "svg":
                im = b.find(["image", "img"])
                t = f"[IMG:{(im.get('xlink:href') or im.get('href') or im.get('src')) if im else ''}]"
            t = re.sub(r"[ \t\r]+", " ", t).strip().replace("\n", "⏎")
            if not t:
                continue
            loc = f"{key}:s{si:03d}:p{len(lines):04d}"
            lines.append(f"{loc}\t{t}")
            nchar += len(t)
            allnorm.update(re.sub(r"\s+", "", t).encode("utf-8"))
            for m in re.finditer(r"\[IMG:([^\]]*)\]", t):
                src = posixpath.normpath(posixpath.join(posixpath.dirname(full), m.group(1)))
                imgs.append(src)
                img_rows.append((loc, m.group(1), src))
        with open(os.path.join(od, "text", f"s{si:03d}.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + ("\n" if lines else ""))
        spine_rows.append((si, idref, full, mt, ir.get("linear", "yes"), len(lines), nchar, len(imgs)))
    # extract images
    imgdir = os.path.join(od, "images")
    os.makedirs(imgdir, exist_ok=True)
    for name in z.namelist():
        if re.search(r"\.(jpe?g|png|gif|webp|svg)$", name, re.I):
            dst = os.path.join(imgdir, name.replace("/", "__"))
            with open(dst, "wb") as f:
                f.write(z.read(name))
    with open(os.path.join(od, "spine.tsv"), "w", encoding="utf-8") as f:
        f.write("spine\tidref\thref\tmedia_type\tlinear\tn_para\tn_chars\tn_img\n")
        for r in spine_rows:
            f.write("\t".join(map(str, r)) + "\n")
    with open(os.path.join(od, "images.tsv"), "w", encoding="utf-8") as f:
        f.write("locator\tsrc_attr\tzip_member\n")
        for r in img_rows:
            f.write("\t".join(r) + "\n")
    meta["normalized_text_sha256"] = allnorm.hexdigest()
    meta["total_chars"] = sum(r[6] for r in spine_rows)
    meta["n_spine"] = len(spine_rows)
    with open(os.path.join(od, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print(key, meta["n_spine"], meta["total_chars"], meta["n_images_manifest"], bad, meta["title"][:1])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
