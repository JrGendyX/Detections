import re, json, glob
import yaml

techs = {}
for f in sorted(glob.glob("rules/*.yml")):
    with open(f, encoding="utf-8") as fh:
        rule = yaml.safe_load(fh)
    for tag in rule.get("tags", []):
        m = re.fullmatch(r"attack\.(t\d{4}(?:\.\d{3})?)", tag)
        if m:
            techs.setdefault(m.group(1).upper(), []).append(rule["title"])

layer = {
    "name": "Detections coverage (Sigma rules)",
    "versions": {"attack": "17", "navigator": "5.1.0", "layer": "4.5"},
    "domain": "enterprise-attack",
    "description": "Techniques covered by rules in this repo",
    "techniques": [
        {"techniqueID": t, "score": 1, "color": "#2b7bba", "comment": "; ".join(titles)}
        for t, titles in sorted(techs.items())
    ],
}
with open("docs/navigator-layer.json", "w", encoding="utf-8") as fh:
    json.dump(layer, fh, indent=2)
print(len(techs), "techniques:", ", ".join(sorted(techs)))