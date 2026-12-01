"""별의 색 수업 발표 조립. 저장소 맨 위에서: python tools/lesson-deck/star-color/build.py

라스 수업 lessons/star-color의 페이지 세 개를 복사해 '발표 그림 페이지'로 만든다.
주소 끝에 ?fig=이름 을 붙이면 그 그림 하나만 화면 가득 보이고, 발표 틀(index.html)이
window.DECKFIG.set(상태)로 장마다 그림 상태를 바꾼다. 그림 그리는 코드는 라스 수업 그대로다.
그림 페이지는 <base>로 lessons/star-color/를 가리켜 별 자료를 그대로 쓴다.
  fig-reading.html  ?fig=hero(오리온자리) · sco(전갈자리 안타레스와 드슈바) · heat(열선 세 장면) · two(두 별과 막대) · band(색 띠)
  fig-temp.html     ?fig=temp(전기난로 열선 / 별의 표면 온도, 색깔별 빛의 양 막대)
  fig-sky.html      ?fig=sky(색으로 보는 하늘 지도)
deck.tpl.html은 그대로 index.html로 복사한다(장 내용·넘기기·영상)."""
import os
SP = os.path.dirname(os.path.abspath(__file__))
SRC = 'lessons/star-color/'
OUT = 'presentations/star-color/'
os.makedirs(OUT, exist_ok=True)


def rep(a, b, s, n=1):
    assert s.count(a) == n, (a[:60], s.count(a))
    return s.replace(a, b)


def read(p):
    return open(p, encoding='utf-8').read()


def write(p, s):
    open(OUT + p, 'w', encoding='utf-8', newline='\n').write(s)
    print(p, len(s))


# 모든 그림 페이지에 공통으로 넣는 것: ?fig가 있으면 다른 것은 숨기고 그림 칸(dfStage)만 보여 줌
CORE = """
<style>
  html.deckfig,html.deckfig body{height:100%;min-height:0!important;overflow:hidden!important;margin:0;padding:0}
  html.deckfig body>*:not(#dfStage){display:none!important}
  #dfStage{display:none}
  html.deckfig #dfStage{display:block;position:fixed;inset:0;overflow:hidden}
  #dfStage>canvas{display:block;width:100%!important;height:100%!important;aspect-ratio:auto!important;border-radius:0!important}
  #dfStage>.gl-host{position:absolute!important;inset:0;width:auto!important;height:auto!important;min-height:0!important;border-radius:0}
  #dfStage .vt,#dfStage .fail3d:not(.show),#dfStage .loading[hidden]{display:none!important}
  /* 색깔별 빛의 양 막대: 큰 화면에서 읽히게 키움 */
  #dfStage .bars{transform:scale(1.55);transform-origin:right bottom;right:22px!important;bottom:22px!important}
  /* 색 띠 */
  #dfStage[data-fig="band"]{background:#fff;display:flex!important;align-items:center;padding:0 3vw}
  #dfStage #cband{width:100%;margin:0;gap:1.6vw}
  #dfStage #cband::before{top:calc(14vh - 6px);height:12px}
  #dfStage .cb{min-height:0;gap:2.4vh;cursor:default;padding:1.6vh 0}
  #dfStage .cb .ball{width:28vh;max-width:100%}
  #dfStage .cb b{font-size:6.6vh;color:#14263b}
  #dfStage .cb span{font-size:4.6vh;line-height:1.35;color:#34495e}
  #dfStage .cb[aria-pressed="true"]{background:#eef4fb}
</style>
<script>
/* 발표용 그림 칸: 발표 틀(presentations/star-color/index.html)이 DECKFIG.set(상태)를 불러요 */
window.DECKFIG = window.DECKFIG || {};
(function () {
  'use strict';
  try {
    var f = new URLSearchParams(location.search).get('fig');
    if (!f) return;
    document.documentElement.classList.add('deckfig');
    var st = document.createElement('div'); st.id = 'dfStage'; st.dataset.fig = f; document.body.appendChild(st);
    var $ = function (s) { return document.querySelector(s); }, $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
    function move(sel, bg) { var n = $(sel); st.appendChild(n); n.removeAttribute('style'); st.style.background = bg; return n; }
    var FIGS = {};
    /*@@FIGS@@*/
    var D = FIGS[f];
    if (!D) throw new Error('없는 그림 이름: ' + f);
    D.init(st, $, $$);
    window.DECKFIG.f = f;
    window.DECKFIG.set = function (s) { try { D.set(s || {}, $, $$); } catch (e) { (window.SM_err || window.RD_err || console.error)('발표 그림 바꾸기', e); } };
    var tries = 0;
    (function wait() {
      if (D.ready && !D.ready() && tries++ < 600) { setTimeout(wait, 50); return; }
      window.DECKFIG.ok = true;
      try { parent.postMessage({ type: 'deckfig-ready', fig: f }, '*'); } catch (e) {}
    })();
  } catch (err) { (window.SM_err || window.RD_err || console.error)('발표 그림 칸', err); }
})();
</script>
"""

SHIM = """<head>
<base href="../../lessons/star-color/">
<script>/* 화면 검사용: 주소 끝에 raf=timer가 있으면 창이 가려져 있어도 그림이 움직여요 */
if (/[?&]raf=timer/.test(location.search)) window.requestAnimationFrame = function (cb) { return setTimeout(function () { cb(performance.now()); }, 16); };</script>"""


def inject(src, figs):
    src = rep('<head>', SHIM, src)
    return rep('</body>', CORE.replace('/*@@FIGS@@*/', figs) + '</body>', src)


# ---------- 읽기 페이지의 그림 다섯 ----------
FIG_READING = r"""
    FIGS.hero = { init: function () { move('#heroCv', '#050a17'); }, set: function () {} };
    FIGS.sco = { init: function () { move('#scoCv', '#050a17'); }, set: function () {} };
    FIGS.heat = { init: function () { move('#heatCv', '#0b0d13'); }, set: function () {} };
    FIGS.two = { init: function () { move('#twoCv', '#050a17'); }, set: function () {} };
    // 색 띠: cl = 강조할 색(0 청색 ~ 6 적색), 없으면 강조 없음
    FIGS.band = {
      init: function () { move('#cband', '#fff'); },
      set: function (s, $, $$) { $$('#cband .cb').forEach(function (b) { b.setAttribute('aria-pressed', String(s.cl != null && +b.dataset.cl === s.cl)); }); }
    };
"""
src = read(SRC + 'reading.html')
# 두 별 그림: 위칸이 낮은 발표 화면에서 두 줄 이름표가 겹치지 않게 줄 간격을 글씨 크기에 맞춤
src = rep("cx, cy + r * 1.6 + 38);", "cx, cy + r * 1.6 + 16 + Math.max(13, w / 50) * 1.3);", src)
write('fig-reading.html', inject(src, FIG_READING))

# ---------- 온도와 빛의 색 (전기난로 · 별) ----------
FIG_TEMP = r"""
    // mode 'A' 전기난로: heat 0~1, pow 전원을 켜서 천천히 데우기
    // mode 'B' 별: star 별 이름(sun, spica, antares …), cool 태양의 온도 내려 보기
    var powNow = false, coolNow = false, starNow = null;
    FIGS.temp = {
      init: function () { move('#host', '#0b0d13'); },
      ready: function () { return !!window.SM.ok3d && !!window.SM.paintB; },
      set: function (s, $) {
        var S = window.SM, C = window.SC, m = s.mode || 'A';
        if (S.mode !== m) $(m === 'A' ? '#mA' : '#mB').click();
        if (m === 'A') {
          if (s.pow) { if (!powNow) { S.heat = s.heat || 0; S.heatGoal = 1; powNow = true; } }
          else { powNow = false; S.heatGoal = null; S.heat = s.heat || 0; }
          S.paintA();
          coolNow = false; starNow = null;
        } else {
          powNow = false;
          if (s.cool) { if (!coolNow) { S.pick = null; S.tC = 6000; S.tGoal = 3000; coolNow = true; } }
          else {
            coolNow = false;
            var id = s.star || 'sun';
            if (id !== starNow || S.pick !== id) { S.pick = id; S.tGoal = C.byId[id].t; if (starNow === null) { S.tC = S.tGoal; S.tGoal = null; } }
            starNow = id;
          }
          S.paintB();
        }
      }
    };
"""
src = read(SRC + 'sim1-temp-color.html')
# 큰 화면에서 읽히도록 그림 속 글씨를 키움
for a, b in [("'800 14px Pretendard, sans-serif'; c.fillStyle = 'rgba(205,215,238,.85)'", "'800 22px Pretendard, sans-serif'; c.fillStyle = 'rgba(205,215,238,.85)'"),  # 전기난로
             ("'800 16px Pretendard, sans-serif'", "'800 26px Pretendard, sans-serif'"),     # 별 이름
             ("'700 13.5px Pretendard, sans-serif'", "'700 21px Pretendard, sans-serif'"),   # 별 온도·색
             ("'800 12.5px Pretendard, sans-serif'", "'800 19px Pretendard, sans-serif'"),   # 색 띠 이름
             ("'700 12px Pretendard, sans-serif'", "'700 17px Pretendard, sans-serif'")]:    # 교과서 색 띠
    src = rep(a, b, src)
# 별 이름 두 줄 간격을 넓힘
src = rep("cx, cy + r * 1.35 + 34);", "cx, cy + r * 1.35 + 46);", src)
write('fig-temp.html', inject(src, FIG_TEMP))

# ---------- 색으로 보는 하늘 지도 ----------
FIG_SKY = r"""
    // go 'sco'|'ori'|'sum'|'spr'|'win'|'pol'|'pup' 하늘의 한 곳, star 고른 별(그 별로 가서 동그라미)
    var keyNow = '';
    FIGS.sky = {
      init: function () { move('#host', '#060c1c'); },
      ready: function () { return !!window.SM.ok3d; },
      set: function (s, $) {
        var S = window.SM, key = (s.go || '') + '|' + (s.star || '');
        // 발표에서는 하늘을 미끄러지듯 돌리지 않고 바로 옮겨요(빠르게 넘기면 앞의 움직임이 뒤늦게 끼어들어서).
        // 지도를 다시 만들 때마다 Celestial.rotate가 새로 생기므로 바꿀 때마다 덮어써요
        Celestial.rotate = function (cfg) { Celestial.mapProjection.rotate([-cfg.center[0], -cfg.center[1], 0]); Celestial.redraw(); };
        if (key !== keyNow) {
          keyNow = key;
          if (s.star) S.goStar(s.star);
          else { S.pick = null; var b = $('#goTo [data-go="' + (s.go || 'sco') + '"]'); if (b) b.click(); }
        }
        setTimeout(S.skyRedraw, 60);
      }
    };
"""
src = read(SRC + 'sim2-color-sky.html')
for a, b in [("font: ['700 15px Pretendard, sans-serif', '700 13px Pretendard, sans-serif', '600 12px Pretendard, sans-serif']",
              "font: ['700 21px Pretendard, sans-serif', '700 18px Pretendard, sans-serif', '600 16px Pretendard, sans-serif']"),
             ("c.font = '800 14px Pretendard, sans-serif'", "c.font = '800 22px Pretendard, sans-serif'")]:   # 별 이름
    src = rep(a, b, src)
write('fig-sky.html', inject(src, FIG_SKY))

# ---------- 발표 틀 ----------
tpl = read(SP + '/deck.tpl.html')
assert '@@' not in tpl
write('index.html', tpl)
