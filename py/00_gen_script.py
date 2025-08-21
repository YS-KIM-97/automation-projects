from pathlib import Path
import argparse, random, json, os

ROOT = Path(os.path.expanduser("~/Desktop/automation-projects"))

OPENERS = [
  "어느 조용한 골목, 낡은 등불 아래에서 이야기는 시작됩니다.",
  "그날따라 바람이 유난히 차가웠습니다.",
  "문득, 오래된 상자 하나가 저를 멈춰 세웠습니다."
]
MORALE = [
  "우리는 종종 늦게서야 서로의 마음을 이해합니다.",
  "용서는 시간을 거슬러 가장 따뜻한 손을 내밉니다.",
  "가까울수록 말이 어려운 법이죠."
]

def build(topic: str) -> str:
    r = [random.choice(OPENERS),
         "노을 진 거실, 낡은 탁자 위 사진 한 장.",
         "사진 속 사람들은 환하게 웃고 있습니다.",
         "하지만 지금은 서로 눈을 피합니다.",
         f"이야기의 주제는 {topic} 입니다."]
    for _ in range(80):
        r.append(random.choice([
            "“밥은 먹었니?”","“괜찮다면서 왜 그렇게 말했니.”","“엄마, 나도 이제 내 삶을 살아야 해.”",
            "“우리가 언제 이렇게 멀어진 거지.”","그날의 작은 오해가 점점 커졌습니다.",
            "한숨이 깊어질수록 말은 짧아졌습니다.","전화기는 묵묵히 불빛만 깜빡였습니다."
        ]))
    r += ["오래된 편지 한 통이 서랍 안에서 나왔습니다.",
          "거기엔 미처 전하지 못한 ‘미안해’가 적혀 있었습니다.",
          "그제야 우리는 뒤늦은 대화를 시작했습니다.",
          random.choice(MORALE)]
    return "\n".join(r)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", required=True)
    args = ap.parse_args()

    (ROOT/"work/input").mkdir(parents=True, exist_ok=True)
    txt = build(args.topic)
    (ROOT/"work/input/script.txt").write_text(txt, encoding="utf-8")
    print("[OK] work/input/script.txt 생성")
