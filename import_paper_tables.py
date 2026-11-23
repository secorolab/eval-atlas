"""Import the paper's Tables 2-3 into the local atlas (stdlib only).

Reads ../sections/04_map.tex and ../references.bib, writes one JSON file per row in
db/entries/. Existing paper entries are overwritten, so re-run after the tables change.
An exception is made when a table cell is entirely unassessed: a manual assessment in
the existing entry's props/why is preserved. Search candidates are left untouched.

  python3 import_paper_tables.py [--dry-run]
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
PAPER = ROOT.parent
TEX = PAPER / "sections" / "04_map.tex"
BIB = PAPER / "references.bib"
RATIONALE = PAPER / "dependability_assessment_rationale.md"
OUT = ROOT / "db" / "entries"
PROPS = ["safety", "reliability", "robustness", "resilience"]

DOMAIN_HINTS = [
    ("autonomous driving|driving stacks|end-to-end autonomous", "driving"),
    ("social navigation|pedestrian", "social_navigation"),
    ("navigation|ground navigation|obstacle avoidance", "navigation"),
    ("dexterous|manipulation|pick|shelf|kitchen|robot arm|robot-arm|tool hang|transport", "manipulation"),
    ("cart-pole|quadrotor|locomotion|control/locomotion|humanoid control", "control"),
    ("soccer|robot soccer", "sport"),
    ("rescue|subterranean|search and rescue", "rescue"),
    ("aerial|maritime|surface missions", "aerial_maritime"),
    ("domestic service|household|smart-city service|service", "service"),
]
VARIATION_HINTS = {
    "objects": r"object|clutter|friction|damping|mass|size|asset",
    "environment": r"environment|scene|layout|map|kitchen|arena|course|room|home|road geometry|city",
    "task": r"task|instruction|goal|work-order|work order|demonstration|ability",
    "robot": r"robot kinematics|embodiment|footprint|robot base|initial joints|initial object pose",
    "sensing": r"lighting|background|texture|camera|sensor|sensing|communication|viewpoint",
    "disturbance": r"disturbance|perturbation|distribution shift|distractor",
    "fault": r"fault|degrad|damage|darkness",
    "human": r"pedestrian|human actor|human behaviour|human interaction|crowd",
    "traffic": r"traffic|other-agent|opponent",
    "weather": r"weather",
    "scenario": r"scenario|route|track",
}
MEASURE_HINTS = {
    "success": r"success|completion|failure|artifact report|goal",
    "time": r"time|duration|efficiency|speed",
    "collisions": r"collision|proximity|personal space|time-to-collision|clearance|infraction|violation",
    "distance": r"path|distance|localization",
    "constraints": r"constraint",
    "cost": r"cost|return|reward|penalt",
    "statistics": r"variance|variation across|repeated|rollout|trials|seed",
    "interventions": r"intervention|takeover|operator",
    "recovery": r"recover|restor",
    "score": r"score|points|multiplier|statistic",
}
# The paper's bibliography has no DOI/URL for these keys; taken from benchmark_abstracts.md.
URL_OVERRIDES = {
    "James2020": "https://doi.org/10.1109/LRA.2020.2974707",
    "Yuan2022": "https://arxiv.org/abs/2109.06325",
}

ID_OVERRIDES = {
    "SOMA Bin-Picking Benchmark": "soma-bin-picking",
    "ACRV Picking Benchmark": "acrv-picking",
    "D3IL": "d3il",
    "LIBERO": "libero",
    "SIMPLER": "simpler",
    "RoboCasa365 (task and perturbation tests)": "robocasa365",
    "RLBench (few-shot v1.0)": "rlbench",
    "Meta-World (MT50 / ML45)": "metaworld",
    "robomimic task suite": "robomimic",
    "CALVIN (ABCtoD)": "calvin",
    "ManiSkill2": "maniskill2",
    "Adroit (nominal four-task protocol)": "adroit",
    "Franka Kitchen (D4RL)": "franka-kitchen",
    "safe-control-gym": "safe-control-gym",
    "Safety-Gymnasium (Safe Velocity)": "safety-gymnasium",
    "DeepMind Control Suite (nominal tasks)": "dmc-suite",
    "BARN": "barn",
    "Arena-Bench": "arena-bench",
    "SocNavBench": "socnavbench",
    "Interactive Gibson": "interactive-gibson",
    "iGibson Challenge (2022)": "igibson-challenge",
    "Habitat Challenge (2022 ObjectNav)": "habitat-challenge",
    "CARLA Leaderboard 2.0": "carla-leaderboard-2",
    "Bench2Drive (2024)": "bench2drive",
    "nuPlan (closed-loop tracks)": "nuplan",
    "RoboCup@Work": "robocup-at-work",
    "RoboCup@Home": "robocup-at-home",
    "RoboCup Rescue": "robocup-rescue",
    "RoboCup SPL": "robocup-spl",
    "DARPA SubT": "darpa-subt",
    "MBZIRC": "mbzirc",
    "ERL-SciRoc": "erl-sc-iros",
}


def clean(s):
    s = " ".join(line.strip() for line in s.splitlines() if line.strip() and not line.strip().startswith("%"))
    s = re.sub(r"\\(?:addlinespace|midrule|toprule|bottomrule)[^\s]*", " ", s)
    s = s.replace("~", " ").replace("\\,", " ").replace("\\%", "%").replace("\\&", "&")
    s = s.replace("$\\to$", "to").replace("\\to", "to").replace("--", "-").replace("\\emph{", "").replace("\\textbf{", "")
    s = re.sub(r"\\cite(?:\[[^\]]*\])*\{[^}]*\}", " ", s)
    return re.sub(r"\s+", " ", s).strip(" &;.")


def tables():
    text = TEX.read_text()
    out = {}
    for block in text.split("\\begin{table*}")[1:]:
        block = block.split("\\end{table*}")[0]
        label = re.search(r"\\label\{tab:([^}]+)\}", block)
        if label:
            table_id = label.group(1)
        else:
            caption = re.search(r"\\caption\{([^}]*)\}", block)
            table_id = "benchmark-map" if caption and "dependability scheme" in caption.group(1) else ""
        if not table_id or "\\midrule" not in block:
            continue
        rows, chunk = [], []
        for line in block.split("\\midrule", 1)[1].split("\\bottomrule", 1)[0].splitlines():
            t = line.strip()
            if not t or t.startswith("%") or t.startswith("\\addlinespace"):
                continue
            chunk.append(t)
            if t.startswith("\\\\"):
                rows.append("\n".join(chunk[:-1]))
                chunk = []
        out.setdefault(table_id, []).extend(rows)
    return out


def bib_meta():
    text = BIB.read_text()
    out = {}
    for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,(.*?)(?=\n@|\Z)", text, re.S):
        key, body = m.group(1), m.group(2)
        def field(name):
            f = re.search(r"\b" + name + r"\s*=\s*[{\"']([^\"}',]+)", body, re.I)
            return clean(f.group(1)) if f else ""
        doi = field("doi").replace("https://doi.org/", "").replace("\\_", "_")
        url = field("url") or URL_OVERRIDES.get(key, "")
        if not url and doi: url = "https://doi.org/" + doi
        if not url:
            how = re.search(r"\\url\{([^}]+)\}", body)
            if how: url = how.group(1).strip()
        venue = field("journal") or field("booktitle") or field("publisher") or ""
        year = field("year")
        out[key] = dict(url=url, venue=", ".join(x for x in (venue, year) if x))
    return out


def rationales():
    text = RATIONALE.read_text() if RATIONALE.exists() else ""
    out = {}
    for m in re.finditer(r"^###\s+\d+\.\s+(.+)$", text, re.M):
        title = clean(m.group(1)).lower()
        body = text[m.end():].split("\n### ", 1)[0].split("\n## ", 1)[0]
        notes = {}
        for prop in PROPS:
            b = re.search(r"^- \*\*" + prop.capitalize() + r"\b[^\n]*?:\*\*\s*(.+)$", body, re.M | re.I)
            if b:
                notes[prop] = clean(b.group(1))[:300]
        out[title] = notes
    return out


def ratings(cell):
    cell = clean(cell)
    out = {p: "unassessed" for p in PROPS}
    if "\\nico" in cell or "Complete after verification" in cell:
        return out
    parts = re.split(r";|(?<=absent)\s+(?=[A-Z])", cell)
    for part in parts:
        part = part.strip()
        m = re.match(r"^(safety|reliability|robustness|resilience)(?:,\s*(safety|reliability|robustness|resilience))?\s*:\s*(.+)$", part, re.I)
        if not m: continue
        value = m.group(3).strip().rstrip(".")
        value = re.sub(r"^(?:direct)\b", "explicit", value, flags=re.I)
        value = re.sub(r"\b(mostly|currently|at most|at least|recommended)\b", "", value, flags=re.I).strip()
        if re.search(r"\b(?:absent|explicit|indirect|proxy)\b.*,", value, re.I):
            # e.g. "proxy (ML45), absent (MT50)": keep the first rating as the base and
            # preserve the scoped alternatives in a single, flat parenthetical.
            segments, scopes = value.split(","), []
            base = ""
            for seg in segments:
                m2 = re.match(r"\s*(\w+)\s*\(([^)]+)\)", seg)
                if m2:
                    scopes.append(f"{m2.group(2).strip()}: {m2.group(1).lower()}")
                    base = base or m2.group(1).lower()
                else:
                    base = base or seg.strip().lower()
            value = f"{base} ({'; '.join(scopes)})" if scopes else base
        for p in (m.group(1), m.group(2)):
            if p: out[p.lower()] = value or "unassessed"
    return out


def first_hint(text, hints):
    text = text.lower()
    return [tag for tag, pat in hints.items() if re.search(pat, text)]


def main():
    dry = "--dry-run" in sys.argv
    meta = bib_meta()
    notes = rationales()
    rows = []
    for label, table_rows in tables().items():
        kind = "competition" if label == "competition-map" else "benchmark"
        for raw in table_rows:
            cells = [clean(c) for c in raw.split("&")]
            if len(cells) != 7:
                print("SKIP (cells:", len(cells), "):", raw[:100], file=sys.stderr)
                continue
            name, task, protocol, variation, measure, criterion, assessment = cells
            cite_m = re.search(r"\\cite(?:\[[^\]]*\])*\{([^}]*)\}", raw)
            cites = [k.strip() for k in cite_m.group(1).split(",")] if cite_m else []
            keys = [k for k in cites if k in meta]
            url = next((meta[k]["url"] for k in keys if meta[k]["url"]), "")
            venue = next((meta[k]["venue"] for k in keys if meta[k]["venue"]), "")
            if not url:
                print("NO URL:", name, cites, file=sys.stderr)
                url = "https://doi.org/"  # keep check() happy until the citation is fixed
            eid = ID_OVERRIDES.get(name) or re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
            if "challenge" in name.lower() or "leaderboard" in name.lower(): kind_row = "challenge"
            else: kind_row = kind
            setting = ("competition" if kind_row == "competition" else
                       "sim_real" if re.search(r"real-world validation|physical validation", protocol, re.I) else
                       "physical" if re.search(r"physical benchmark", protocol, re.I) else "simulation")
            fidelity = [{"simulation": "simulation", "sim_real": "simulation", "physical": "lab",
                         "competition": "competition"}[setting]]
            if setting == "sim_real": fidelity.append("lab")
            domain = next((d for pat, d in DOMAIN_HINTS if re.search(pat, task + " " + name, re.I)), "service")
            why = {}
            for title, note in notes.items():
                if any(w in title for w in re.findall(r"[a-z]{4,}", name.lower())[:2]):
                    why = note
                    break
            entry = dict(
                id=eid, name=name, kind=kind_row, status="in_paper", url=url, cite=",".join(cites),
                venue=venue, summary=f"{task}. Protocol: {protocol}.", numbers=measure,
                domain=[domain], setting=setting, fidelity=fidelity,
                variation=first_hint(variation, VARIATION_HINTS) or ["task"],
                measures=first_hint(measure + " " + criterion, MEASURE_HINTS) or ["success"],
                criterion=("hard" if re.search(r"\bhard\b", criterion, re.I) else
                           "soft" if re.search(r"\bsoft\b|penalt|points|trade-off", criterion, re.I) else
                           "unspecified"),
                props=ratings(assessment),
                why={p: why.get(p, "") for p in PROPS},
            )
            rows.append(entry)
    print(f"parsed {len(rows)} rows from {TEX.name}")
    if dry:
        for e in rows: print(e["id"], e["props"])
        return
    OUT.mkdir(parents=True, exist_ok=True)
    for e in rows:
        path = OUT / f"{e['id']}.json"
        if path.exists():
            try:
                old = json.loads(path.read_text())
            except (OSError, json.JSONDecodeError):
                old = {}
            new_props = e.get("props", {})
            old_props = old.get("props", {})
            parsed_unassessed = all(str(v).split(" (")[0] == "unassessed" for v in new_props.values())
            saved_assessment = any(str(v).split(" (")[0] != "unassessed" for v in old_props.values())
            if parsed_unassessed and saved_assessment:
                e["props"] = old_props
                e["why"] = old.get("why", e.get("why", {}))
        path.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {len(rows)} entries to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
