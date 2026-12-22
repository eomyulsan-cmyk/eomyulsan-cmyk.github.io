#!/usr/bin/env bash
# 매일 오전 8시(한국 시간) 날씨 갱신용 래퍼.
# 1) weather 명령으로 주요 6개 거점 오늘 날씨를 data/weather.json 에 저장
# 2) 변경이 있으면 커밋하고 GitHub Pages(main)로 푸시
#
# 사용법:
#   bash scripts/update-weather.sh              # 오늘(한국 날짜)
#   bash scripts/update-weather.sh 2026-12-22   # 특정 날짜
set -euo pipefail
cd "$(dirname "$0")/.."

python3 scripts/update-weather.py "${1:-}"

if git diff --quiet -- data/weather.json && git diff --cached --quiet -- data/weather.json; then
  echo "data/weather.json 변경 없음 — 커밋하지 않습니다."
  exit 0
fi

git add data/weather.json
git commit -m "data: 순례길 6개 거점 날씨 갱신 ($(TZ=Asia/Seoul date +%F))"
git push origin main
echo "날씨 갱신·푸시 완료"
