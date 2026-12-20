#!/usr/bin/env python3
# 2026-12-20 꿀딜 허브 OG 카드(1200x630) 생성 — 실제 카드 값(QCY 이어폰 74%, 비비고 곰탕 68%, 전기요 73%, 칫솔 65%) 기준
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
PAPER = (247, 246, 242)
INK = (17, 17, 16)
INK2 = (53, 51, 46)
MUTED = (109, 106, 97)
HAIR = (226, 224, 216)
ACCENT = (217, 78, 40)
CARD = (255, 255, 255)

PRE_B = "/workspace/fonts/Pretendard-ExtraBold.otf"
PRE_SB = "/workspace/fonts/Pretendard-SemiBold.otf"
PRE_BLD = "/workspace/fonts/Pretendard-Bold.otf"
NOTO_R = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# 상단 공시 바
d.rectangle([0, 0, W, 40], fill=(20, 20, 19))
d.text((28, 11), "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.",
       font=f(NOTO_R, 15), fill=(255, 255, 255))

# 상단 우측 사각 패턴
d.rectangle([1064, 56, 1148, 140], fill=(20, 20, 19))
d.rectangle([1156, 56, 1180, 80], fill=ACCENT)

# 키커
d.rectangle([40, 82, 52, 94], fill=ACCENT)
d.text((62, 76), "꿀딜 허브 · 오늘 확인한 가격만", font=f(PRE_SB, 19), fill=MUTED)
kicker_r = "로켓특가 24건 · 12/20 확인"
kw = d.textlength(kicker_r, font=f(PRE_SB, 19))
d.text((1036 - kw, 76), kicker_r, font=f(PRE_SB, 19), fill=ACCENT)

# 헤드라인
d.text((38, 128), "겨울 장보기 + 생필품 특가", font=f(PRE_B, 82), fill=INK)
d.text((38, 224), "24건.", font=f(PRE_B, 82), fill=ACCENT)
nw = d.textlength("24건.", font=f(PRE_B, 82))
d.text((38 + nw + 22, 250), "새로 담은 74% · 37,130원", font=f(PRE_SB, 30), fill=INK2)

# 서브라인
d.text((38, 340), "24건 모두 쿠팡 파트너스 상품 카드에서 가격을 확인했고, 할인율이 찍힌 상품만 할인율을 적었습니다.",
       font=f(NOTO_R, 20), fill=MUTED)

# 상품 4칸
items = [
    ("QCY 멜로버즈 프로", "37,130원", "74%", "Hi-Res · ANC"),
    ("비비고 한우사골곰탕", "22,100원", "68%", "500g × 20개"),
    ("HanilMedical 전기요", "21,900원", "73%", "135×180cm"),
    ("2080 미세모 칫솔", "11,200원", "65%", "10개입 × 3개"),
]
x0, y0, gap = 38, 392, 16
cw = (W - 76 - gap * 3) // 4
for i, (name, price, off, spec) in enumerate(items):
    x = x0 + i * (cw + gap)
    d.rectangle([x, y0, x + cw, y0 + 124], fill=CARD, outline=HAIR)
    d.text((x + 14, y0 + 14), name, font=f(PRE_SB, 18), fill=INK2)
    d.text((x + 14, y0 + 48), price, font=f(PRE_B, 26), fill=ACCENT)
    d.text((x + 14, y0 + 86), f"{off} · {spec}", font=f(NOTO_R, 16), fill=MUTED)

# 하단 CTA
d.line([38, 552, 1162, 552], fill=HAIR)
d.text((38, 574), "무료 오픈채팅 · 가입 없이 입장 · 언제든 나가기", font=f(PRE_SB, 20), fill=INK2)
btn = "카톡 꿀딜방 무료입장 →"
bw = d.textlength(btn, font=f(PRE_BLD, 22))
d.rectangle([1162 - (bw + 48), 562, 1162, 612], fill=ACCENT)
d.text((1162 - (bw + 24), 574), btn, font=f(PRE_BLD, 22), fill=(255, 255, 255))

img.save("assets/og.png", "PNG")
print("saved assets/og.png", img.size)
