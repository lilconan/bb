#!/bin/bash
# 1단계: 이미 공개되어 있는 데이터 파일을 내려받는다.
# 내려받다가 끊기면 다시 실행하면 이어서 받는다(curl -C -).
# 이미지가 들어 있는 묶음(jaicards의 *.zip)은 받지 않는다.

set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DL="$ROOT/data/downloads"
UA="metadata-collector/0.1"
MANIFEST="$DL/_manifest.jsonl"
mkdir -p "$DL"

fetch() { # 폴더이름 주소 저장할파일이름
  local dir="$DL/$1" url="$2" name="$3"
  mkdir -p "$dir"
  echo "[$(date '+%H:%M:%S')] 받는 중: $1/$name"
  if curl -L --fail --retry 5 --retry-delay 20 -C - -sS -A "$UA" -o "$dir/$name" "$url"; then
    local bytes; bytes=$(wc -c < "$dir/$name" | tr -d ' ')
    printf '{"dir":"%s","file":"%s","url":"%s","bytes":%s,"fetched_at":"%s"}\n' "$1" "$name" "$url" "$bytes" "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$MANIFEST"
    echo "[$(date '+%H:%M:%S')] 완료: $1/$name ($bytes bytes)"
  else
    echo "[$(date '+%H:%M:%S')] 실패: $1/$name"
  fi
}

HF="https://huggingface.co/datasets"

# 작은 파일부터 받는다.
fetch romance-trope-taxonomy "$HF/Dimazales/romance-trope-taxonomy/resolve/main/tropes.jsonl" tropes.jsonl
fetch romance-trope-taxonomy "$HF/Dimazales/romance-trope-taxonomy/resolve/main/tropes.csv" tropes.csv
fetch romance-trope-taxonomy "$HF/Dimazales/romance-trope-taxonomy/resolve/main/README.md" README.md
fetch romance-trope-taxonomy "$HF/Dimazales/romance-trope-taxonomy/resolve/main/LICENSE" LICENSE
fetch fantasy-romance-trope-spice "$HF/bitemporal/fantasy-romance-trope-spice-taxonomy/resolve/main/data/fantasy-romance-trope-spice-taxonomy.json" taxonomy.json
fetch fantasy-romance-trope-spice "$HF/bitemporal/fantasy-romance-trope-spice-taxonomy/resolve/main/data/fantasy-romance-trope-spice-taxonomy.csv" taxonomy.csv
fetch fantasy-romance-trope-spice "$HF/bitemporal/fantasy-romance-trope-spice-taxonomy/resolve/main/README.md" README.md
fetch fantasy-romance-trope-spice "$HF/bitemporal/fantasy-romance-trope-spice-taxonomy/resolve/main/LICENSE" LICENSE
fetch chub-cards "$HF/raincandy-u/chub-ai-cards/resolve/main/chub_cards.parquet" chub_cards.parquet
fetch chub-cards-zh "$HF/raincandy-u/chub-ai-cards-zh/resolve/main/chub_cards_cn.parquet" chub_cards_cn.parquet
fetch webnovelbench "$HF/Oedon42/webnovelbench/resolve/main/README.md" README.md
fetch jaicards "$HF/AUTOMATIC/jaicards/resolve/main/README.md" README.md
fetch ao3-meta "$HF/trentmkelly/archiveofourown-meta/resolve/main/README.md" README.md

# 큰 파일
fetch jaicards "$HF/AUTOMATIC/jaicards/resolve/main/cards-js.7z" cards-js.7z
fetch webnovelbench "$HF/Oedon42/webnovelbench/resolve/main/full_novel_data.json" full_novel_data.json
fetch ao3-meta "$HF/trentmkelly/archiveofourown-meta/resolve/main/combined_metadata.jsonl" combined_metadata.jsonl

echo "[$(date '+%H:%M:%S')] 내려받기 단계 종료"
