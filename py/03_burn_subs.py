import argparse, subprocess, os, json
from pathlib import Path

ROOT = Path(os.path.expanduser("~/Desktop/automation-projects"))
CFG  = json.loads((ROOT/"config/settings.json").read_text(encoding="utf-8"))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", default=str(ROOT/"work/output/final.mp4"))
    ap.add_argument("--srt", default=str(ROOT/"work/output/captions.srt"))
    ap.add_argument("--out", default=str(ROOT/"work/output/final_sub.mp4"))
    ap.add_argument("--fontsize", type=int, default=CFG.get("subtitle_fontsize",32))
    ap.add_argument("--marginv",  type=int, default=CFG.get("subtitle_margin_v",260))
    args=ap.parse_args()

    vf=f"subtitles={args.srt}:force_style='Alignment=2,Fontsize={args.fontsize},Outline=2,MarginV={args.marginv}'"
    subprocess.run(["ffmpeg","-y","-i",args.inp,"-vf",vf,"-c:a","copy",args.out], check=True)
    print("[OK] final_sub.mp4 생성(자막 번인)")
