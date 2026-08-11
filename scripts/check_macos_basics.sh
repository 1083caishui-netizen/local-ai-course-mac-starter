#!/usr/bin/env bash
set -euo pipefail

echo "macOS version:"
sw_vers

echo
echo "Hardware:"
sysctl -n machdep.cpu.brand_string 2>/dev/null || true
sysctl -n hw.memsize | awk '{ printf "Memory: %.1f GB\n", $1 / 1024 / 1024 / 1024 }'

echo
echo "Disk space:"
df -h /

echo
echo "Note: This script does not download models or change system settings."
