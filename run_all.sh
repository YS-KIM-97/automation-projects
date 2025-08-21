#!/usr/bin/env bash
set -euo pipefail

ROOT="$HOME/Desktop/automation-projects"
cd "$ROOT"

# (옵션) 가상환경 자동 활성화
if [ -d "$HOME/bgg-venv" ]; then
  # 너가 이전에 만든 venv 재사용
  source "$HOME/bgg-venv/bin/activate"
fi

# 1) 대본 생성 (주제 바꾸고 싶으면 --topic 수정)
python3 py/00_gen_script.py --topic "가족 갈등과 화해, 노후의 선택" \
  | tee -a logs/$(date +%F).log

# 2) TTS + SRT
python3 py/01_tts.py \
  --in  work/input/script.txt \
  --wav work/output/audio.wav \
  --srt work/output/captions.srt \
  | tee -a logs/$(date +%F).log

# 3) 영상 조립
python3 py/02_assemble.py \
  --audio  work/output/audio.wav \
  --images work/input/images \
  --driving work/input/driving/drive.mp4 \
  --out work/output/final.mp4 \
  | tee -a logs/$(date +%F).log

# 4) 자막 번인
python3 py/03_burn_subs.py \
  --in  work/output/final.mp4 \
  --srt work/output/captions.srt \
  --out work/output/final_sub.mp4 \
  | tee -a logs/$(date +%F).log

# 5) 메타데이터/썸네일
python3 py/04_metadata.py \
  --script work/input/script.txt \
  --out work/output \
  | tee -a logs/$(date +%F).log

echo "[DONE] $(date)  => work/output/final_sub.mp4, thumb.jpg, meta.json" | tee -a logs/$(date +%F).log
