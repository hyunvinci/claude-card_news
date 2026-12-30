"""카드별 HTML 생성기.

원본 문구: 01_CARDNEWS_TEXT/why_claudecode_cards_hook_to_action.txt
줄바꿈은 1080px 기준으로 직접 지정 (<br>). 문구 수정 후 `python3 build.py` → `node render.js`.
"""
from pathlib import Path

HERE = Path(__file__).parent
TOTAL = 7
SERIES = "업무부터 시작하는 클로드코드"

CARDS = [
    {
        "kind": "cover",
        "eyebrow": "클로드코드 입문자에게",
        "headline": "바이브코딩,<br>생각보다<br><em>잘 안 되죠?</em>",
        "body": "까만 터미널, 낯선 IT 용어.<br>시작부터 막혔다면 순서를 바꿔 볼 때입니다.",
    },
    {
        "eyebrow": "막히는 이유",
        "headline": "처음부터 <em>코딩</em>을<br>하려 해서입니다",
        "body": "터미널도 낯선데 개발 지식까지 필요하니<br>금방 지치는 게 당연합니다.",
        "visual": '<div class="chips">'
                  '<span class="chip strike">까만 터미널</span>'
                  '<span class="chip strike">낯선 IT 용어</span>'
                  '<span class="chip strike">개발 지식</span></div>',
    },
    {
        "eyebrow": "관점 전환",
        "headline": "코딩 말고,<br><em>업무</em>에 먼저 써 보세요",
        "body": "클로드코드는 개발 도구이기 전에<br>일을 대신 만들어 주는 도구입니다.",
        "visual": '<div class="compare">'
                  '<div class="box no"><span class="mark">✕</span>코딩부터</div>'
                  '<div class="box yes"><span class="mark">✓</span>업무부터</div></div>',
    },
    {
        "eyebrow": "이런 것까지",
        "headline": "엑셀부터 영상까지<br><em>만들 수 있습니다</em>",
        "body": "매일 하던 일을 말로 시켜 보세요.",
        "visual": '<div class="chips">'
                  '<span class="chip fill">엑셀</span><span class="chip fill">문서</span>'
                  '<span class="chip fill">슬라이드</span><span class="chip fill">카드뉴스</span>'
                  '<span class="chip fill">영상</span></div>',
    },
    {
        "eyebrow": "자연스러운 다음 단계",
        "headline": "익숙해지면<br>그때 <em>바이브코딩</em>으로",
        "body": "업무로 손에 익힌 감각이<br>코딩으로 넘어가는 다리가 됩니다.",
        "visual": '<div class="flow">'
                  '<div class="step"><small>STEP 1</small><b>업무에 써 보기</b></div>'
                  '<span class="arrow">→</span>'
                  '<div class="step on"><small>STEP 2</small><b>바이브코딩</b></div></div>',
    },
    {
        "eyebrow": "쌓이는 변화",
        "headline": "업무에도, 부업에도,<br><em>사업에도</em>",
        "body": "작게 써 본 경험이<br>조금씩 실질적인 도움으로 돌아옵니다.",
        "visual": '<div class="chips">'
                  '<span class="chip">업무</span><span class="chip">부업</span>'
                  '<span class="chip fill">사업</span></div>',
    },
    {
        "kind": "cta",
        "eyebrow": "오늘 할 일",
        "headline": "내일 할 업무 하나,<br><em>클로드코드</em>에<br>맡겨 보세요",
        "body": "업무 자동화에서 바이브코딩까지의 흐름이 궁금하다면<br>여기에 들러 보세요.",
        "visual": '<div class="url"><span>→</span>fun-coding.org</div>',
    },
]

TERMINAL = """<div class="terminal"><div class="bar"><i></i><i></i><i></i></div>
<pre><span class="p">$</span> claude
? 무엇을 만들까요
<span class="p">&gt;</span> <span class="cursor"></span></pre></div>"""


def page(i, c):
    n = f"{i:02d}"
    kind = c.get("kind", "")
    cls = {"cover": "dark", "cta": "cta"}.get(kind, "")
    progress = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, TOTAL + 1))
    right = '<span class="swipe">넘겨 보기 →</span>' if kind == "cover" else f"<span>{n} / {TOTAL:02d}</span>"
    extra = TERMINAL if kind == "cover" else ""
    visual = c.get("visual", "")
    if visual and kind != "cta":
        visual = f'<div class="visual">{visual}</div>'
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1080">
<title>{n} · {c['eyebrow']}</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="card {cls}">
  {extra}
  <div class="top"><span class="eyebrow">{c['eyebrow']}</span><span class="num">{n}</span></div>
  <div class="main">
    <h1 class="headline">{c['headline']}</h1>
    <p class="body">{c['body']}</p>
    {visual}
  </div>
  <div class="foot"><span>{SERIES}</span><div class="progress">{progress}</div>{right}</div>
</div>
</body>
</html>
"""


for i, c in enumerate(CARDS, 1):
    (HERE / f"{i:02d}.html").write_text(page(i, c), encoding="utf-8")
print(f"built {len(CARDS)} cards")
