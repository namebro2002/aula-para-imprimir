#!/bin/bash
# Guarda los cambios y deja en la rama "web" solo la página terminada. Cloudflare publica esa rama.
set -euo pipefail
git config user.name "fabrica"
git config user.email "fabrica@users.noreply.github.com"
git add estado.json resumen.md sitio
git diff --cached --quiet || git commit -qm "Fichas del día"
git push -q origin HEAD
arbol=$(git rev-parse HEAD:sitio)
if git fetch -q origin web 2>/dev/null; then
  previo=$(git rev-parse FETCH_HEAD)
  [ "$(git rev-parse "$previo^{tree}")" = "$arbol" ] && { echo "La web ya está al día"; exit 0; }
  nuevo=$(git commit-tree "$arbol" -p "$previo" -m "Actualizar web")
else
  nuevo=$(git commit-tree "$arbol" -m "Primera versión de la web")
fi
git push -q origin "$nuevo:refs/heads/web"
echo "Web actualizada"
