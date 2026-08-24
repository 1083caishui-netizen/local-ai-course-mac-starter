#!/usr/bin/env bash
set -euo pipefail

echo "macOS version:"
sw_vers

echo
echo "Hardware:"
echo "Architecture: $(uname -m)"
system_profiler SPHardwareDataType -detailLevel mini 2>/dev/null \
  | awk -F': ' '/Model Name|Chip|Processor Name|Memory|型号|芯片|内存/ { print }' \
  || true
sysctl -n hw.memsize | awk '{ printf "Memory: %.1f GB\n", $1 / 1024 / 1024 / 1024 }'

echo
echo "Disk space:"
df -h /

echo
echo "Note: This script does not download models or change system settings."
