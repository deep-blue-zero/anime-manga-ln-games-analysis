"""U11 draft 0.6: splice revision notes into the regenerated derived drafts and align the
discrimination-matrix cells that restate claims the 0.6 fixes changed.
Usage: derived_06.py <drafts_dir> <regen_dir>"""
import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(sys.argv[1])
G = Path(sys.argv[2])


def sha(b):
    return hashlib.sha256(b).hexdigest()[:12]


REC = "`LOGH_MACRP_01_U11_DISPOSITION_RECORD.md`"
PRIOR = (
    "**Revision 0.2 (after review).**",
    "**Revision 0.3 (after the U4 review).**",
    "**Revision 0.4 (after the U5 targeted source review).**",
    "**Revision 0.5 (after the U8 targeted source review).**",
)
NOTE = {
    "DIRECTED_RELATIONSHIP_TABLE": "**Revision 0.6 (after the U11 coverage review).** Regenerated mechanically, with the same generator, from the models after the U11 draft 0.6 fixes. Twelve rows differ from 0.5 (Reinhard → Annerose; Hilda → Reinhard; Reinhard → Hilda; Kircheis → Reinhard; Reinhard → Kircheis, alive and dead; Oberstein → Lang; Oberstein → Reinhard; Reinhard → Oberstein; Kircheis → Oberstein; Reinhard → Yang; Kircheis → enemies). Eight rows are new: a Reinhard → Reuenthal row from the Reinhard model, beside the existing one from the Reuenthal model, and seven rows in new dyads (Oberstein → Annerose; Oberstein → Ferner; Hilda → Kircheis; Hilda → Oberstein; Hilda → Reuenthal; Reinhard → his father; Kircheis → Yang and Julian). No row is removed. Each changed or new row carries its model's `[0.6 ...]` note. See " + REC + ".",
    "JAPANESE_REGISTER_MATRICES": "**Revision 0.6 (after the U11 coverage review).** Regenerated mechanically, with the same generator, from the models after the U11 draft 0.6 fixes. The voice blocks of the four U11 subjects differ from 0.5 (Hilda, Kircheis, Oberstein, Reinhard); no other block changes. Changed items carry their model's `[0.6 ...]` note. See " + REC + ".",
}
for name, note in NOTE.items():
    p = D / f"LOGH_MACRP_01_{name}.md"
    cur = p.read_text(encoding="utf-8")
    revs = []
    for tag in PRIOR:
        i = cur.index(tag)
        revs.append(cur[i:cur.index("\n", i)])
    new = (G / p.name).read_text(encoding="utf-8")
    anchor = "\n\n**How to read it.**" if name == "DIRECTED_RELATIONSHIP_TABLE" else "\n\n**Medium limit.**"
    assert new.count(anchor) == 1, name
    new = new.replace(anchor, "\n\n" + "\n\n".join(revs + [note]) + anchor)
    assert "\r" not in new
    old_b = p.read_bytes()
    p.write_bytes(new.encode("utf-8"))
    print(name, sha(old_b), "->", sha(new.encode("utf-8")))

p = D / "LOGH_MACRP_01_DISCRIMINATION_MATRIX.md"
t = p.read_text(encoding="utf-8")
old_b = p.read_bytes()
i = t.index(PRIOR[3])
j = t.index("\n", i)
edits = [
    (t[i:j],
     t[i:j] + "\n\n**Revision 0.6 (after the U11 coverage review).** Six cells that restate models are aligned with their U11 draft 0.6 fixes (Oberstein's interiority access in CG1; Reinhard, two cells, in CG3; Kircheis and Hilda, three cells, in CG4); each carries a `[0.6 ...]` note. See " + REC + "."),
    ("| Almost none after M01 |",
     "| Almost none after M01 for represented feeling; narrated appraisals of his decisions recur (MODEL_OBERSTEIN, interiority warning) [0.6 (U11 R5-F05)] |"),
    ("living advisers have prevailed in bounded form, jointly or with an independent reason (RH-6, 0.2);",
     "living advisers have prevailed in bounded form, jointly or with an independent reason (RH-6, 0.2) [0.6 (U11 R2-F01): the condition is framing, not number: joint advice not to fight or not to lead in person failed, and one adviser alone prevailed when the advice kept his dignity or deferred his aim (RH-6)];"),
    ("| Sharp remark, regret, repair blocked by fresh guilt (RH-2) |",
     "| Sharp remark, regret, repair blocked by fresh guilt (RH-2). From a superior who can harm him while he is powerless (R1): more formal courtesy, the strain showing, vented to Kircheis afterwards (MODEL_REINHARD §3, disposition 4) [0.6 (U11 R1-F02)] |"),
    ("In private he may open with a direct request or a gentle correction, framed in Reinhard's own interest (KH-1) [0.4 (U5 G1-F03)] |",
     "In private he may open with a direct request or a gentle correction, framed in Reinhard's own interest (KH-1) [0.4 (U5 G1-F03)]. In K1, before others: a caveat, or a feigned contrary proposal that draws Reinhard's anger onto himself, then a public apology (KH-1) [0.6 (U11 R3-F13)] |"),
    ("yields where his pride decides (HL-6) [0.4 (U5 G1-F08)] |",
     "yields where his pride decides (HL-6) [0.4 (U5 G1-F08)]. \"Indirect\" is the tone, not always the content: with evidence she states her conclusion and asks him to confirm it (HL-1) [0.6 (U11 R4-F07)] |"),
    ("| Commandeers resources for his life (HL-2) |",
     "| Commandeers resources for his life (HL-2); commits his name in a pledge that binds him against his wish, then apologizes for overstepping (HL-2) [0.6 (U11 R4-F12)] |"),
]
for a, b in edits:
    assert t.count(a) == 1, (t.count(a), a[:70])
    t = t.replace(a, b)
assert "\r" not in t
p.write_bytes(t.encode("utf-8"))
print("DISCRIMINATION_MATRIX", sha(old_b), "->", sha(t.encode("utf-8")))
