import argparse, math, os, json
from pathlib import Path
from moviepy.editor import AudioFileClip, ImageClip, VideoFileClip, concatenate_videoclips, CompositeVideoClip, ColorClip

ROOT = Path(os.path.expanduser("~/Desktop/automation-projects"))
CFG  = json.loads((ROOT/"config/settings.json").read_text(encoding="utf-8"))

def overlay_black(clip, opacity):
    black = ColorClip(size=clip.size, color=(0,0,0)).set_duration(clip.duration).set_opacity(opacity)
    return CompositeVideoClip([clip, black])

def build_intro(images_dir, intro_minutes, hold=4.0, fps=30):
    imgs=[p for p in sorted(Path(images_dir).glob("*")) if p.suffix.lower() in (".jpg",".jpeg",".png",".webp")]
    need=max(1,int((intro_minutes*60)/hold))
    if not imgs:
        return ColorClip(size=(1280,720), color=(0,0,0)).set_duration(intro_minutes*60).set_fps(fps)
    picks=(imgs*math.ceil(need/len(imgs)))[:need]
    clips=[ImageClip(str(p)).set_duration(hold) for p in picks]
    return concatenate_videoclips(clips).set_fps(fps)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--audio",  default=str(ROOT/"work/output/audio.wav"))
    ap.add_argument("--images", default=str(ROOT/"work/input/images"))
    ap.add_argument("--driving",default=str(ROOT/"work/input/driving/drive.mp4"))
    ap.add_argument("--out",    default=str(ROOT/"work/output/final.mp4"))
    ap.add_argument("--overlay", type=float, default=CFG.get("overlay",0.6))
    ap.add_argument("--intro-min", type=float, default=CFG.get("intro_minutes",3.5))
    args=ap.parse_args()

    audio=AudioFileClip(args.audio)
    intro=build_intro(args.images, args.intro_min)
    rest=max(0, audio.duration - intro.duration)

    base=VideoFileClip(args.driving)
    reps=math.ceil(rest/base.duration) if base.duration>0 else 1
    driving=concatenate_videoclips([base]*reps).subclip(0,rest).set_fps(30)

    video=concatenate_videoclips([intro,driving]).set_audio(audio)
    overlay=overlay_black(video, args.overlay)
    overlay.write_videofile(args.out, codec="libx264", audio_codec="aac", fps=30, threads=4)
    print("[OK] final.mp4 생성")
