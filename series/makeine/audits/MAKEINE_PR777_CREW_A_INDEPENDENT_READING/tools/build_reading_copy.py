"""Build compact reading copies (ROUTINE_FAST).
Output: 02_reading/<KEY>/partNN.txt, each ~TARGET chars, split at spine-item boundaries
(or at paragraph boundaries inside very long spine items).
Line format:  === <KEY> sNNN (<href>) ===   then   pNNNN<TAB>text
Full locator = <KEY>:sNNN:pNNNN.  Image markers become [IMG <image file path relative to Crew-A root>].
"""
import sys, os, csv, re

TARGET = 24000


def main(root, key):
    ex = os.path.join(root, "01_extraction", key)
    out = os.path.join(root, "02_reading", key)
    os.makedirs(out, exist_ok=True)
    rows = list(csv.DictReader(open(os.path.join(ex, "spine.tsv"), encoding="utf-8"), delimiter="\t"))
    imgmap = {}
    for r in csv.DictReader(open(os.path.join(ex, "images.tsv"), encoding="utf-8"), delimiter="\t"):
        imgmap[(r["locator"], r["src_attr"])] = r["zip_member"]
    parts, cur, curlen = [], [], 0
    index = []

    def flush():
        nonlocal cur, curlen
        if cur:
            parts.append(cur)
        cur, curlen = [], 0

    for r in rows:
        si = int(r["spine"])
        lines = open(os.path.join(ex, "text", f"s{si:03d}.txt"), encoding="utf-8").read().splitlines()
        header = f"=== {key} s{si:03d} ({r['href']}) ==="
        if curlen > TARGET * 0.6 and curlen + int(r["n_chars"]) > TARGET:
            flush()
        cur.append(header)
        for ln in lines:
            loc, _, text = ln.partition("\t")
            def rep(m):
                zm = imgmap.get((loc, m.group(1)), m.group(1))
                return f"[IMG 01_extraction/{key}/images/{zm.replace('/', '__')}]"
            text = re.sub(r"\[IMG:([^\]]*)\]", rep, text)
            p = loc.split(":")[-1]
            cur.append(f"{p}\t{text}")
            curlen += len(text) + 6
            if curlen > TARGET * 1.3:
                flush()
                cur.append(header + " (continued)")
    flush()
    for i, part in enumerate(parts):
        fn = os.path.join(out, f"part{i:02d}.txt")
        open(fn, "w", encoding="utf-8").write("\n".join(part) + "\n")
        heads = [l for l in part if l.startswith("===")]
        index.append(f"part{i:02d}.txt\t{sum(len(l) for l in part)}\t{heads[0]} .. {heads[-1]}")
    open(os.path.join(out, "INDEX.tsv"), "w", encoding="utf-8").write("\n".join(index) + "\n")
    print(key, len(parts))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
