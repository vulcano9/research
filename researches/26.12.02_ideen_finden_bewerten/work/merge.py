"""Merge work/data_A..G.json into work/daten.json (normalized enums, deduplicated sources)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {
    "A": "Birkenbihl und deutsche Methoden",
    "B": "Startups und Indie-Hacker",
    "C": "Forschung und Klassiker",
    "D": "Bewerten und billig testen",
    "E": "Unkonventionelle Quellen",
    "F": "Erfolgreiche Menschen",
    "G": "Koerner, Altucher, Graham",
}
KIND = {"gespräch": "gespraech", "gespraech": "gespraech"}
out = {"parts": NAMES, "methods": [], "people": [], "studies": [], "myths": [],
       "conflicts": [], "unconventional": [], "books": [], "sources": [], "extra": {}}
seen_src = {}
for x in "ABCDEFG":
    d = json.load(open(os.path.join(HERE, f"data_{x}.json")))
    for m in d.get("methods", []):
        m["part"] = x
        m["kind"] = KIND.get(m.get("kind"), m.get("kind"))
        for k in ("phase", "auto", "strength"):
            m[k] = (m.get(k) or "").strip().lower()
        out["methods"].append(m)
    for p in d.get("people", []):
        p["part"] = x
        out["people"].append(p)
    for k in ("studies", "myths", "conflicts", "books"):
        for it in d.get(k, []):
            it["part"] = x
            out[k].append(it)
    for u in d.get("unconventional", []):
        out["unconventional"].append({"text": u, "part": x})
    for s in d.get("sources", []):
        key = (s.get("local") or "") or (s.get("url") or s.get("title"))
        if key in seen_src:
            continue
        s["part"] = x
        seen_src[key] = s
        out["sources"].append(s)
    for k, v in d.items():
        if k not in ("dossier", "methods", "people", "studies", "myths", "conflicts",
                     "unconventional", "books", "sources"):
            out["extra"][k] = v

def merge_people(items):
    merged, order = {}, []
    for p in items:
        key = p["name"].strip().lower()
        if key not in merged:
            q = dict(p)
            q["parts"] = [p["part"]]
            q["publications"] = list(p.get("publications") or [])
            q["sources"] = list(p.get("sources") or [])
            merged[key] = q
            order.append(key)
            continue
        q = merged[key]
        q["parts"].append(p["part"])
        for k in ("role", "success", "method"):
            if len(p.get(k) or "") > len(q.get(k) or ""):
                q[k] = p[k]
        if not (q.get("quote") or {}).get("orig") and (p.get("quote") or {}).get("orig"):
            q["quote"] = p["quote"]
        titles = {x.get("title") for x in q["publications"]}
        q["publications"] += [x for x in p.get("publications") or [] if x.get("title") not in titles]
        urls = {x.get("url") or x.get("local") for x in q["sources"]}
        q["sources"] += [x for x in p.get("sources") or [] if (x.get("url") or x.get("local")) not in urls]
    return [merged[k] for k in order]


def merge_books(items):
    seen, res = {}, []
    for b in items:
        key = b["title"].strip().lower()
        if key in seen:
            seen[key]["parts"].append(b["part"])
            continue
        b["parts"] = [b["part"]]
        seen[key] = b
        res.append(b)
    return res


out["people"] = merge_people(out["people"])
out["books"] = merge_books(out["books"])

json.dump(out, open(os.path.join(HERE, "daten.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print({k: len(v) for k, v in out.items() if isinstance(v, (list, dict))})
print("extra:", list(out["extra"].keys()))
print("bytes:", os.path.getsize(os.path.join(HERE, "daten.json")))
