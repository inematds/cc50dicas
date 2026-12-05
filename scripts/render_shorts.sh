#!/usr/bin/env bash
# Renderiza os shorts 9:16 (motor cardshorts, voz local do Nei), um por vez, cada um na sua vaga de GPU.
# Uso: scripts/render_shorts.sh [--forcar] [N ...]     (sem N = os 50)
# Pula o que já tem MP4, a menos que --forcar. Log em videos/render.log.
set -u
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
CS="$HOME/projetos/cardshorts"
FORCAR=0
[ "${1:-}" = "--forcar" ] && { FORCAR=1; shift; }
python3 "$RAIZ/scripts/gerar_roteiros.py" "$@" || exit 1
LOG="$RAIZ/videos/render.log"
ok=0; falha=0
for d in "$RAIZ"/videos/individuais/*/; do
  nome="$(basename "$d")"; n="${nome%%-*}"; n=$((10#$n))
  if [ $# -gt 0 ] && ! printf '%s\n' "$@" | grep -qx "$n"; then continue; fi
  mp4="$d/cc50dicas-$nome.mp4"
  if [ -s "$mp4" ] && [ $FORCAR = 0 ]; then echo "pula $nome (já existe)"; continue; fi
  echo "== $(date +%H:%M) $nome" | tee -a "$LOG"
  if (cd "$CS" && timeout 1800 "$HOME/projetos/wifi/scripts/fila-vaga" gpu "cc50dicas-$nome" -- \
        python3 cardshorts.py montar "$d/roteiro.yaml") >> "$LOG" 2>&1 && [ -s "$mp4" ]; then
    seg=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$mp4")
    echo "ok $nome ${seg}s" | tee -a "$LOG"; ok=$((ok+1))
  else
    echo "FALHOU $nome" | tee -a "$LOG"; falha=$((falha+1))
  fi
done
echo "fim: $ok ok, $falha falhas" | tee -a "$LOG"
[ $falha = 0 ]
