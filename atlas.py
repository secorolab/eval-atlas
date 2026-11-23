"""Local dependability-benchmark atlas for the RIG paper. Data lives in db/ as JSON files;
the standalone page in docs/index.html is built from them. Rejected papers are read from
sources/exclusions.md and embedded in the same page.

  python3 atlas.py check            validate every entry and gap against db/vocab.json
  python3 atlas.py stats            coverage counts used by the paper's gap texts
  python3 atlas.py new <id>         write a blank search candidate to db/entries/<id>.json
  python3 atlas.py fmt              rewrite all db files in the house layout
  python3 atlas.py export           check, then embed the data in docs/index.html

db/entries/<id>.json   one benchmark, challenge, competition or search candidate per file
db/gaps/<id>.json      one finding per file; "links" maps a name in the body to an entry id or a URL
db/vocab.json          tag labels and the dependability assessment rubric
db/meta.json           "updated" (shown on the page) and "last_sweep" (next literature search date)

This is a local fork for the paper. The upstream Eval Atlas remote has been removed from this clone.
"""
import json, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).parent
DB = ROOT / "db"
PAGES = [ROOT / "docs" / "index.html", ROOT / "site" / "rig-benchmarks.html"]

FIELDS = ["id", "name", "kind", "status", "url", "cite", "venue", "summary", "numbers",
          "domain", "setting", "fidelity", "variation", "measures", "criterion", "props", "why"]
TAGS = ["domain", "fidelity", "variation", "measures"]
PROPS = ["safety", "reliability", "robustness", "resilience"]
RATING = re.compile(r"^(explicit|indirect|proxy|absent|unassessed)(?:\s+\([^)]+\))?$")
GAP_FIELDS = ["id", "order", "title", "body", "map", "links"]

def base_rating(v):
    return str(v).split(" (")[0]


def load(kind):
    return [json.loads(p.read_text()) for p in sorted((DB / kind).glob("*.json"))]

def vocab():
    return json.loads((DB / "vocab.json").read_text())

def meta():
    return json.loads((DB / "meta.json").read_text())

def exclusions():
    """Parse the append-only exclusions log into structured page data."""
    path = ROOT / "sources" / "exclusions.md"
    if not path.exists():
        return []
    text = re.sub(r"```.*?```", "", path.read_text(), flags=re.S)
    out, seen = [], set()
    for block in re.split(r"(?m)^##\s+", text)[1:]:
        lines = block.splitlines()
        title = lines[0].strip()
        if not title or title in ("Template", "Records") or title.startswith("_"):
            continue
        fields = {}
        for line in lines[1:]:
            m = re.match(r"\s*-\s+\*\*(.+?):\*\*\s*(.*)$", line)
            if m:
                fields[m.group(1).strip()] = m.group(2).strip()
        if fields.get("Decision", "").lower() != "exclude":
            continue
        author_year = fields.get("Authors / year", "")
        year = re.search(r"\b(?:19|20)\d{2}\b", author_year)
        base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:48] or "excluded"
        ident, n = base, 2
        while ident in seen:
            ident, n = f"{base}-{n}", n + 1
        seen.add(ident)
        out.append({
            "id": ident,
            "title": title,
            "authors": author_year,
            "year": year.group(0) if year else "",
            "url": fields.get("URL / DOI", ""),
            "found_via": fields.get("Found via", ""),
            "query": fields.get("Query / source", ""),
            "failed_gate": fields.get("Failed gate", ""),
            "reason": fields.get("Reason", ""),
            "evidence": fields.get("Evidence / quote", ""),
            "screened": fields.get("Screened", ""),
            "notes": fields.get("Notes", ""),
        })
    return out

def dump(obj, order):
    """One key per line, values on a single line, so a diff shows exactly which field changed."""
    lines = [f" {json.dumps(k)}: {json.dumps(obj[k], ensure_ascii=False)}" for k in order if k in obj]
    return "{\n" + ",\n".join(lines) + "\n}\n"


def check():
    labels = vocab()["labels"]
    entries, gaps, errs = load("entries"), load("gaps"), []
    ids = {e["id"] for e in entries}
    for p, e in zip(sorted((DB / "entries").glob("*.json")), entries):
        where = p.name
        if p.stem != e.get("id"): errs.append(f"{where}: id {e.get('id')!r} does not match the file name")
        missing = [f for f in FIELDS if f not in e]
        extra = [f for f in e if f not in FIELDS]
        if missing: errs.append(f"{where}: missing {missing}")
        if extra: errs.append(f"{where}: unknown fields {extra}")
        for f in TAGS:
            for v in e.get(f, []):
                if v not in labels[f]: errs.append(f"{where}: {f} {v!r} is not in vocab")
        for f in ("kind", "status", "criterion", "setting"):
            if e.get(f) not in labels[f]: errs.append(f"{where}: {f} {e.get(f)!r} is not in vocab")
        props = e.get("props", {})
        if sorted(props) != sorted(PROPS): errs.append(f"{where}: props must be exactly {PROPS}")
        for f, v in props.items():
            if not isinstance(v, str) or not RATING.match(v): errs.append(f"{where}: bad {f} rating {v!r}")
        if not isinstance(e.get("why"), dict): errs.append(f"{where}: why must be an object")
        if not str(e.get("url", "")).startswith("http"): errs.append(f"{where}: url missing")
    for g in gaps:
        where = f"gaps/{g.get('id')}.json"
        for n, target in g.get("links", {}).items():
            if n not in g["body"]: errs.append(f"{where}: link name {n!r} does not appear in the body")
            if not target.startswith("http") and target not in ids: errs.append(f"{where}: link {n!r} points at unknown entry {target!r}")
    return entries, gaps, errs


def cmd_check():
    entries, gaps, errs = check()
    for e in errs: print(e)
    print(f"{len(entries)} entries, {len(gaps)} findings, {len(exclusions())} exclusions: "
          + ("OK" if not errs else f"{len(errs)} problems"))
    return not errs


def cmd_stats():
    E, _, _ = check()
    c = lambda f: dict(Counter(v for e in E for v in e[f]).most_common())
    rating = lambda f: dict(Counter(str(e["props"][f]).split(" (")[0] for e in E).most_common())
    print("entries:", len(E))
    print("in paper:", sum(e["status"] == "in_paper" for e in E),
          "| search candidates:", sum(e["status"] == "candidate" for e in E),
          "| borderline / manual review:", sum(e["status"] == "borderline" for e in E))
    for f in PROPS:
        print(f + ":", rating(f))
    print("explicit safety:", [e["id"] for e in E if e["props"]["safety"].startswith("explicit")])
    print("explicit robustness:", [e["id"] for e in E if e["props"]["robustness"].startswith("explicit")])
    print("resilience with evidence:", [e["id"] for e in E if base_rating(e["props"]["resilience"]) in ("explicit", "indirect", "proxy")])
    print("unassessed:", [e["id"] for e in E if any(v.startswith("unassessed") for v in e["props"].values())])
    for f in ("kind", "setting", "criterion", "domain", "variation", "measures"):
        print(f + ":", c(f) if f not in ("kind", "setting", "criterion") else dict(Counter(e[f] for e in E)))


def cmd_new(id):
    p = DB / "entries" / f"{id}.json"
    if p.exists(): sys.exit(f"{p} already exists")
    blank = dict(id=id, name="", kind="candidate", status="candidate", url="", cite="", venue="",
                 summary="", numbers="", domain=[], setting="simulation", fidelity=["simulation"],
                 variation=[], measures=[], criterion="unspecified",
                 props={f: "unassessed" for f in PROPS}, why={f: "" for f in PROPS})
    p.write_text(dump(blank, FIELDS))
    print("wrote", p.relative_to(ROOT))


def cmd_fmt():
    for p in (DB / "entries").glob("*.json"): p.write_text(dump(json.loads(p.read_text()), FIELDS))
    for p in (DB / "gaps").glob("*.json"): p.write_text(dump(json.loads(p.read_text()), GAP_FIELDS))


def cmd_export():
    entries, gaps, errs = check()
    if errs:
        for e in errs: print(e)
        sys.exit("not exported: fix the problems above")
    m = meta()
    rejected = exclusions()
    blob = json.dumps({"asof": m["updated"], "vocab": vocab(), "benchmarks": entries,
                       "gaps": gaps, "exclusions": rejected},
                      ensure_ascii=False, separators=(",", ":"))
    blob = blob.replace("</", "<\\/")  # keep the payload from closing the script tag
    for page in [p for p in PAGES if p.exists()]:
        html, n = re.subn(r'(<script id="atlas-data" type="application/json">).*?(</script>)',
                          lambda mm: mm.group(1) + blob + mm.group(2), page.read_text(), count=1, flags=re.S)
        if n != 1: sys.exit(f"atlas-data script tag not found in {page.relative_to(ROOT)}")
        page.write_text(html)
        print(f"{len(entries)} entries, {len(gaps)} findings, {len(rejected)} exclusions, "
              f"updated {m['updated']} -> {page.relative_to(ROOT)}")


if __name__ == "__main__":
    cmds = {"check": cmd_check, "stats": cmd_stats, "fmt": cmd_fmt, "export": cmd_export}
    a = sys.argv[1:]
    if a[:1] == ["new"] and len(a) == 2: cmd_new(a[1])
    elif len(a) == 1 and a[0] in cmds:
        ok = cmds[a[0]]()
        if ok is False: sys.exit(1)
    else: sys.exit(__doc__)
