import argparse, json, os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(os.path.expanduser("~/Desktop/automation-projects"))
FIXED=["실화사연","감동사연","반전드라마","사연라디오","오디오북","가족갈등","50대","60대","70대"]

def make_thumb(title, out):
    W,H=1280,720
    img=Image.new("RGB",(W,H),(15,15,15))
    d=ImageDraw.Draw(img)
    font=ImageFont.truetype("/System/Library/Fonts/AppleSDGothicNeoB.ttf",110)
    t=title[:13]; tw,th=d.textbbox((0,0),t,font=font)[2:]
    d.text(((W-tw)//2,(H-th)//2), t, font=font, fill=(240,240,240))
    img.save(out, quality=95)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--script", default=str(ROOT/"work/input/script.txt"))
    ap.add_argument("--out",    default=str(ROOT/"work/output"))
    args=ap.parse_args()

    out=Path(args.out); out.mkdir(parents=True, exist_ok=True)
    lines=Path(args.script).read_text(encoding="utf-8").splitlines()
    first=next((l for l in lines if l.strip()), "조용한 밤, 오래된 편지 하나.")
    title=(first[:16]+"…") if len(first)>16 else first
    desc=first+"\n\n—\n사연 기반 오디오북 채널"
    tags=FIXED

    (out/"meta.json").write_text(json.dumps({"title":title,"description":desc,"tags":tags}, ensure_ascii=False, indent=2), encoding="utf-8")
    (out/"TITLE.txt").write_text(title, encoding="utf-8")
    (out/"DESC.txt").write_text(desc, encoding="utf-8")
    (out/"TAGS.txt").write_text(",".join(tags), encoding="utf-8")
    make_thumb(title, str(out/"thumb.jpg"))
    print("[OK] meta.json + thumb.jpg 생성")
