"""Build site/index.html from data/films.json and src/template.html.

Posters use local posters/<film-id>.jpg files when present, otherwise posterUrl from films.json.
"""
import json, pathlib, shutil

root = pathlib.Path(__file__).resolve().parent.parent
out = root / "site"
films = json.loads((root / "data/films.json").read_text(encoding="utf-8"))
posters = {}
if out.exists():
    shutil.rmtree(out)
(out / "posters").mkdir(parents=True)
for f in films:
    p = root / "posters" / f"{f['id']}.jpg"
    if p.exists():
        shutil.copy(p, out / "posters" / p.name)
        posters[f["id"]] = f"posters/{p.name}"
        f["poster"] = True
    elif f.get("posterUrl"):
        posters[f["id"]] = f["posterUrl"]
        f["poster"] = True
    else:
        f["poster"] = False
safe = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
html = (root / "src/template.html").read_text(encoding="utf-8")
html = html.replace("%%FILMS%%", safe(films)).replace("%%POSTERS%%", safe(posters))
(out / "index.html").write_text(html, encoding="utf-8")
(out / ".nojekyll").write_text("")
print(f"Built {len(films)} films, {len(posters)} posters -> {out}")
