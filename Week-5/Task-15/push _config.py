import json

DEVICES = [("SW1", "192.168.99.11"),
           ("SW2", "192.168.99.12"),
           ("SW3", "192.168.99.13")]

with open("switch_config.json") as f:
    cfg = json.load(f)

def build_commands(cfg):
    cmds = ["configure terminal"]
    for v in cfg["vlans"]:
        cmds += [f"vlan {v['id']}", f" name {v['name']}", " exit"]
    cmds.append(f"banner motd #{cfg['banner_motd']}#")
    for p in cfg["access_ports"]:
        cmds += [f"interface {p['interface']}",
                 f" description {p['description']}",
                 f" switchport mode {p['mode']}",
                 f" switchport access vlan {p['vlan']}",
                 " exit"]
    cmds += ["end", "copy running-config startup-config"]
    return cmds

commands = build_commands(cfg)

for name, ip in DEVICES:
    with open(f"{name}_push.txt", "w") as out:
        out.write("\n".join(commands) + "\n")
    print(f"=== {name} ({ip}): {len(commands)} commands generated ===")
    print("\n".join(commands))
    print()

