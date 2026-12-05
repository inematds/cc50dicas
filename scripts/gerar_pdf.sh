#!/usr/bin/env bash
# Gera pdf/cc50dicas-{pt,en,es}.pdf a partir de guia/imprimir.html (e en/, es/).
# Uso: scripts/gerar_pdf.sh   (rode depois de scripts/gerar_site.py)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p pdf
CHROME="$(ls -d ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome 2>/dev/null | sort -V | tail -1)"
[ -x "$CHROME" ] || CHROME="$(command -v chromium || command -v google-chrome)"
for l in pt en es; do
  src="guia/imprimir.html"; [ "$l" = pt ] || src="guia/$l/imprimir.html"
  timeout 180 "$CHROME" --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer \
    --virtual-time-budget=8000 --print-to-pdf="pdf/cc50dicas-$l.pdf" "file://$PWD/$src" 2>/dev/null
  echo "pdf/cc50dicas-$l.pdf $(du -h "pdf/cc50dicas-$l.pdf" | cut -f1)"
done
