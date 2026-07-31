#!/data/data/com.termux/files/usr/bin/bash

# OutClaw Downloads Integration & Repo Sync Script
TARGET_DIR="/storage/emulated/0/RootBase/src/OutClaw"
DOWNLOADS_DIR="/storage/emulated/0/Download"

mkdir -p "$TARGET_DIR"

echo "[*] Scanning for OutClaw zip/tar archives in Downloads..."
found_archive=$(find "$DOWNLOADS_DIR" -iname "*outclaw*.zip" -o -iname "*outclaw*.tar*" | tail -n 1)

if [ -n "$found_archive" ]; then
    echo "[+] Found archive: $found_archive"
    echo "[*] Extracting directly into $TARGET_DIR..."
    
    if [[ "$found_archive" == *.zip ]]; then
        unzip -qo "$found_archive" -d "$TARGET_DIR"
    elif [[ "$found_archive" == *.tar* ]]; then
        tar -xf "$found_archive" -C "$TARGET_DIR"
    fi
    echo "[+] Extraction complete."
else
    echo "[!] No local OutClaw archive found in Downloads. Checking git status or cloning branch..."
    if [ -d "$TARGET_DIR/.git" ]; then
        cd "$TARGET_DIR" && git pull origin main
    else
        echo "[*] Initializing repository structure..."
    fi
fi
