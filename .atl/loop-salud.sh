#!/usr/bin/env bash
# Loop de descarga gated --one para playlist Salud (17 fuentes). Lanzar desde la RAIZ del repo.
URL="https://www.youtube.com/playlist?list=PLqe2XRWDm9REqz7nMPkuwEvYHYWQBti0t"
LOG=".atl/scratch/salud-descarga.log"
declare -A FAILS
done_count=0; fails_total=0
echo "[$(date +%T)] INICIO loop salud v2 (exit codes reales)" | tee -a "$LOG"
while [ $done_count -lt 17 ] && [ $fails_total -lt 20 ]; do
  python -X utf8 .atl/descarga_playlist.py "$URL" salud --budget 17 --one --defer-gate > .atl/scratch/salud-last.txt 2>&1
  rc=$?
  tail -1 .atl/scratch/salud-last.txt | tee -a "$LOG"
  vid=$(grep -o "[A-Za-z0-9_-]\{11\}" .atl/scratch/salud-last.txt | head -1)
  if [ $rc -eq 0 ]; then
    f=$(ls -t .atl/scratch/salud/*.md 2>/dev/null | head -1)
    if [ -n "$f" ]; then git mv "$f" "raw/salud-fitness/$(basename "$f")" 2>/dev/null; fi
    done_count=$((done_count+1)); echo "[$(date +%T)] OK ($done_count/17)" | tee -a "$LOG"
  elif [ $rc -eq 7 ]; then
    sleep 30
  elif [ $rc -eq 8 ]; then
    vid2=$(grep -o "[A-Za-z0-9_-]\{11\}" .atl/scratch/salud-last.txt | head -1)
    FAILS[$vid2]=$(( ${FAILS[$vid2]:-0} + 1 )); fails_total=$((fails_total+1))
    echo "[$(date +%T)] FAIL $vid2 (acum ${FAILS[$vid2]})" | tee -a "$LOG"
  elif [ $rc -eq 3 ] || [ $rc -eq 4 ]; then
    echo "[$(date +%T)] TRAMO-CERRADO (exit $rc): rotar salida. ABORT." | tee -a "$LOG"; exit $rc
  elif [ $rc -eq 5 ]; then
    sleep 60
  else
    sleep 20
  fi
done
echo "[$(date +%T)] FIN loop: $done_count/17 descargadas" | tee -a "$LOG"
