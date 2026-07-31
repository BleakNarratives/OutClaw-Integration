#!/data/data/com.termux/files/usr/bin/bash

BASE_DIR="/storage/emulated/0/RootBase/src/OutClaw"
cd "$BASE_DIR" || exit 1

echo "=========================================="
echo "    OutClaw Archive Inspection Tool       "
echo "=========================================="

echo "[*] Scanning for local zip/tar archives..."
archives=$(find . -maxdepth 2 \( -name "*.zip" -o -name "*.tar*" -o -name "*.tgz" \))

if [ -z "$archives" ]; then
    echo "[!] No archives found in $BASE_DIR."
    exit 0
fi

for arch in $archives; do
    echo ""
    echo "------------------------------------------"
    echo "[+] Inspecting Archive: $arch"
    echo "------------------------------------------"
    
    if [[ "$arch" == *.zip ]]; then
        unzip -l "$arch"
    elif [[ "$arch" == *.tar.gz || "$arch" == *.tgz ]]; then
        tar -tzf "$arch"
    elif [[ "$arch" == *.tar ]]; then
        tar -tf "$arch"
    fi
done

echo ""
echo "=========================================="
echo "To unpack all archives in place, run:"
echo "for f in *.zip; do [ -e \"\$f\" ] && unzip -qo \"\$f\"; done"
echo "=========================================="
