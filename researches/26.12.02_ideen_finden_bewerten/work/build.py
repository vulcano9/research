"""Build bericht.html from work/vorlage.html by inserting work/daten.json at the __DATEN__ marker."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
tpl = open(os.path.join(HERE, "vorlage.html"), encoding="utf-8").read()
if tpl.count("__DATEN__") != 1:
    sys.exit("vorlage.html must contain the marker __DATEN__ exactly once")
data = json.load(open(os.path.join(HERE, "daten.json"), encoding="utf-8"))
# Drop internal dossier ids like "[0516]" from visible text.
def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, list):
        return [clean(v) for v in o]
    if isinstance(o, str):
        return re.sub(r"\s{2,}", " ", re.sub(r"\s?\[\d{3,4}\]", "", o)).strip()
    return o
data = clean(data)
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
blob = blob.replace("</", "<\\/").replace("<!--", "<\\u0021--")
out = tpl.replace("__DATEN__", blob)
open(os.path.join(ROOT, "bericht.html"), "w", encoding="utf-8").write(out)
print("bericht.html", len(out.encode("utf-8")), "bytes")
