#!/data/data/com.termux/files/usr/bin/bash

BASE_DIR="/storage/emulated/0/RootBase/src/OutClaw"
cd "$BASE_DIR" || exit 1

echo "=========================================="
echo "    OutClaw Terminal Swarm Pipeline       "
echo "=========================================="

# Ensure safe directory is configured
git config --global --add safe.directory "$BASE_DIR" 2>/dev/null

echo "[*] Step 1: Syncing repository and updates..."
bash sync_repo.sh

echo "[*] Step 2: Preloading prompt registry..."
bash prompt_loader.sh

echo "[*] Step 3: Patching workspace manifest..."
python3 patch_manifest.py

echo "[*] Step 4: Executing Swarm & Telemetry Engine..."
bash swarm_monitor.sh

echo "[*] Step 5: Generating visualizer & runscore analytics..."
python3 telemetry_visualizer.py

echo "=========================================="
echo "    Sprint Complete - Ready for Action    "
echo "=========================================="
