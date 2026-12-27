#!/usr/bin/env python3
"""Wheat grown by country and year, from FAOSTAT's "Crops and livestock products" (standard library only).

python3 scripts/build.py [ZIP]      fetch FAO's file (34 MB) or use a downloaded copy, keep its whea rows in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
scripts/areas.csv says what each FAO area is, so a new or renamed area stops the build.
"""
import csv, datetime, gzip, io, json, hashlib, shutil, sys, tempfile, time, urllib.request, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; RAW = ROOT / "archive" / "wheat.csv.gz"
URL = "https://bulks-faostat.fao.org/production/Production_Crops_Livestock_E_All_Data_(Normalized).zip"
HEAD = ["Area Code", "Area Code (M49)", "Area", "Item Code", "Item Code (CPC)", "Item", "Element Code", "Element", "Year Code", "Year", "Unit", "Value", "Flag", "Note"]
WHAT = {("Production", "t"): "production", ("Area harvested", "ha"): "area", ("Yield", "kg/ha"): "yield"}
STATUS = {"A": "official", "E": "estimate", "I": "imputed", "X": "other source"}

def fetch(tmp):
    given = [a for a in sys.argv[1:] if not a.startswith("--")]
    if given: tmp.write(Path(given[0]).read_bytes()); return
    for i in range(5):
        try:
            tmp.seek(0); tmp.truncate()
            with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180) as r: shutil.copyfileobj(r, tmp)
            zipfile.ZipFile(tmp).namelist(); return
        except (OSError, zipfile.BadZipFile):
            if i == 4: raise
            time.sleep(15 * (i + 1))

if "--offline" not in sys.argv:
    with tempfile.TemporaryFile() as tmp:
        fetch(tmp); z = zipfile.ZipFile(tmp); (name,) = [n for n in z.namelist() if n.endswith("(Normalized).csv")]
        reader = csv.reader(io.TextIOWrapper(z.open(name), encoding="utf-8", newline="")); assert next(reader) == HEAD, "columns changed"
        keep = [r for r in reader if r[5] == "Wheat"]; assert len(keep) > 10000, ("rows lost", len(keep))
        when = datetime.datetime(*z.getinfo(name).date_time).date().isoformat()
    t = io.StringIO(); csv.writer(t, lineterminator="\n").writerows([HEAD] + keep); RAW.write_bytes(gzip.compress(t.getvalue().encode(), 9, mtime=0))
    (ROOT / "archive" / "sources.json").write_text(json.dumps({"url": URL, "file": name, "fileDate": when, "retrieved": datetime.date.today().isoformat(), "rowsKept": len(keep), "sha256": hashlib.sha256(RAW.read_bytes()).hexdigest()}, indent=2) + "\n")

areas = {r["fao_code"]: r for r in csv.DictReader(open(ROOT / "scripts" / "areas.csv", encoding="utf-8"))}
cells = {}
for r in csv.DictReader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode())):
    a = areas.get(r["Area Code"]); assert a and a["name"] == r["Area"], ("new or renamed area", r["Area Code"], r["Area"])
    what = WHAT[r["Element"], r["Unit"]]; assert r["Flag"] in (*STATUS, "M") and (r["Value"] == "") == (r["Flag"] == "M"), r
    if r["Value"] == "": continue
    v = float(r["Value"]); assert v >= 0, r
    cell = cells.setdefault((r["Area Code"], int(r["Year"])), {}); assert what not in cell, ("repeated", r); cell[what] = (v, STATUS[r["Flag"]])
get = lambda k, w: cells.get(k, {}).get(w, (None, ""))
num = lambda v, f=".0f": "" if v is None else format(v, f)
(world,) = [c for c, a in areas.items() if a["kind"] == "world"]; growers = [c for c, a in areas.items() if a["kind"] in ("country", "former")]
years = range(1961, max(y for _, y in cells) + 1)
for y in years:
    w, s = get((world, y), "production")[0], sum(get((c, y), "production")[0] or 0 for c in growers)
    assert w and abs(w - s) <= .005 * w, ("countries do not add up to the world", y, w, s)

def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as h: o = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); o.writeheader(); o.writerows(rows)
    print(name, len(rows), "rows to", rows[-1]["year"])
def row(c, y):
    p, a, k = (get((c, y), w) for w in ("production", "area", "yield"))
    return {"production_tonnes": num(p[0]), "area_hectares": num(a[0]), "yield_tonnes_per_hectare": num(k[0] and k[0] / 1000, ".2f"), "_p": p, "_a": a}
write("world.csv", [{"year": y, **{k: v for k, v in row(world, y).items() if k[0] != "_"}} for y in years])
out = []
for c in sorted(growers, key=lambda c: areas[c]["name"]):
    for y in years:
        r = row(c, y); p, a = r.pop("_p"), r.pop("_a")
        if p[0] is None and a[0] is None: continue
        out.append({"country": areas[c]["name"], "iso3": areas[c]["iso3"], "year": y, **r, "share_of_world_percent": num(None if p[0] is None else 100 * p[0] / get((world, y), "production")[0], ".2f"), "production_status": p[1], "area_status": a[1]})
write("countries.csv", out)
