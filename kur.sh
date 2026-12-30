#!/usr/bin/env bash
# Kod Burada kurulumu: bash kur.sh <skill...|hepsi> [--guncelle]
set -euo pipefail

SKILLS="ongun ozkan sirbistan imamoglu"
DEPO="karadenizsefiri/kod-burada"
URL="${KOD_BURADA_URL:-}"
KOK="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
KULLANIM="Kullanım: kur.sh <ongun | ozkan | sirbistan | imamoglu | hepsi> [--guncelle]"

# Her şey fonksiyonda: yarım inen bir betik "| bash" ile yarım çalışmasın.
main() {
  local guncelle=0 istenen="" a ad kaynak hedef yedek surum son etiket
  for a in "$@"; do
    case "$a" in
      --guncelle) guncelle=1 ;;
      hepsi) istenen="$SKILLS" ;;
      ongun|ozkan|sirbistan|imamoglu) istenen="$istenen $a" ;;
      *) echo "Bilinmeyen: $a. $KULLANIM" >&2; return 1 ;;
    esac
  done
  [ -n "$istenen" ] || { echo "$KULLANIM" >&2; return 1; }

  # main değil son sürüm kurulur. API yerine yönlendirme: oran sınırı yok.
  if [ -z "$URL" ]; then
    son=$(curl -fsSLI -o /dev/null -w '%{url_effective}' "https://github.com/$DEPO/releases/latest") || son=""
    etiket="${son##*/releases/tag/}"
    if ! [[ "$son" == */releases/tag/* && "$etiket" =~ ^v\.?[0-9][0-9.]*$ ]]; then
      echo "Son sürüm etiketi çözülemedi (https://github.com/$DEPO/releases/latest). Bağlantınızı denetleyip yeniden deneyin." >&2
      return 1
    fi
    echo "Sürüm etiketi: $etiket"
    URL="https://codeload.github.com/$DEPO/tar.gz/refs/tags/$etiket"
  fi

  TMP_KB=$(mktemp -d)
  trap 'rm -rf "$TMP_KB"' EXIT
  mkdir "$TMP_KB/depo"
  curl -fsSL "$URL" -o "$TMP_KB/depo.tar.gz"
  tar -xzf "$TMP_KB/depo.tar.gz" -C "$TMP_KB/depo" --strip-components=1

  for ad in $(printf '%s\n' $istenen | sort -u); do
    kaynak="$TMP_KB/depo/skills/$ad"
    hedef="$KOK/skills/$ad"
    [ -f "$kaynak/SKILL.md" ] || { echo "Arşivde bulunamadı: $ad" >&2; return 1; }
    if [ -e "$hedef" ]; then
      if [ "$guncelle" = 0 ]; then
        echo "$ad zaten kurulu, dokunulmadı (güncellemek için --guncelle)."
        continue
      fi
      # Yedek skills/ dışında durur, yoksa ikinci bir skill olarak yüklenir.
      yedek="$KOK/skills-yedek/$ad-$(date +%Y%m%d-%H%M%S)"
      mkdir -p "$KOK/skills-yedek"
      mv "$hedef" "$yedek"
      echo "Eski kopya: $yedek"
    fi
    mkdir -p "$KOK/skills"
    cp -r "$kaynak" "$hedef"
    surum=$(sed -n 's/^## \(v\.[0-9]\.[0-9]\).*/\1/p' "$hedef/CHANGELOG.md" | head -n 1)
    echo "$ad $surum kuruldu: $hedef"
  done
}

main "$@"
