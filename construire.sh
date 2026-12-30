#!/usr/bin/env bash
# Construit PhotoCraft 0.25.0 pour macOS 10.13 (Intel). À lancer sur un Mac.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
for tool in git cargo rustup python3 xcrun; do
  command -v "$tool" >/dev/null || { echo "Outil manquant : $tool (voir LISEZMOI.md)"; exit 1; }
done
SRC="$HERE/photocraft"
[ -e "$SRC" ] && { echo "Supprimez d'abord le dossier $SRC"; exit 1; }

# Récupère un dépôt à une révision précise.
fetch() { # dossier dépôt révision
  git init -q "$1"
  git -C "$1" fetch -q --depth 1 "https://github.com/storytold/$2.git" "$3"
  git -C "$1" checkout -q FETCH_HEAD
}
fetch "$SRC" photocraft refs/tags/v0.25.0
# Traductions (dont le français) et polices, aux révisions de la version officielle.
fetch "$HERE/craft-i18n" craft-i18n "$(tr -d '[:space:]' < "$SRC/craft-i18n.rev")"
fetch "$HERE/craft-fonts" craft-fonts cc9269cd8d8258785dac603fba3122e5d2556795
export CRAFT_I18N_DIR="$HERE/craft-i18n" CRAFT_I18N_REQUIRED=1
export CRAFT_FONTS_DIR="$HERE/craft-fonts" CRAFT_FONTS_REQUIRED=1

cd "$SRC"
python3 "$HERE/patch.py" "$SRC"
rustup target add x86_64-apple-darwin
# Script d'empaquetage officiel, désormais réglé sur 10.13.
bash packaging/macos/package.sh --arch x86_64

# Contrôle : un de ces éléments empêcherait le démarrage sur 10.13.
APP="$SRC/target/macos-package/PhotoCraft.app"
for f in "$APP/Contents/MacOS/PhotoCraft" "$APP/Contents/MacOS/photocraft-cli"; do
  if nm -u "$f" | grep -E "_SecTrustEvaluateWithError|_NSAppearanceNameDarkAqua"; then
    echo "ERREUR : symbole absent de 10.13 dans $f"; exit 1
  fi
  if otool -l "$f" | grep -A2 "cmd LC_LOAD_DYLIB" | grep -E "UserNotifications|UniformTypeIdentifiers|ScreenCaptureKit|SwiftUI|Combine"; then
    echo "ERREUR : bibliothèque absente de 10.13 dans $f"; exit 1
  fi
done

rm -rf "$HERE/sortie"
mkdir -p "$HERE/sortie"
cp "$SRC"/dist/release/*.dmg "$HERE/sortie/PhotoCraft-0.25.0-macos-10.13.dmg"
echo "Terminé : $HERE/sortie"
