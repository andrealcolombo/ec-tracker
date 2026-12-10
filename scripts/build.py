"""Build the static site: inject data/data.json into site/template.html -> _site/index.html."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "data" / "data.json").read_text(encoding="utf-8"))
tpl = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
out = ROOT / "_site"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(tpl.replace("__DATA__", payload), encoding="utf-8")
(out / ".nojekyll").write_text("")
print("built", len(data["iniziative"]), "cards")
