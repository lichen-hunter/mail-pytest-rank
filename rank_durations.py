import json, sys, urllib.request
raw = urllib.request.urlopen(sys.argv[1]).read().decode().strip()
rows = json.loads(raw) if raw else []
rows.sort(key=lambda r: r.get("duration", 0.0), reverse=True)
print("| test | header | seconds |\n| --- | --- | --- |")
for item in rows[:20]:
    print(f"| {item['nodeid']} | {item.get('header', '-')} | {item['duration']:.3f} |")