import json

with open("switch_config.json") as f:
    cfg = json.load(f)

print(type(cfg))
for v in cfg["vlans"]:
    print(v["id"], v["name"])
print(cfg["access_ports"][0]["interface"])