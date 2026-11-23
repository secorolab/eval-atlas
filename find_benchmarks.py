"""Local literature search for the RIG paper (stdlib only; no upstream repo access).

  python3 find_benchmarks.py search [--source arxiv|openalex|both] [--max N] [--append] "query words"
  python3 find_benchmarks.py existing                 check paper citations against references.bib and the atlas
  python3 find_benchmarks.py bib <arxiv-id|doi|url>   print a BibTeX entry for one result
  python3 find_benchmarks.py help

`search` queries arXiv and/or OpenAlex, prints candidates, and with --append records new ones in
sources/candidates.md. It never writes to the paper or contacts any git remote.
"""
import json, pathlib, re, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).parent
PAPER = ROOT.parent
OUT = ROOT / "sources" / "candidates.md"
ATOM = {"a": "http://www.w3.org/2005/Atom"}
UA = {"User-Agent": "RIG-local-benchmark-search/1.0 (mailto:local@example.org)"}


def get(url, accept=None):
    headers = dict(UA)
    if accept: headers["Accept"] = accept
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def entries():
    return [json.loads(p.read_text()) for p in sorted((ROOT / "db" / "entries").glob("*.json"))]


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def already_known():
    known = {norm(e["name"]) for e in entries()}
    if OUT.exists():
        known |= {norm(m.group(1)) for m in re.finditer(r"^##\s+(?:\d+\.\s+)?(.+)$", OUT.read_text(), re.M)}
    return known


def arxiv_search(query, max_results):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({
        "search_query": "all:" + query.replace('"', ""), "start": 0,
        "max_results": max_results, "sortBy": "relevance"})
    root = ET.fromstring(get(url))
    out = []
    for e in root.findall("a:entry", ATOM):
        def txt(path):
            n = e.find(path, ATOM)
            return " ".join(n.text.split()) if n is not None and n.text else ""
        ident = txt("a:id").split("/")[-1]
        aid = re.sub(r"v\d+$", "", ident)
        doi = e.find("a:doi", ATOM)
        out.append(dict(source="arxiv", id=aid, title=txt("a:title"),
                        authors=[a.text for a in e.findall("a:author/a:name", ATOM)],
                        year=txt("a:published")[:4], venue=txt("a:journal_ref"),
                        doi=doi.text.strip() if doi is not None else "",
                        url="https://arxiv.org/abs/" + aid, summary=txt("a:summary")))
    return out


def openalex_search(query, max_results):
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({
        "search": query, "per-page": max_results, "select": "id,doi,title,publication_year,primary_location,authorships,cited_by_count"})
    data = json.loads(get(url))
    out = []
    for w in data.get("results", []):
        loc = w.get("primary_location") or {}
        src = loc.get("source") or {}
        authors = [a["author"]["display_name"] for a in (w.get("authorships") or [])[:3] if a.get("author")]
        doi = (w.get("doi") or "").replace("https://doi.org/", "")
        out.append(dict(source="openalex", id=w["id"].split("/")[-1], title=w.get("title") or "",
                        authors=authors, year=str(w.get("publication_year") or ""),
                        venue=src.get("display_name") or "", doi=doi,
                        url="https://doi.org/" + doi if doi else w["id"],
                        cited_by=w.get("cited_by_count", 0)))
    return out


def cmd_search(args):
    if not args: sys.exit(__doc__)
    query = " ".join(a for a in args if not a.startswith("--"))
    source = "both"
    max_results, append = 20, False
    for a in args:
        if a.startswith("--source="): source = a.split("=", 1)[1]
        elif a.startswith("--max="): max_results = int(a.split("=", 1)[1])
        elif a == "--append": append = True
    if not query: sys.exit(__doc__)
    found = []
    for s in (["arxiv", "openalex"] if source == "both" else [source]):
        try:
            found += arxiv_search(query, max_results) if s == "arxiv" else openalex_search(query, max_results)
        except Exception as exc:
            print(f"warning: {s} search failed: {exc}", file=sys.stderr)
    seen, known = set(), already_known()
    for r in found:
        key = norm(r["title"])
        if not key or key in seen or key in known: continue
        seen.add(key)
        author = r["authors"][0] + (" et al." if len(r["authors"]) > 1 else "") if r["authors"] else "—"
        print(f"[{r['source']}] {r['title']} ({r['year']}) — {author} — {r['url']}")
    print(f"{len(seen)} new candidates for {query!r}")
    if append and seen:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open("a") as f:
            for r in found:
                if norm(r["title"]) not in seen: continue
                author = r["authors"][0] + (" et al." if len(r["authors"]) > 1 else "") if r["authors"] else "—"
                f.write(f"## {r['title']}\n\n")
                f.write(f"- **Found for:** {query}\n- **Source:** {r['source']} ({r['id']})\n")
                f.write(f"- **Authors:** {author}\n- **Year:** {r['year']}\n")
                if r["venue"]: f.write(f"- **Venue:** {r['venue']}\n")
                if r["doi"]: f.write(f"- **DOI:** {r['doi']}\n")
                f.write(f"- **Link:** {r['url']}\n- **Relevance:** TODO — check protocol, domain and dependability evidence\n")
                f.write(f"- **Suggested id:** {re.sub(r'[^a-z0-9]+','-',r['title'].lower()).strip('-')[:40]}\n\n")
        print("appended to", OUT.relative_to(ROOT))


def tex_cites():
    files = [PAPER / "main.tex", *sorted((PAPER / "sections").glob("*.tex"))]
    cited = {}
    for p in files:
        if not p.exists(): continue
        for m in re.finditer(r"\\cite(?:\[[^\]]*\])*\{([^}]*)\}", p.read_text()):
            for k in m.group(1).split(","):
                k = k.strip()
                if k: cited.setdefault(k, set()).add(p.name)
    return cited


def bib_keys():
    text = (PAPER / "references.bib").read_text()
    return set(re.findall(r"@\w+\s*\{\s*([^,\s]+)", text))


def table_rows():
    text = (PAPER / "sections" / "04_map.tex").read_text()
    rows = []
    for block in text.split("\\begin{table*}")[1:]:
        for line in block.split("\\end{table*}")[0].splitlines():
            m = re.match(r"\s*(.+?~\\cite\{[^}]*\}.*)", line)
            if m:
                name = re.sub(r"~?\\cite\{[^}]*\}", "", m.group(1)).strip()
                cites = re.findall(r"\\cite\{([^}]*)\}", m.group(1))
                rows.append((name, [k.strip() for k in cites[0].split(",")]))
    return rows


def cmd_existing(_args):
    cited, keys = tex_cites(), bib_keys()
    missing = sorted(k for k in cited if k not in keys)
    unused = sorted(k for k in keys if k not in cited)
    local = set()
    for e in entries():
        local |= {norm(k) for k in str(e.get("cite", "")).split(",") if k.strip()}
    print(f"paper: {len(cited)} distinct cite keys, {len(keys)} BibTeX entries, {len(table_rows())} table rows")
    print("cited but missing from references.bib:", missing or "none")
    print("in references.bib but never cited:", unused or "none")
    gaps = []
    for name, cites in table_rows():
        bad = [k for k in cites if k not in keys]
        no_local = [k for k in cites if norm(k) not in local and k not in bad]
        if bad or no_local:
            gaps.append((name, bad, no_local))
    if gaps:
        print("table rows needing attention:")
        for name, bad, no_local in gaps:
            print(f"  {name}: missing bib {bad or '-'}; not in atlas {no_local or '-'}")
    else:
        print("every table row has a bibliography entry and an atlas entry")


def cmd_bib(args):
    if not args: sys.exit(__doc__)
    target = args[0].strip()
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([^/?#]+)", target)
    if m: target = re.sub(r"v\d+$", "", m.group(1))
    elif target.startswith("10."): pass
    elif "doi.org/" in target: target = target.split("doi.org/")[-1]
    else:  # a bare arXiv id
        aid = re.sub(r"v\d+$", "", target)
        try:
            xml = get("https://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(aid))
            e = ET.fromstring(xml).find("a:entry", ATOM)
            if e is None: sys.exit("no arXiv record for " + aid)
            def txt(path):
                n = e.find(path, ATOM)
                return " ".join(n.text.split()) if n is not None and n.text else ""
            authors = " and ".join(a.text for a in e.findall("a:author/a:name", ATOM))
            year = txt("a:published")[:4]
            slug = re.sub(r"[^a-z0-9]+", "", txt("a:title").split()[0].lower()) + year
            print(f"@misc{{{slug},\n  title={{ {txt('a:title')} }},\n  author={{{authors}}},\n"
                  f"  year={{{year}}},\n  eprint={{{aid}}},\n  archivePrefix={{arXiv}},\n  url={{https://arxiv.org/abs/{aid}}}\n}}")
            return
        except Exception as exc:
            sys.exit(f"arXiv lookup failed: {exc}")
    bib = get("https://api.crossref.org/works/" + urllib.parse.quote(target, safe="/") + "/transform/application/x-bibtex",
              accept="application/x-bibtex")
    print(bib.strip())


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == "search": cmd_search(a[1:])
    elif a[0] == "existing": cmd_existing(a[1:])
    elif a[0] == "bib": cmd_bib(a[1:])
    else: sys.exit(__doc__)
