#!/usr/bin/env python3
# 2026-12-20 꿀딜 허브 index.html 갱신 — QCY 멜로버즈 프로 플러스 이어폰 74%, 비비고 한우사골곰탕 68% 추가 (22 → 24건)
import io, re

P = "index.html"
s = io.open(P, encoding="utf-8").read()

def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        raise SystemExit("NOT FOUND: " + old[:80])
    s = s.replace(old, new, count)

# 1) title / meta
rep("<title>겨울 장보기 + 생필품 특가 22건 — 로켓배송 | 꿀딜 허브</title>",
    "<title>겨울 장보기 + 생필품 특가 24건 — 로켓배송 | 꿀딜 허브</title>")

rep('<meta name="description" content="2026-12-18 쿠팡 파트너스에서 가격을 직접 확인한 2080 오리지날 미세모 칫솔 65% 11,200원, 랩신 V3 손소독 티슈 69% 23,900원부터 HanilMedical 전기요·알뜨리 난방텐트, 순샘 주방세제·세타필 로션, 핫팩·물티슈, 겨울 이불·난방·보온템 대용량 생필품 22건.">',
    '<meta name="description" content="2026-12-20 쿠팡 파트너스에서 가격을 직접 확인한 QCY 멜로버즈 프로 플러스 이어폰 74% 37,130원, 비비고 한우사골곰탕 500g×20개 68% 22,100원부터 2080 칫솔·랩신 손소독 티슈, HanilMedical 전기요·알뜨리 난방텐트, 순샘 주방세제·세타필 로션, 핫팩·물티슈, 겨울 이불·난방·보온템 대용량 생필품 24건.">'.replace("알뜨리", "알뜨리"))

rep('<meta property="og:title" content="겨울 장보기 + 생필품 특가 22건 — 최대 73%">',
    '<meta property="og:title" content="겨울 장보기 + 생필품 특가 24건 — 최대 74%">')

rep('<meta property="og:description" content="2080 칫솔·랩신 손소독 티슈부터 겨울 전기요·난방텐트, 주방세제·바디로션, 핫팩·물티슈, 샴푸·세탁세제 대용량 생필품 22건. 12/18 가격과 로켓 배지를 직접 확인했습니다.">',
    '<meta property="og:description" content="QCY 이어폰·비비고 한우사골곰탕부터 2080 칫솔·랩신 손소독 티슈, 겨울 전기요·난방텐트, 주방세제·바디로션, 핫팩·물티슈 대용량 생필품 24건. 12/20 가격과 로켓 배지를 직접 확인했습니다.">')

rep('content="https://shinun0618-bit.github.io/fuzzy-fortnight/assets/og.png?v=20261218"', 'content="https://shinun0618-bit.github.io/fuzzy-fortnight/assets/og.png?v=20261220"', 2)

rep('<meta name="twitter:title" content="겨울 장보기 + 생필품 특가 22건 — 최대 73%">',
    '<meta name="twitter:title" content="겨울 장보기 + 생필품 특가 24건 — 최대 74%">')

rep('<meta name="twitter:description" content="칫솔·손소독 티슈 + 겨울 난방·생필품 22건, 12/18 가격·로켓 배지 확인.">',
    '<meta name="twitter:description" content="QCY 이어폰·비비고 곰탕 + 겨울 난방·생필품 24건, 12/20 가격·로켓 배지 확인.">')

# 2) JSON-LD — 이름 24건, 맨 앞에 2건 추가하고 position 재계산
rep('{"@context":"https://schema.org","@type":"ItemList","name":"겨울 장보기 + 생필품 특가 22건","itemListElement":[',
    '{"@context":"https://schema.org","@type":"ItemList","name":"겨울 장보기 + 생필품 특가 24건","itemListElement":[')

new_items = [
    "QCY 멜로버즈 프로 플러스 블루투스 이어폰 QCY HT08 (블랙) — 74% 37,130원",
    "비비고 한우사골곰탕 500g 20개 — 68% 22,100원",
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
rep('<a class="skip" href="#deals">특가 22건 바로 보기</a>', '<a class="skip" href="#deals">특가 24건 바로 보기</a>')
rep('<p class="hd__k">꿀딜 허브 · 2026-12-18 09:06 확인</p>', '<p class="hd__k">꿀딜 허브 · 2026-12-20 확인</p>')
rep('<h1>🔥 겨울 <em>장보기</em> — 꿀딜 22건</h1>', '<h1>🔥 겨울 <em>장보기</em> — 꿀딜 24건</h1>')
rep('쿠팡 파트너스에서 <b>가격을 직접 확인한 로켓배송 22건</b>입니다. 12/18에 새로 확인한 <b>2080 칫솔</b>·<b>랩신 손소독 티슈</b>를 맨 앞에 올리고, 겨울 난방·보온템과 이불·섬유유연제·대용량 생필품을 함께 모았습니다.',
    '쿠팡 파트너스에서 <b>가격을 직접 확인한 로켓배송 24건</b>입니다. 12/20에 새로 확인한 <b>QCY 이어폰</b>·<b>비비고 한우사골곰탕</b>을 맨 앞에 올리고, 겨울 난방·보온템과 이불·섬유유연제·대용량 생필품을 함께 모았습니다.')

# 4) tabs
rep('<button class="tab" type="button" data-cat="all" aria-pressed="true">전체<span>(22)</span></button>',
    '<button class="tab" type="button" data-cat="all" aria-pressed="true">전체<span>(24)</span></button>')
rep('<button class="tab" type="button" data-cat="living" aria-pressed="false">주방·생활<span>(12)</span></button>',
    '<button class="tab" type="button" data-cat="living" aria-pressed="false">주방·생활<span>(14)</span></button>')

# 5) list header
rep('<div class="blk__hd"><h2 id="deals-h">오늘 확인한 특가</h2><span>2026-12-18</span></div>',
    '<div class="blk__hd"><h2 id="deals-h">오늘 확인한 특가</h2><span>2026-12-20</span></div>')
rep('<p class="listbar"><span>앞의 2건은 12/18 확인 · 다음 2건 12/17 · 다음 2건 12/16 · 나머지 12/12~15 확인값 · 결제 화면 금액이 우선</span><span id="count" aria-live="polite">22건</span></p>',
    '<p class="listbar"><span>앞의 2건은 12/20 확인 · 다음 2건 12/18 · 다음 2건 12/17 · 나머지 12/12~16 확인값 · 결제 화면 금액이 우선</span><span id="count" aria-live="polite">24건</span></p>')

# 6) 새 카드 2건 (그리드 맨 앞)
cards = '''    <div class="grid" id="grid">
      <a class="card" data-cat="living" href="https://link.coupang.com/a/jDchWpkA2K" target="_blank" rel="noopener noreferrer sponsored">
        <span class="card__ph">
          <img src="assets/prod-31.jpg" width="320" height="320" alt="QCY 멜로버즈 프로 플러스 블루투스 이어폰 QCY HT08 제품 사진" decoding="async">
          <span class="pill">74%↓</span>
        </span>
        <span class="card__b">
          <span class="badge">로켓배송</span>
          <h3>QCY 멜로버즈 프로 플러스 이어폰 QCY HT08 (블랙)</h3>
          <span class="spec">Hi-Res · ANC · 8.5시간 · 12/20 확인</span>
          <span class="card__f">
            <span class="price">37,130원</span>
            <span class="go">쿠팡에서 보기 →</span>
          </span>
        </span>
      </a>

      <a class="card" data-cat="living" href="https://link.coupang.com/a/jDci9png5Y" target="_blank" rel="noopener noreferrer sponsored">
        <span class="card__ph">
          <img src="assets/prod-32.jpg" width="320" height="320" alt="비비고 한우사골곰탕 제품 사진" decoding="async">
          <span class="pill">68%↓</span>
        </span>
        <span class="card__b">
          <span class="badge">로켓배송</span>
          <h3>비비고 한우사골곰탕 500g 20개</h3>
          <span class="spec">500g × 20개 · 한 팩 1,105원꼴 · 12/20 확인</span>
          <span class="card__f">
            <span class="price">22,100원</span>
            <span class="go">쿠팡에서 보기 →</span>
          </span>
        </span>
      </a>

'''
rep('    <div class="grid" id="grid">\n', cards)

# 7) pnote / 출처 문단
rep('<p class="pnote">가격·로켓 배지 표시는 2026-12-18 09:05~09:07(칫솔·손소독 티슈 2건), 2026-12-17 09:08~09:12(전기요·난방텐트 2건), 2026-12-16 09:04~09:06(주방세제·바디로션 2건)',
    '<p class="pnote">가격·로켓 배지 표시는 2026-12-20(이어폰·곰탕 2건), 2026-12-18 09:05~09:07(칫솔·손소독 티슈 2건), 2026-12-17 09:08~09:12(전기요·난방텐트 2건), 2026-12-16 09:04~09:06(주방세제·바디로션 2건)')

rep('<p>가격과 로켓 배지 표시는 쿠팡 파트너스 상품 카드 화면에서 확인했습니다. 12/18에 새로 확인한 2건은 09:05~09:07,',
    '<p>가격과 로켓 배지 표시는 쿠팡 파트너스 상품 카드 화면에서 확인했습니다. 12/20에 새로 확인한 2건은 이어폰·곰탕, 12/18에 확인한 2건은 09:05~09:07,')

rep('12/13·12/17·12/18에 발급한 6건은 링크 생성 화면에 뜬 상품번호·정가·할인율이 카드 값과 같은 것까지 확인했습니다.',
    '12/13·12/17·12/18에 발급한 6건은 링크 생성 화면에 뜬 상품번호·정가·할인율이 카드 값과 같은 것까지 확인했고, 12/20에 발급한 2건은 302 리다이렉트 대상 상품번호(8670889752·8243987922)를 확인했습니다.')

# 8) 출처 목록 맨 앞 2건
rep('    <ul>\n      <li>2080 오리지날 미세모 칫솔',
    '''    <ul>
      <li>QCY 멜로버즈 프로 플러스 블루투스 이어폰 QCY HT08 (블랙) — 74% 37,130원(정가 143,780원) · 로켓 내일 배지 (상품번호 8670889752, 12/20)</li>
      <li>비비고 한우사골곰탕 500g×20개 — 68% 22,100원(정가 70,000원, 한 팩 1,105원꼴) · 로켓 내일 배지 (상품번호 8243987922, 12/20)</li>
      <li>2080 오리지날 미세모 칫솔''')

# 9) footer
rep('상품 정보와 가격은 2026-12-12~18에 확인한 값이며', '상품 정보와 가격은 2026-12-12~20에 확인한 값이며')
rep('<span class="ver">v4.6 · 2026-12-18</span>', '<span class="ver">v4.7 · 2026-12-20</span>')

io.open(P, "w", encoding="utf-8").write(s)
print("index.html updated")
print("cards:", s.count('class="card" data-cat='))
