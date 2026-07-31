#!/data/data/com.termux/files/usr/bin/bash

BASE_DIR="/storage/emulated/0/RootBase/src/OutClaw"
REPO_URL="https://github.com/BleakNarratives/OutClaw-Integration.git"

mkdir -p "$BASE_DIR"
cd "$BASE_DIR" || exit 1

git config --global --add safe.directory "$BASE_DIR" 2>/dev/null

if [ -d ".git" ]; then
    echo "[*] Repository already initialized. Checking branch compatibility..."
    git remote set-url origin "$REPO_URL" 2>/dev/null || git remote add origin "$REPO_URL"
    
    # Auto-detect default remote branch (main vs master)
    git fetch origin
    REMOTE_BRANCH=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@^refs/remotes/origin/@@')
    if [ -z "$REMOTE_BRANCH" ]; then
        REMOTE_BRANCH="main"
    fi
    
    git checkout -B "$REMOTE_BRANCH" "origin/$REMOTE_BRANCH" 2>/dev/null || git pull origin "$REMOTE_BRANCH"
else
    echo "[*] Initializing clean clone sequence..."
    TEMP_CLONE=$(mktemp -d)
    git clone "$REPO_URL" "$TEMP_CLONE"
    if [ -d "$TEMP_CLONE/.git" ]; then
        cp -r "$TEMP_CLONE/.git" "$BASE_DIR/"
        rm -rf "$TEMP_CLONE"
        git checkout -f 2>/dev/null
        echo "[+] Successfully synchronized repository files into $BASE_DIR"
    else
        echo "[!] Clone failed. Check network or repository access."
        rm -rf "$TEMP_CLONE"
    fi
fi
