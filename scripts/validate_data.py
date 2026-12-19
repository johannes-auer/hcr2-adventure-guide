#!/usr/bin/env python3
"""Check docs/data.json for broken references and typos.

Run from the repository root:  python3 scripts/validate_data.py
"""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/data.json")
data = json.loads(path.read_text(encoding="utf-8"))
errors = []

def unique_ids(items, label):
    seen = set()
    for item in items:
        if item["id"] in seen:
            errors.append(f"{label}: duplicate id '{item['id']}'")
        seen.add(item["id"])
    return seen

map_ids = unique_ids(data["maps"], "maps")
vehicle_ids = unique_ids(data["vehicles"], "vehicles")
part_names = {p["name"] for p in data["parts"]}
blocked = {v["id"]: set(v.get("unavailableParts", [])) for v in data["vehicles"]}

for m in data["maps"]:
    if m.get("type") not in ("normal", "special"):
        errors.append(f"map '{m['id']}': type must be 'normal' or 'special'")

for v in data["vehicles"]:
    if v.get("status") not in ("done", "wip"):
        errors.append(f"vehicle '{v['id']}': status must be 'done' or 'wip'")
    for p in v.get("unavailableParts", []):
        if p not in part_names:
            errors.append(f"vehicle '{v['id']}': unknown part '{p}' in unavailableParts")

pairs = set()
for i, s in enumerate(data["setups"]):
    where = f"setup #{i + 1} ({s.get('mapId')} / {s.get('vehicleId')})"
    if s.get("mapId") not in map_ids:
        errors.append(f"{where}: map id not in 'maps'")
    if s.get("vehicleId") not in vehicle_ids:
        errors.append(f"{where}: vehicle id not in 'vehicles'")
    key = (s.get("mapId"), s.get("vehicleId"))
    if key in pairs:
        errors.append(f"{where}: duplicate map/vehicle pair")
    pairs.add(key)
    parts = s.get("parts", [])
    if not 1 <= len(parts) <= 4:
        errors.append(f"{where}: needs 1 to 4 parts")
    if len(set(parts)) != len(parts):
        errors.append(f"{where}: same part listed twice")
    for p in parts:
        if p not in part_names:
            errors.append(f"{where}: unknown part '{p}'")
        elif p in blocked.get(s.get("vehicleId"), set()):
            errors.append(f"{where}: '{p}' cannot be equipped on this vehicle")

if errors:
    print(f"{len(errors)} problem(s) in {path}:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print(f"OK: {len(map_ids)} maps, {len(vehicle_ids)} vehicles, {len(data['setups'])} setups")
