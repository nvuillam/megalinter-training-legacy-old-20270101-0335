#!/bin/sh
LOGS=$1
for f in "$LOGS"/*.log; do
  [ -e "$f" ] || continue
  gzip "$f"
done
echo "Rotated logs in $LOGS"
