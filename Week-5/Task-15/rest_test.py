import json
import requests

base = "https://jsonplaceholder.typicode.com"

r = requests.get(base + "/posts/1")
print("GET", r.status_code)
print(json.dumps(r.json(), indent=2))

with open("switch_config.json") as f:
    cfg = json.load(f)

r = requests.post(base + "/posts", json=cfg)
print("POST", r.status_code)
print(json.dumps(r.json(), indent=2))

# Errors
# 1. fa0/4 CORE1 (vlan1) 2. interface 20 (standby)