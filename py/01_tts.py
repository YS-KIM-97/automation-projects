import argparse, subprocess, tempfile, os, json
from pathlib import Path

ROOT = Path(os.path.expanduser("~/Desktop/automation-projects"))
CFG  = json.loads((ROOT/"config/settings.json").read_text(encoding="utf-8"))

def split_lines(text, max_len=70):
    lines=[]
    for raw in text.splitlines():
        s=raw.strip()
        if not s: continue
        while len(s)>max_len:
            lines.append(s[:max_len]); s=s[max_len:]
        lines.append(s)
    return lines

def say_to_aiff(voice, text, aiff_path):
    subprocess.run(["say","-v",voice,"-o",aiff_path,"--data-format=LEI16@22050",text], check=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", default=str(ROOT/"work/input/script.txt"))
    ap.add_argument("--wav", default=str(ROOT/"work/output/audio.wav"))
    ap.add_argument("--srt", default=str(ROOT/"work/output/captions.srt"))
    # config 기본값 사용, 필요 시 CLI로 덮어쓰기
    ap.add_argument("--voice", default=CFG.get("voice","Jian (Premium)"))
    ap.add_argument("--rate", type=int, default=CFG.get("rate",165))
    ap.add_argument("--pitch", type=int, default=CFG.get("pitch",58))
    ap.add_argument("--pitchmod", type=int, default=CFG.get("pitchmod",18))
    ap.add_argument("--volume", type=float, default=CFG.get("volume",0.9))
    ap.add_argument("--pause-ms", type=int, default=CFG.get("pause_ms",300))
    args=ap.parse_args()

    Path(ROOT/"work/output").mkdir(parents=True, exist_ok=True)

    text = Path(args.inp).read_text(encoding="utf-8")
    lines = split_lines(text)

    tmp=Path(tempfile.mkdtemp()); parts=[]
    CPS=12.5; MIN=2.0; t=0.0; srt=[]; idx=1
    pre=f"[[rate {args.rate}]][[pbas {args.pitch}]][[pmod {args.pitchmod}]][[volm {args.volume}]]"

    def ts(x):
        ms=int((x%1)*1000); sec=int(x)%60; m=(int(x)//60)%60; h=int(x)//3600
        return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

    for line in lines:
        speech = pre + " " + line + f" [[slnc {args.pause_ms}]]"
        aiff = tmp/f"p{idx:04d}.aiff"; wav = tmp/f"p{idx:04d}.wav"
        say_to_aiff(args.voice, speech, str(aiff))
        subprocess.run(["ffmpeg","-y","-i",str(aiff),str(wav)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        parts.append(str(wav))
        dur = max(MIN, len(line)/CPS + 0.6) + (args.pause_ms/1000.0)
        srt.append(f"{idx}\n{ts(t)} --> {ts(t+dur)}\n{line}\n")
        t += dur; idx+=1

    concat=tmp/"list.txt"
    concat.write_text("\n".join([f"file '{p}'" for p in parts]), encoding="utf-8")
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(ROOT/"work/output/audio.wav")], check=True)
    Path(ROOT/"work/output/captions.srt").write_text("".join(srt), encoding="utf-8")
    print("[OK] audio.wav + captions.srt 생성")
