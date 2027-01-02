#!/usr/bin/env python3
"""Turns raw Overpass dumps into tools/data/places.json (top 8 per category per city),
adding a Wikimedia Commons photo for places whose OSM record links a Wikidata item with an image.
Usage: python3 tools/process_osm.py raw.json [raw2.json ...]"""
import json, math, sys, os, urllib.request, urllib.parse, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "MoraApp/1.0 (mohammedaminelahbich7@gmail.com)"}
KIND = {"museum": "متحف", "viewpoint": "منظر بانورامي", "castle": "قصبة/قلعة", "city_gate": "باب تاريخي", "fort": "حصن", "ruins": "آثار",
        "archaeological_site": "موقع أثري", "monument": "معلمة", "hospital": "مستشفى", "clinic": "مصحة", "guest_house": "دار ضيافة/رياض", "hotel": "فندق",
        "nightclub": "ملهى ليلي", "bar": "بار", "pub": "حانة"}

def cat(t):
    if t.get("healthcare") == "laboratory": return "labs"
    if t.get("amenity") == "pharmacy": return "pharmacies"
    if t.get("amenity") in ("hospital", "clinic"): return "health"
    if t.get("amenity") == "restaurant": return "restaurants"
    if t.get("amenity") in ("nightclub", "bar", "pub"): return "nightlife"
    if t.get("tourism") in ("hotel", "guest_house"): return "hotels"
    if t.get("tourism") in ("attraction", "museum", "viewpoint") or t.get("historic"): return "sights"

cities = {}
for f in sys.argv[1:]:
    for cid, d in json.load(open(f)).items():
        c = cities.setdefault(cid, {"coord": d["coord"], "els": []}); c["els"] += d["els"]

out, qids = {}, set()
for cid, d in cities.items():
    la0, lo0 = d["coord"]; seen = set(); buck = {}
    for e in d["els"]:
        t = e.get("tags", {}); c = cat(t)
        if not c: continue
        name = (t.get("name:ar") if c not in ("pharmacies", "labs") and t.get("name:ar") else t.get("name", "")).strip()
        if not name or len(name) > 60 or (c, name.lower()) in seen: continue
        seen.add((c, name.lower()))
        lat = e.get("lat") or e.get("center", {}).get("lat"); lon = e.get("lon") or e.get("center", {}).get("lon")
        if lat is None: continue
        alt = t.get("name:fr") or t.get("name:en") or (t.get("name") if t.get("name") != name else "")
        if alt == name: alt = ""
        sc = 3 * bool(t.get("wikidata") or t.get("wikipedia")) + bool(t.get("website") or t.get("contact:website")) + bool(t.get("phone") or t.get("contact:phone")) + bool(t.get("stars")) + 0.5 * bool(t.get("addr:street"))
        if c == "health": sc += 3 * (t.get("amenity") == "hospital")
        dist = math.hypot(lat - la0, (lon - lo0) * math.cos(math.radians(la0)))
        kind = KIND.get(t.get("amenity") if c in ("health", "nightlife") else t.get("tourism")) or KIND.get(t.get("historic", ""), "")
        if c == "hotels" and t.get("stars"): kind = f'{kind} {t["stars"]}★'
        if c in ("restaurants", "pharmacies", "labs"): kind = ""
        ph = (t.get("phone") or t.get("contact:phone") or "").split(";")[0].strip()
        it = {"name": name, "alt": alt[:40], "addr": t.get("addr:street", "")[:40], "kind": kind, "phone": ph, "lat": round(lat, 5), "lon": round(lon, 5)}
        if t.get("wikidata"): it["qid"] = t["wikidata"]
        buck.setdefault(c, []).append((-sc, dist, it))
    out[cid] = {c: [x[2] for x in sorted(v, key=lambda x: (x[0], x[1]))[:8]] for c, v in buck.items()}
    for v in out[cid].values():
        for it in v:
            if it.get("qid"): qids.add(it["qid"])

imgs = {}
ql = sorted(qids)
for i in range(0, len(ql), 50):
    try:
        u = "https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims&ids=" + "|".join(ql[i:i + 50])
        j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
        for q, ent in j.get("entities", {}).items():
            p18 = ent.get("claims", {}).get("P18")
            if p18: imgs[q] = p18[0]["mainsnak"]["datavalue"]["value"]
    except Exception as e: print("wikidata", e, file=sys.stderr)
    time.sleep(1)
n = 0
for v in out.values():
    for items in v.values():
        for it in items:
            q = it.pop("qid", None)
            if q and q in imgs:
                fn = imgs[q].replace(" ", "_")
                it["img"] = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(fn) + "?width=480"; n += 1
json.dump(out, open(os.path.join(ROOT, "tools", "data", "places.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("cities", len(out), "photos", n, "qids", len(ql))
