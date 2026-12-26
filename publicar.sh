#!/bin/bash
# Guarda las fichas del día en la rama principal. Cloudflare detecta el cambio y publica la carpeta "sitio".
set -euo pipefail
git config user.name "fabrica"
git config user.email "fabrica@users.noreply.github.com"
git add estado.json resumen.md sitio
if git diff --cached --quiet; then echo "Sin cambios"; exit 0; fi
git commit -qm "Fichas del día"
git push -q origin HEAD
echo "Web actualizada"
