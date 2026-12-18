#!/usr/bin/env python3
# 2026-12-18 꿀딜 허브 index.html 갱신 — 2080 칫솔 65%, 랩신 V3 손소독 티슈 69% 추가 (20 → 22건)
import io, re, sys

P = "index.html"
s = io.open(P, encoding="utf-8").read()

def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        raise SystemExit("NOT FOUND: " + old[:80])
    s = s.replace(old, new, count)

# 1) title / meta
rep("<title>겨울 장보기 + 생필품 특가 20건 — 로켓배송 | 꿀딜 허브</title>",
    "<title>겨울 장보기 + 생필품 특가 22건 — 로켓배송 | 꿀딜 허브</title>")

rep('<meta name="description" content="2026-12-17 쿠팡 파트너스에서 가격을 직접 확인한 HanilMedical 전기요·알뜨리 난방텐트부터 순샘 주방세제·세타필 로션, 핫팩·물티슈, 샴푸·세탁세제, 겨울 이불·난방·가습·보온템 대용량 생필품 20건. HanilMedical 탄소열선 고급 전기요 HL-D205(25) 73% 21,900원, 알뜨리 트리플 원터치 난방텐트 46% 22,110원.">',
    '<meta name="description" content="2026-12-18 쿠팡 파트너스에서 가격을 직접 확인한 2080 오리지날 미세모 칫솔 65% 11,200원, 랩신 V3 손소독 티슈 69% 23,900원부터 HanilMedical 전기요·알뜰리 난방텐트, 순샘 주방세제·세타필 로션, 핫팩·물티슈, 겨울 이불·난방·보온템 대용량 생필품 22건.">'.replace("알뜰리", "알뜨리"))

rep('<meta property="og:title" content="겨울 장보기 + 생필품 특가 20건 — 최대 73%">',
    '<meta property="og:title" content="겨울 장보기 + 생필품 특가 22건 — 최대 73%">')

rep('<meta property="og:description" content="겨울 전기요·난방텐트부터 주방세제·바디로션, 핫팩·물티슈, 샴푸·세탁세제, 겨울 난방·가습·보온템 대용량 생필품 20건. 12/17 가격과 로켓 배지를 직접 확인했습니다.">',
    '<meta property="og:description" content="2080 칫솔·랩신 손소독 티슈부터 겨울 전기요·난방텐트, 주방세제·바디로션, 핫팩·물티슈, 샴푸·세탁세제 대용량 생필품 22건. 12/18 가격과 로켓 배지를 직접 확인했습니다.">')

rep('content="https://shinun0618-bit.github.io/fuzzy-fortnight/assets/og.png?v=20261217"', 'content="https://shinun0618-bit.github.io/fuzzy-fortnight/assets/og.png?v=20261218"', 2)

rep('<meta name="twitter:title" content="겨울 장보기 + 생필품 특가 20건 — 최대 73%">',
    '<meta name="twitter:title" content="겨울 장보기 + 생필품 특가 22건 — 최대 73%">')

rep('<meta name="twitter:description" content="전기요·난방텐트 + 겨울 난방·가습·생필품 20건, 12/17 가격·로켓 배지 확인.">',
    '<meta name="twitter:description" content="칫솔·손소독 티슈 + 겨울 난방·생필품 22건, 12/18 가격·로켓 배지 확인.">')

# 2) JSON-LD — 이름 22건, 맨 앞에 2건 추가하고 position 재계산
rep('{"@context":"https://schema.org","@type":"ItemList","name":"겨울 장보기 + 생필품 특가 20건","itemListElement":[',
    '{"@context":"https://schema.org","@type":"ItemList","name":"겨울 장보기 + 생필품 특가 22건","itemListElement":[')

new_items = [
    "2080 오리지날 미세모 칫솔 10개입 3개 — 65% 11,200원",
    "랩신 V3 손소독 티슈 캡형 60개입 6개 — 69% 23,900원",
]
def bump(m):
    return '{"@type":"ListItem","position":%d,' % (int(m.group(1)) + 2)
start = s.index('"itemListElement":[')
end = s.index(']}', start)
block = s[start:end]
block = re.sub(r'\{"@type":"ListItem","position":(\d+),', bump, block)
head = '"itemListElement":[\n'
extra = "".join('  {"@type":"ListItem","position":%d,"name":"%s"},\n' % (i + 1, n) for i, n in enumerate(new_items))
s = s[:start] + head + extra + block[len(head):] + s[end:]

# 3) skip link / header
rep('<a class="skip" href="#deals">특가 20건 바로 보기</a>', '<a class="skip" href="#deals">특가 22건 바로 보기</a>')
rep('<p class="hd__k">꿀딜 허브 · 2026-12-17 09:12 확인</p>', '<p class="hd__k">꿀딜 허브 · 2026-12-18 09:06 확인</p>')
rep('<h1>🔥 겨울 <em>장보기</em> — 꿀딜 20건</h1>', '<h1>🔥 겨울 <em>장보기</em> — 꿀딜 22건</h1>')
rep('쿠팡 파트너스에서 <b>가격을 직접 확인한 로켓배송 20건</b>입니다. 12/17에 새로 확인한 <b>HanilMedical 전기요</b>·<b>알뜨리 난방텐트</b>를 맨 앞에 올리고, 겨울 이불·섬유유연제·난방·가습·보온템과 대용량 생필품을 함께 모았습니다.',
    '쿠팡 파트너스에서 <b>가격을 직접 확인한 로켓배송 22건</b>입니다. 12/18에 새로 확인한 <b>2080 칫솔</b>·<b>랩신 손소독 티슈</b>를 맨 앞에 올리고, 겨울 난방·보온템과 이불·섬유유연제·대용량 생필품을 함께 모았습니다.')

# 4) tabs
rep('<button class="tab" type="button" data-cat="all" aria-pressed="true">전체<span>(20)</span></button>',
    '<button class="tab" type="button" data-cat="all" aria-pressed="true">전체<span>(22)</span></button>')
rep('<button class="tab" type="button" data-cat="living" aria-pressed="false">주방·생활<span>(10)</span></button>',
    '<button class="tab" type="button" data-cat="living" aria-pressed="false">주방·생활<span>(12)</span></button>')

# 5) list header
rep('<div class="blk__hd"><h2 id="deals-h">오늘 확인한 특가</h2><span>2026-12-17</span></div>',
    '<div class="blk__hd"><h2 id="deals-h">오늘 확인한 특가</h2><span>2026-12-18</span></div>')
rep('<p class="listbar"><span>앞의 2건은 12/17 확인 · 다음 2건 12/16 · 다음 2건 12/15 · 나머지 12/12~14 확인값 · 결제 화면 금액이 우선</span><span id="count" aria-live="polite">20건</span></p>',
    '<p class="listbar"><span>앞의 2건은 12/18 확인 · 다음 2건 12/17 · 다음 2건 12/16 · 나머지 12/12~15 확인값 · 결제 화면 금액이 우선</span><span id="count" aria-live="polite">22건</span></p>')

# 6) 새 카드 2건 (그리드 맨 앞)
cards = '''    <div class="grid" id="grid">
      <a class="card" data-cat="living" href="https://link.coupang.com/a/jzmnWMLOKW" target="_blank" rel="noopener noreferrer sponsored">
        <span class="card__ph">
          <img src="assets/prod-29.jpg" width="320" height="320" alt="2080 오리지날 미세모 칫솔 제품 사진" decoding="async">
          <span class="pill">65%↓</span>
        </span>
        <span class="card__b">
          <span class="badge">로켓배송</span>
          <h3>2080 오리지날 미세모 칫솔 10개입 3개</h3>
          <span class="spec">10개입 × 3개 · 30자루 · 12/18 확인</span>
          <span class="card__f">
            <span class="price">11,200원</span>
            <span class="go">쿠팡에서 보기 →</span>
          </span>
        </span>
      </a>

      <a class="card" data-cat="living" href="https://link.coupang.com/a/jzmpoELlaC" target="_blank" rel="noopener noreferrer sponsored">
        <span class="card__ph">
          <img src="assets/prod-30.jpg" width="320" height="320" alt="랩신 V3 손소독 티슈 캡형 제품 사진" decoding="async">
          <span class="pill">69%↓</span>
        </span>
        <span class="card__b">
          <span class="badge">로켓배송</span>
          <h3>랩신 V3 손소독 티슈 캡형 60개입 6개</h3>
          <span class="spec">60개입 × 6개 · 캡형 · 12/18 확인</span>
          <span class="card__f">
            <span class="price">23,900원</span>
            <span class="go">쿠팡에서 보기 →</span>
          </span>
        </span>
      </a>

'''
rep('    <div class="grid" id="grid">\n', cards)

# 7) pnote / 출처 문단
rep('<p class="pnote">가격·로켓 배지 표시는 2026-12-17 09:08~09:12(앞의 전기요·난방텐트 2건), 2026-12-16 09:04~09:06',
    '<p class="pnote">가격·로켓 배지 표시는 2026-12-18 09:05~09:07(칫솔·손소독 티슈 2건), 2026-12-17 09:08~09:12(전기요·난방텐트 2건), 2026-12-16 09:04~09:06')

rep('<p>가격과 로켓 배지 표시는 쿠팡 파트너스 상품 카드 화면에서 확인했습니다. 12/17에 새로 확인한 2건은 09:08~09:12,',
    '<p>가격과 로켓 배지 표시는 쿠팡 파트너스 상품 카드 화면에서 확인했습니다. 12/18에 새로 확인한 2건은 09:05~09:07, 12/17에 확인한 2건은 09:08~09:12,')

rep('12/12에 발급한 링크는 302 리다이렉트를 따라가 상품번호가 일치하는 것까지 확인했고, 12/13과 12/17에 발급한 4건은 링크 생성 화면에 뜬 상품번호·정가·할인율이 카드 값과 같은 것까지 확인했습니다.',
    '12/12에 발급한 링크는 302 리다이렉트를 따라가 상품번호가 일치하는 것까지 확인했고, 12/13·12/17·12/18에 발급한 6건은 링크 생성 화면에 뜬 상품번호·정가·할인율이 카드 값과 같은 것까지 확인했습니다.')

# 8) 출처 목록 맨 앞 2건
rep('    <ul>\n      <li>HanilMedical 탄소열선 고급 전기요',
    '''    <ul>
      <li>2080 오리지날 미세모 칫솔 10개입×3개 — 65% 11,200원(정가 32,700원) · 로켓 내일 배지 (상품번호 330099014, 12/18 09:05)</li>
      <li>랩신 V3 손소독 티슈 캡형 60개입×6개 — 69% 23,900원(정가 77,400원) · 로켓 내일 배지 (상품번호 5796202259, 12/18 09:06)</li>
      <li>HanilMedical 탄소열선 고급 전기요''')

# 9) footer
rep('상품 정보와 가격은 2026-12-12~17에 확인한 값이며', '상품 정보와 가격은 2026-12-12~18에 확인한 값이며')
rep('<span class="ver">v4.5 · 2026-12-17</span>', '<span class="ver">v4.6 · 2026-12-18</span>')

io.open(P, "w", encoding="utf-8").write(s)
print("index.html updated")
print("cards:", s.count('class="card" data-cat='))
