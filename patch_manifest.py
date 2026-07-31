#!/data/data/com.termux/files/usr/bin/python3

import os
import json

BASE_DIR = "/storage/emulated/0/RootBase/src/OutClaw"
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")

def patch_config():
    print(f"[*] Inspecting workspace manifest at {BASE_DIR}...")
    
    config_data = {
        "swarming_enabled": True,
        "runtime_env": "termux",
        "cascade_monitoring": True,
        "telemetry_active": True
    }
    
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                existing = json.load(f)
            existing.update(config_data)
            config_data = existing
            print("[+] Merged existing configuration schema.")
        except Exception:
            print("[!] Existing config malformed. Overwriting with clean schema.")
            
    with open(CONFIG_FILE, "w") as f:
        json.dump(config_data, f, indent=2)
        
    print(f"[+] Workspace manifest successfully updated and patched.")

if __name__ == "__main__":
    patch_config()
