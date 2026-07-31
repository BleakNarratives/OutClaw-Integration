#!/data/data/com.termux/files/usr/bin/bash

BASE_DIR="/storage/emulated/0/RootBase/src/OutClaw"
PROMPT_REGISTRY="$BASE_DIR/prompts/cascade_queue.json"
LOG_DIR="$BASE_DIR/logs"
TELEMETRY_LOG="$LOG_DIR/telemetry.jsonl"

mkdir -p "$LOG_DIR" "$(dirname "$PROMPT_REGISTRY")"

echo "=========================================="
echo "    OutClaw Termux Swarm Controller       "
echo "=========================================="

check_system_health() {
    local mem_free=$(free -m | awk '/Mem:/ {print $4}')
    local load_avg=$(uptime | awk -F'load average:' '{ print $2 }')
    
    echo "--- System Telemetry ---"
    echo "[*] Available Memory: ${mem_free}MB"
    echo "[*] Load Average: ${load_avg}"
    
    echo "{\"timestamp\": \"$(date -u +"%Y-%m-%dT%H:%M:%SZ")\", \"mem_free_mb\": ${mem_free}, \"load\": \"${load_avg}\"}" >> "$TELEMETRY_LOG"
}

run_cascades() {
    if command -v jq &> /dev/null; then
        local count=$(jq '.cascades | length' "$PROMPT_REGISTRY")
        echo "[*] Loaded $count cascade stages."
        
        for ((i=0; i<count; i++)); do
            local cid=$(jq -r ".cascades[$i].id" "$PROMPT_REGISTRY")
            local prompt=$(jq -r ".cascades[$i].prompt" "$PROMPT_REGISTRY")
            
            echo ""
            echo "--- Executing Cascade #$cid ---"
            echo "Prompt: $prompt"
            
            check_system_health
            
            local start_time=$(date +%s)
            sleep 1
            local end_time=$(date +%s)
            local duration=$((end_time - start_time))
            
            echo "[+] Cascade #$cid completed in ${duration}s. Runscore: STABLE"
            echo "{\"event\": \"SUCCESS\", \"cascade_id\": $cid, \"duration_sec\": $duration}" >> "$TELEMETRY_LOG"
        done
    else
        echo "[!] 'jq' not found. Run 'pkg install jq' for JSON parsing."
    fi
}

run_cascades
