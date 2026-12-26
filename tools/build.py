"""Builds the whole site from data/catalog.json and data/history.json.

Run from anywhere:  python3 tools/build.py
Old QR codes point to /NN/ (01..30): those paths must stay as they are.
"""
import os, json, html, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from ornaments import SPRITE as SPRITE0, OLZ_BG_URL, meander, diam
from hero_art import GER, SUN, EMBLEM

BASE = "https://alamzh1.github.io/buryat-multiki/"
SITE = "Бурятские мультики"
TODAY = os.environ.get("BUILD_DATE") or datetime.date.today().isoformat()
CAT = json.load(open(f"{ROOT}/data/catalog.json"))
HIST = [h for h in json.load(open(f"{ROOT}/data/history.json"))["items"] if h["date"] <= TODAY]
GROUPS = CAT["groups"]
ALL = [dict(it, g=g["id"], gname=g["name"]) for g in GROUPS for it in g["items"]]
BYN = {v["n"]: v for v in ALL}
COLORS = {"g1": "#c8252c", "g2": "#2f6fc4", "g3": "#2f8f5b", "g4": "#7b4bc9", "hist": "#b8741a"}
e = html.escape
CSSV = "7"

EXTRA = """
<symbol id="search" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></g></symbol>
<symbol id="dl" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3V15M7 10L12 15L17 10M4 20H20"/></g></symbol>
<symbol id="qr" viewBox="0 0 24 24"><g fill="currentColor"><path d="M3 3h7v7H3zM5 5v3h3V5zM14 3h7v7h-7zM16 5v3h3V5zM3 14h7v7H3zM5 16v3h3v-3zM14 14h3v3h-3zM18 14h3v3h-3zM14 18h3v3h-3zM18 18h3v3h-3z"/></g></symbol>
<symbol id="book" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M3 5c3-1.5 6-1.5 9 0v14c-3-1.5-6-1.5-9 0zM21 5c-3-1.5-6-1.5-9 0v14c3-1.5 6-1.5 9 0z"/></g></symbol>
"""
SPRITE = SPRITE0.replace("</svg>", EXTRA + "</svg>", 1) if SPRITE0.rstrip().endswith("</svg>") else SPRITE0
EMBLEM_SM = EMBLEM.replace('class="emblem"', 'class="logo-em"')

CSS = r"""
@font-face{font-family:Nunito;font-weight:800;font-display:swap;src:url(fonts/nunito-cyrillic-800-normal.woff2) format('woff2');unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:Nunito;font-weight:800;font-display:swap;src:url(fonts/nunito-cyrillic-ext-800-normal.woff2) format('woff2');unicode-range:U+0460-052F,U+1C80-1C88,U+20B4,U+2DE0-2DFF,U+A640-A69F,U+FE2E-FE2F}
@font-face{font-family:Nunito;font-weight:800;font-display:swap;src:url(fonts/nunito-latin-800-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:Nunito;font-weight:900;font-display:swap;src:url(fonts/nunito-cyrillic-900-normal.woff2) format('woff2');unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:Nunito;font-weight:900;font-display:swap;src:url(fonts/nunito-cyrillic-ext-900-normal.woff2) format('woff2');unicode-range:U+0460-052F,U+1C80-1C88,U+20B4,U+2DE0-2DFF,U+A640-A69F,U+FE2E-FE2F}
@font-face{font-family:Nunito;font-weight:900;font-display:swap;src:url(fonts/nunito-latin-900-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F}
:root{--blue:#1d4e9e;--blue2:#2f6fc4;--deep:#143a78;--red:#c8252c;--gold:#f2b632;--cream:#fbf6ec;--paper:#fffdf8;--ink:#2e241e;--soft:#76665a;--line:#eadcc4;--green:#2f8f5b;--c:#1d4e9e}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;color:var(--ink);font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--cream) OLZBG;background-size:120px;display:flex;flex-direction:column;min-height:100vh;min-height:100dvh}
main{flex:1 0 auto;width:100%}
a{color:inherit;-webkit-tap-highlight-color:transparent}
img{max-width:100%}
.wrap{max-width:1180px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left));padding-right:max(16px,env(safe-area-inset-right))}
.f{font-family:Nunito,system-ui,sans-serif}
.band{height:22px;background:var(--blue) MEANDER_GOLD repeat-x center/30px 22px}
.band.red{background-color:var(--red)}
.g1{--c:#c8252c}.g2{--c:#2f6fc4}.g3{--c:#2f8f5b}.g4{--c:#7b4bc9}.hist{--c:#b8741a}
/* top bar */
.bar{position:sticky;top:0;z-index:20;background:var(--blue);color:#fff;box-shadow:0 2px 0 rgba(0,0,0,.08)}
.bar .wrap{display:flex;align-items:center;gap:14px;min-height:58px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font:900 19px/1 Nunito,system-ui,sans-serif;white-space:nowrap}
.logo-em{height:34px;width:auto}
.menu{display:flex;gap:4px;margin-left:auto;overflow-x:auto;scrollbar-width:none}
.menu::-webkit-scrollbar{display:none}
.menu a{flex:none;text-decoration:none;font:800 15px Nunito,system-ui,sans-serif;padding:9px 14px;border-radius:999px;color:#dbe7fb}
.menu a:hover{background:rgba(255,255,255,.12);color:#fff}
.menu a.on{background:var(--gold);color:var(--deep)}
/* hero */
.hero{position:relative;overflow:hidden;color:#fff;text-align:center;padding:34px 0 0;background:linear-gradient(180deg,#2c6fc7 0%,#3f8ee0 55%,#7cc0f0 100%)}
.hero .sun{position:absolute;width:140px;height:140px;right:6%;top:18px}
.hero .olz{position:absolute;width:150px;height:150px;color:rgba(255,255,255,.08);left:-30px;top:30px}
.hero .emblem{display:block;width:auto;height:112px;margin:0 auto 10px;filter:drop-shadow(0 2px 6px rgba(0,0,0,.25))}
.hero h1{font:900 clamp(34px,7.6vw,62px)/1.04 Nunito,system-ui,sans-serif;margin:0;text-shadow:0 3px 0 rgba(0,0,0,.16)}
.hero .bur{font:800 clamp(17px,3.6vw,22px) Nunito,system-ui,sans-serif;color:var(--gold);margin-top:6px;text-shadow:0 1px 0 rgba(0,0,0,.2)}
.hero p{margin:12px auto 0;max-width:620px;font-size:clamp(15px,3.7vw,18px);padding:0 8px;text-shadow:0 1px 2px rgba(0,0,0,.15)}
.cta{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:20px 0 4px}
.cta a{display:inline-flex;align-items:center;gap:8px;min-height:50px;padding:10px 22px;border-radius:999px;text-decoration:none;font:900 17px Nunito,system-ui,sans-serif;box-shadow:0 4px 0 rgba(0,0,0,.18)}
.cta .a1{background:var(--gold);color:var(--deep)}
.cta .a2{background:#fff;color:var(--blue)}
.scene{position:relative;margin-top:6px;height:clamp(190px,36vw,300px)}
.scene .mnt{position:absolute;left:0;right:0;bottom:0;width:100%;height:100%}
.scene .ger{position:absolute;left:50%;bottom:0;transform:translateX(-50%);width:min(500px,92vw);height:auto}
/* search + chips */
.tools{position:sticky;top:58px;z-index:10;background:rgba(251,246,236,.95);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:2px solid var(--line)}
.tools .wrap{display:flex;gap:10px;align-items:center;padding-top:10px;padding-bottom:10px}
.search{flex:1 1 260px;display:flex;align-items:center;gap:8px;background:#fff;border:2px solid var(--line);border-radius:999px;padding:0 14px;min-height:46px;max-width:420px}
.search svg{width:20px;height:20px;color:var(--soft);flex:none}
.search input{border:0;outline:0;font:700 16px system-ui,sans-serif;width:100%;background:transparent;color:var(--ink)}
.chips{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none}
.chips::-webkit-scrollbar{display:none}
.chip{flex:none;display:inline-flex;align-items:center;gap:6px;min-height:42px;padding:6px 14px;border-radius:999px;background:#fff;border:2px solid var(--line);text-decoration:none;font:800 15px Nunito,system-ui,sans-serif;white-space:nowrap}
.chip i{width:10px;height:10px;border-radius:50%;background:var(--c)}
/* sections */
section.cat{scroll-margin-top:130px;margin-top:38px}
.sh{display:flex;align-items:flex-end;gap:14px;margin:0 0 16px;flex-wrap:wrap}
.sh .ic{width:46px;height:46px;border-radius:14px;background:var(--c);color:#fff;display:grid;place-items:center;flex:none;box-shadow:0 3px 0 rgba(0,0,0,.15)}
.sh .ic svg{width:28px;height:28px}
.sh h2{font:900 clamp(24px,5vw,32px)/1.1 Nunito,system-ui,sans-serif;margin:0}
.sh .sb{color:var(--soft);font:800 15px Nunito,system-ui,sans-serif}
.sh .sb b{color:var(--c)}
.sh .more{margin-left:auto;font:800 15px Nunito,system-ui,sans-serif;color:var(--c);text-decoration:none}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:20px}
.card{position:relative;display:flex;flex-direction:column;background:var(--paper);border-radius:22px;overflow:hidden;text-decoration:none;box-shadow:0 1px 0 var(--line),0 8px 20px rgba(80,50,20,.09);border-bottom:5px solid var(--c);transition:transform .15s,box-shadow .15s}
.card:hover{transform:translateY(-4px);box-shadow:0 1px 0 var(--line),0 14px 26px rgba(80,50,20,.14)}
.card:active{transform:scale(.98)}
.thumb{position:relative;background:#e8dcc8}
.thumb img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.num{position:absolute;top:10px;left:10px;min-width:36px;height:36px;padding:0 8px;border-radius:12px;background:var(--c);color:#fff;display:grid;place-items:center;font:900 16px Nunito,system-ui,sans-serif;box-shadow:0 2px 6px rgba(0,0,0,.25)}
.dur{position:absolute;right:10px;bottom:10px;background:rgba(0,0,0,.62);color:#fff;font:800 13px Nunito,system-ui,sans-serif;padding:2px 8px;border-radius:8px}
.pl{position:absolute;left:50%;top:50%;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;background:rgba(255,255,255,.92);color:var(--c);display:grid;place-items:center;opacity:0;transition:opacity .15s;box-shadow:0 4px 14px rgba(0,0,0,.25)}
.pl svg{width:28px;height:28px;margin-left:3px}
.card:hover .pl{opacity:1}
.meta{padding:12px 14px 14px}
.meta .bur{font:900 20px/1.15 Nunito,system-ui,sans-serif;color:var(--blue)}
.meta .ru{font-size:15px;color:var(--soft);margin-top:3px;line-height:1.3}
.new{background:var(--gold);color:var(--deep);font:900 11px Nunito,system-ui,sans-serif;padding:2px 8px;border-radius:999px;letter-spacing:.03em}
.mi{display:flex;align-items:center;gap:8px;margin-top:8px;font:800 13px Nunito,system-ui,sans-serif;color:var(--soft)}
.mi .no{color:#fff;background:var(--c);padding:1px 8px;border-radius:8px}
.row{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(230px,260px);gap:16px;overflow-x:auto;padding:4px 2px 14px;scroll-snap-type:x mandatory;scrollbar-width:thin}
.row>*{scroll-snap-align:start}
.empty{display:none;text-align:center;color:var(--soft);font:800 18px Nunito,system-ui,sans-serif;padding:40px 0}
/* history */
.hband{margin-top:46px;background:linear-gradient(180deg,#183f80,#102c5c);color:#fff;position:relative;overflow:hidden}
.hband:before{content:"";position:absolute;inset:0;background:OLZBG;background-size:120px;opacity:.06}
.hband .wrap{position:relative;padding-top:34px;padding-bottom:40px}
.hband .sh h2{color:#fff}.hband .sh .sb{color:#c9d7f0}.hband .sh .sb b{color:var(--gold)}.hband .sh .more{color:var(--gold)}
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,240px));gap:18px}
.vcard{position:relative;display:block;border-radius:20px;overflow:hidden;text-decoration:none;background:#102c5c;box-shadow:0 10px 24px rgba(0,0,0,.3);border:3px solid var(--gold);transition:transform .15s}
.vcard:hover{transform:translateY(-4px)}
.vcard img{display:block;width:100%;height:auto;aspect-ratio:9/16;object-fit:cover}
.vcard .cap{padding:10px 12px 12px;background:#102c5c;color:#fff}
.vcard .cap b{display:block;font:900 17px/1.15 Nunito,system-ui,sans-serif}
.vcard .cap span{font:800 12px Nunito,system-ui,sans-serif;color:var(--gold)}
.lightbg .vcard{border-color:var(--gold)}
/* info blocks */
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.tile{background:var(--paper);border-radius:22px;padding:22px;box-shadow:0 1px 0 var(--line),0 8px 20px rgba(80,50,20,.08);border-top:5px solid var(--c)}
.tile h3{font:900 21px/1.2 Nunito,system-ui,sans-serif;margin:0 0 6px}
.tile p{margin:0 0 12px;color:var(--soft)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:10px 18px;border-radius:14px;text-decoration:none;font:900 16px/1.15 Nunito,system-ui,sans-serif;background:var(--c);color:#fff;box-shadow:0 3px 0 rgba(0,0,0,.18)}
.btn svg{width:20px;height:20px}
.btn.ghost{background:#fff;color:var(--ink);border:2px solid var(--line);box-shadow:0 2px 0 var(--line)}
.btns{display:flex;flex-wrap:wrap;gap:10px}
/* player pages */
.crumbs{margin:18px 0 0;font:800 14px Nunito,system-ui,sans-serif;color:var(--soft)}
.crumbs a{color:var(--c);text-decoration:none}
.stage{max-width:1000px;margin:12px auto 0;padding:8px;border-radius:26px;background:#fff;box-shadow:0 1px 0 var(--line),0 14px 30px rgba(80,50,20,.14);border-bottom:6px solid var(--c)}
video{display:block;width:100%;aspect-ratio:16/9;border-radius:20px;background:#000}
.stage.tall{max-width:440px}
.stage.tall video{aspect-ratio:9/16;max-height:78vh;object-fit:contain}
.title{text-align:center;margin:20px auto 4px;max-width:760px}
.tag{display:inline-block;color:#fff;background:var(--c);font:800 13px Nunito,system-ui,sans-serif;padding:4px 12px;border-radius:999px}
.title .bur{font:900 clamp(30px,7vw,46px)/1.1 Nunito,system-ui,sans-serif;color:var(--blue);margin-top:10px}
.title .ru{font-size:clamp(17px,4.2vw,21px);color:var(--soft)}
.orn{display:flex;align-items:center;justify-content:center;gap:10px;margin:12px 0}
.orn:before,.orn:after{content:"";height:3px;width:min(120px,22vw);background:linear-gradient(90deg,transparent,var(--gold))}
.orn:after{transform:scaleX(-1)}
.orn svg{width:46px;height:23px;color:var(--red)}
.nav{display:grid;grid-template-columns:1fr auto 1fr;gap:10px;max-width:1000px;margin:14px auto 0}
.nav .b{display:flex;align-items:center;justify-content:center;gap:8px;min-height:56px;background:#fff;border-radius:16px;padding:8px 14px;text-decoration:none;font:800 16px/1.15 Nunito,system-ui,sans-serif;border:2px solid var(--line);box-shadow:0 2px 0 var(--line);text-align:center}
.nav .b small{display:block;color:var(--soft);font-size:12px}
.nav .all{background:var(--c);color:#fff;border-color:var(--c);box-shadow:0 3px 0 rgba(0,0,0,.2)}
.nav .hl{border-color:var(--gold);animation:pulse 1.2s ease-in-out infinite}
@keyframes pulse{50%{transform:scale(1.04)}}
.story{max-width:720px;margin:6px auto 0;font-size:18px}
.story .lead{font:900 22px/1.3 Nunito,system-ui,sans-serif;color:var(--ink);margin:0 0 8px}
.story details{background:#fff;border-radius:16px;border:2px solid var(--line);padding:4px 16px;margin-top:14px}
.story summary{cursor:pointer;font:900 17px Nunito,system-ui,sans-serif;padding:10px 0;color:var(--c)}
.story ul{margin:0 0 12px;padding-left:20px}.story li{margin:4px 0;font-size:16px}
.note{font-size:15px;color:var(--soft)}
.page h1{font:900 clamp(30px,6vw,44px)/1.1 Nunito,system-ui,sans-serif;margin:26px 0 6px}
.page .intro{font-size:18px;color:var(--soft);max-width:760px;margin:0 0 22px}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin:0;padding:0;list-style:none}
.steps li{counter-increment:s;background:var(--paper);border-radius:20px;padding:18px 18px 18px 66px;position:relative;box-shadow:0 1px 0 var(--line),0 6px 16px rgba(80,50,20,.07)}
.steps li:before{content:counter(s);position:absolute;left:16px;top:16px;width:36px;height:36px;border-radius:12px;background:var(--gold);color:var(--deep);display:grid;place-items:center;font:900 18px Nunito,system-ui,sans-serif}
.steps b{display:block;font:900 17px Nunito,system-ui,sans-serif;margin-bottom:2px}
table.list{width:100%;border-collapse:collapse;background:var(--paper);border-radius:18px;overflow:hidden;box-shadow:0 1px 0 var(--line)}
table.list td,table.list th{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;font-size:15px}
table.list th{background:#f3e9d6;font:900 14px Nunito,system-ui,sans-serif}
table.list td.n{font:900 15px Nunito,system-ui,sans-serif;color:var(--c);width:48px}
table.list a{color:var(--blue);font-weight:700}
h2.h{font:900 clamp(22px,4.6vw,28px)/1.15 Nunito,system-ui,sans-serif;margin:34px 0 14px}
footer{margin-top:50px;color:#fff;background:var(--blue)}
footer .in{display:flex;flex-wrap:wrap;gap:18px 30px;align-items:center;justify-content:space-between;padding-top:24px;padding-bottom:calc(26px + env(safe-area-inset-bottom));font-size:15px}
footer .fl{display:flex;gap:16px;flex-wrap:wrap}
footer .fl a{color:#dbe7fb;text-decoration:none;font-weight:700}
footer .slogan{display:flex;align-items:center;gap:10px;font:800 16px Nunito,system-ui,sans-serif}
footer .slogan svg{width:32px;height:32px;color:var(--gold);flex:none}
/* phones */
@media (max-width:700px){
 body{font-size:16px}
 .bar .wrap{flex-wrap:wrap;gap:0 10px;min-height:0;padding-top:8px}
 .brand{font-size:17px;min-height:40px}.logo-em{height:28px}
 .menu{margin:0 -16px;padding:2px 12px 8px;width:calc(100% + 32px)}
 .menu a{padding:7px 12px;font-size:14px}
 .tools{position:static}
 .tools .wrap{flex-direction:column;align-items:stretch}
 .search{max-width:none;flex:none}
 section.cat{scroll-margin-top:110px;margin-top:30px}
 .hero{padding-top:22px}.hero .sun{width:84px;height:84px;right:6px;top:6px}.hero .emblem{height:84px}
 .cta a{min-height:46px;padding:8px 18px;font-size:16px}
 .grid{grid-template-columns:repeat(2,1fr);gap:12px}
 .card{border-radius:16px;border-bottom-width:4px}
 .num{top:6px;left:6px;min-width:28px;height:28px;font-size:13px;border-radius:9px}
 .dur{font-size:11px;right:6px;bottom:6px;padding:1px 6px}
 .mi{gap:6px;font-size:12px;margin-top:6px}.new{font-size:10px;padding:1px 6px}
 .meta{padding:8px 10px 10px}.meta .bur{font-size:16px}.meta .ru{font-size:13px}
 .row{grid-auto-columns:46%}
 .vgrid{grid-template-columns:repeat(2,1fr);gap:12px}
 .vcard{border-radius:16px;border-width:2px}.vcard .cap b{font-size:14px}
 .sh .ic{width:40px;height:40px;border-radius:12px}.sh .ic svg{width:24px;height:24px}
 .sh .more{margin-left:0}
 .stage{margin:10px -16px 0;border-radius:0;padding:0;border-bottom-width:5px;box-shadow:none}
 video{border-radius:0}
 .stage.tall{margin:10px auto 0;border-radius:20px;padding:6px;max-width:330px}
 .stage.tall video{border-radius:16px}
 .nav{grid-template-columns:1fr 1fr;gap:8px}
 .nav .all{grid-column:1/-1;order:3}
 .story{font-size:16px}.story .lead{font-size:19px}
 table.list td,table.list th{padding:8px;font-size:14px}
 table.list .sec{display:none}
}
@media (max-width:360px){.meta .bur{font-size:15px}.grid{gap:9px}}
@media print{.bar,.tools,footer,.hero,.band,.cta{display:none!important}body{background:#fff}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""
CSS = CSS.replace("OLZBG", OLZ_BG_URL).replace("MEANDER_GOLD", meander("#f2b632"))
open(f"{ROOT}/style.css", "w").write(CSS)

MOUNTAINS = """<svg class="mnt" viewBox="0 0 1200 300" preserveAspectRatio="none" aria-hidden="true">
<path d="M0 190L90 120L170 170L260 80L350 160L430 110L520 170L600 90L690 150L780 70L880 160L960 110L1050 170L1130 100L1200 150V300H0Z" fill="#9fc7ec" opacity=".7"/>
<path d="M260 80L292 108L276 106L262 120L248 104L236 104ZM780 70L815 100L798 98L782 112L768 96L752 98Z" fill="#fff" opacity=".85"/>
<path d="M0 230L120 180L230 215L340 170L460 220L560 190L680 225L800 180L920 220L1040 185L1200 215V300H0Z" fill="#6fb0e0" opacity=".8"/>
<path d="M0 262C200 238 380 244 600 254C820 244 1000 236 1200 258V300H0Z" fill="#3fa36b"/>
<path d="M0 282C220 268 420 272 600 278C800 270 1000 268 1200 280V300H0Z" fill="#2f8f5b"/>
<g fill="#fff" opacity=".9"><ellipse cx="150" cy="60" rx="46" ry="14"/><ellipse cx="185" cy="52" rx="30" ry="14"/><ellipse cx="980" cy="44" rx="40" ry="12"/><ellipse cx="1010" cy="38" rx="26" ry="12"/></g>
</svg>"""

def fmt(sec):
    s = int(round(sec)); return f"{s // 60}:{s % 60:02d}"

def head(title, r, desc, img, extra=""):
    return f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#1d4e9e">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{img}">
<link rel="icon" href="{r}icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}style.css?v={CSSV}">{extra}</head><body>{SPRITE}"""

def bar(r, on):
    items = [("", "Мультики", "m"), ("istoriya/", "История бурят", "h"), ("pedagogam/", "Педагогам", "p")]
    links = "".join(f'<a href="{r}{u}"{" class=\"on\"" if k == on else ""}>{t}</a>' for u, t, k in items)
    return (f'<header class="bar"><div class="wrap"><a class="brand" href="{r}">{EMBLEM_SM}{SITE}</a>'
            f'<nav class="menu">{links}</nav></div></header>')

def foot(r):
    return (f'<footer><div class="band red"></div><div class="wrap in"><div class="slogan"><svg><use href="#olzy"/></svg>'
            f'Буряад хэлэеэ үзэе! Учим бурятский язык вместе.</div><div class="fl"><a href="{r}">Мультики</a>'
            f'<a href="{r}istoriya/">История бурят</a><a href="{r}pedagogam/">Педагогам и родителям</a></div></div></footer>')

NEW = set(CAT.get("new", []))
def card(v, r, new_badge=True):
    n = v["n"]
    q = e(f'{v["bur"]} {v["ru"]} {int(n)}'.lower())
    badge = '<span class="new">НОВОЕ</span>' if new_badge and n in NEW else ""
    return (f'<a class="card {v["g"]}" href="{r}{n}/" data-q="{q}"><div class="thumb">'
            f'<img src="{r}p/{n}.jpg?v=2" alt="" loading="lazy" width="640" height="360">'
            f'<span class="pl"><svg><use href="#play"/></svg></span></div>'
            f'<div class="meta"><div class="bur">{e(v["bur"])}</div><div class="ru">{e(v["ru"])}</div>'
            f'<div class="mi"><span class="no">№ {int(n)}</span><span>{fmt(v["dur"])}</span>{badge}</div></div></a>')

def vcard(h, r):
    return (f'<a class="vcard" href="{r}istoriya/{h["n"]}/"><img src="{r}istoriya/p/{h["n"]}.jpg" alt="" loading="lazy" width="540" height="960">'
            f'<div class="cap"><span>Выпуск {h["n"]}</span><b>{e(h["title"])}</b></div></a>')

def sh(icon, title, sub, gid, more=None):
    m = f'<a class="more" href="{more[0]}">{more[1]} →</a>' if more else ""
    return f'<div class="sh {gid}"><span class="ic"><svg><use href="#{icon}"/></svg></span><div><h2>{title}</h2><div class="sb">{sub}</div></div>{m}</div>'

def plural(n, a, b, c):
    n10, n100 = n % 10, n % 100
    return a if n10 == 1 and n100 != 11 else b if 2 <= n10 <= 4 and not 12 <= n100 <= 14 else c

# ---------------- index ----------------
p = head(SITE, "", "Мультики для детей на бурятском и русском языках: слова, стихи, сказки, знакомство с культурой и история бурят.", BASE + "p/01.jpg?v=2")
p += bar("", "m")
p += ('<section class="hero"><svg class="olz"><use href="#olzy"/></svg>' + SUN + '<div class="wrap">' + EMBLEM +
      '<h1>Бурятские мультики</h1><div class="bur">Буряад хэлэн дээрэ мультфильмнууд</div>'
      f'<p>{len(ALL)} коротких 3D-мультиков для детей: учим бурятские слова, читаем стихи, слушаем сказки и знакомимся с культурой.</p>'
      '<div class="cta"><a class="a1" href="#all"><svg width="20" height="20"><use href="#play"/></svg>Смотреть мультики</a>'
      '<a class="a2" href="istoriya/">История бурят</a></div></div>'
      '<div class="scene">' + MOUNTAINS + GER + '</div></section><div class="band"></div>')
p += ('<div class="tools"><div class="wrap"><label class="search"><svg><use href="#search"/></svg>'
      '<input id="q" type="search" placeholder="Найти мультик: «морин», «кошка»…" autocomplete="off" aria-label="Поиск по мультикам"></label>'
      '<nav class="chips">' + "".join(f'<a class="chip {g["id"]}" href="#{g["id"]}"><i></i>{e(g["name"])}</a>' for g in GROUPS) +
      (f'<a class="chip hist" href="#hist"><i></i>История бурят</a>' if HIST else "") + '</nav></div></div>')
p += '<main id="all">'
newv = [BYN[n] for n in CAT.get("new", []) if n in BYN]
if newv:
    p += ('<div class="wrap"><section class="cat" id="new">' + sh("sun", "Новые мультики", "Шэнэ мультфильмнууд", "g4") +
          '<div class="row">' + "".join(card(v, "", False) for v in newv) + '</div></section></div>')
p = p.replace('<use href="#sun"/>', '<use href="#olzy"/>')
for g in GROUPS:
    c = len(g["items"])
    p += (f'<div class="wrap"><section class="cat {g["id"]}" id="{g["id"]}">' +
          sh("olzy", e(g["name"]), f'<b>{e(g["bur"])}</b> · {c} {plural(c, "мультик", "мультика", "мультиков")}', g["id"]) +
          '<div class="grid">' + "".join(card(BYN[v["n"]], "") for v in g["items"]) + '</div></section></div>')
p += '<div class="wrap"><div class="empty" id="empty">Ничего не нашлось. Попробуйте другое слово.</div></div>'
if HIST:
    c = len(HIST)
    p += ('<section class="hband cat hist" id="hist"><div class="wrap">' +
          sh("book", "История бурят", f'<b>Буряад түүхэ</b> · 3D-рассказы для взрослых и школьников · {c} {plural(c, "выпуск", "выпуска", "выпусков")}', "hist", ("istoriya/", "Все выпуски")) +
          '<div class="vgrid">' + "".join(vcard(h, "") for h in reversed(HIST)) + '</div></div></section>')
p += ('<div class="wrap"><section class="cat" id="ped"><h2 class="h">Педагогам и родителям</h2><div class="tiles">'
      '<div class="tile g1"><h3>QR-карточки для садика</h3><p>Яркие карточки с QR-кодом на каждый мультик. Распечатайте, повесьте в группе, и дети откроют мультик телефоном.</p>'
      '<div class="btns"><a class="btn" href="pedagogam/#cards"><svg><use href="#qr"/></svg>Скачать карточки</a></div></div>'
      '<div class="tile g2"><h3>Как заниматься</h3><p>Короткие ролики по 20–90 секунд: посмотрите вместе, повторите слова вслух, вернитесь к любимому мультику завтра.</p>'
      '<div class="btns"><a class="btn" href="pedagogam/">Советы и список мультиков</a></div></div></div></section></div>')
p += '</main>' + foot("")
p += """<script>(function(){var q=document.getElementById('q');if(!q)return;var cards=[].slice.call(document.querySelectorAll('.cat .grid .card'));
var secs=[].slice.call(document.querySelectorAll('section.cat'));var empty=document.getElementById('empty');
q.addEventListener('input',function(){var t=q.value.trim().toLowerCase().replace(/ё/g,'е');var any=false;
cards.forEach(function(c){var ok=!t||c.getAttribute('data-q').replace(/ё/g,'е').indexOf(t)>-1;c.style.display=ok?'':'none';if(ok)any=true});
secs.forEach(function(s){if(s.id==='ped')return;if(s.id==='new'||s.id==='hist'){s.style.display=t?'none':'';return}
var vis=[].some.call(s.querySelectorAll('.card'),function(c){return c.style.display!=='none'});s.style.display=vis?'':'none'});
empty.style.display=any?'none':'block';});})();</script></body></html>"""
open(f"{ROOT}/index.html", "w").write(p)

# ---------------- video pages /NN/ (old QR codes point here) ----------------
for i, v in enumerate(ALL):
    n, g = v["n"], v["g"]
    prev = ALL[i - 1] if i > 0 else None
    nxt = ALL[i + 1] if i + 1 < len(ALL) else ALL[0]
    t = f'{v["bur"]} — {v["ru"]}' if v["bur"] != v["ru"] else v["bur"]
    os.makedirs(f"{ROOT}/{n}", exist_ok=True)
    p = head(f"{t} · {SITE}", "../", f"{SITE}: {t}", f"{BASE}p/{n}.jpg?v=2") + bar("../", "m")
    p += f'<main class="wrap {g}"><div class="crumbs"><a href="../">Мультики</a> › <a href="../#{g}">{e(v["gname"])}</a></div>'
    p += (f'<div class="stage"><video id="v" controls playsinline preload="metadata" poster="../p/{n}.jpg?v=2">'
          f'<source src="../v/{n}.mp4" type="video/mp4"></video></div>')
    p += (f'<div class="title"><span class="tag">№ {int(n)} · {e(v["gname"])}</span><div class="bur">{e(v["bur"])}</div>'
          f'<div class="ru">{e(v["ru"])}</div></div><div class="orn"><svg><use href="#horns"/></svg></div><div class="nav">')
    p += (f'<a class="b" href="../{prev["n"]}/">←<span>{e(prev["bur"])}<small>назад</small></span></a>' if prev else '<span></span>')
    p += '<a class="b all" href="../">Все мультики</a>'
    p += f'<a class="b" id="nx" href="../{nxt["n"]}/"><span>{e(nxt["bur"])}<small>дальше</small></span>→</a></div>'
    same = [x for x in ALL if x["g"] == g and x["n"] != n]
    k = next((j for j, x in enumerate(same) if x["n"] > n), 0)
    same = (same[k:] + same[:k])[:4]
    if same:
        p += ('<section class="cat">' + sh("olzy", "Ещё мультики", f'<b>{e(v["gname"])}</b>', g) +
              '<div class="grid">' + "".join(card(x, "../") for x in same) + '</div></section>')
    p += '</main>' + foot("../")
    p += '<script>document.getElementById("v").addEventListener("ended",function(){document.getElementById("nx").classList.add("hl")})</script></body></html>'
    open(f"{ROOT}/{n}/index.html", "w").write(p)

# ---------------- history ----------------
os.makedirs(f"{ROOT}/istoriya", exist_ok=True)
p = head(f"История бурят · {SITE}", "../", "Короткие 3D-рассказы об истории бурят: Цыбиков, Итигэлов, атлас тибетской медицины, Бадмаев.", f"{BASE}istoriya/p/1.jpg")
p += bar("../", "h") + '<div class="band"></div><main class="wrap page hist">'
p += ('<h1>История бурят</h1><p class="intro">Короткие 3D-рассказы о бурятах, которые сделали удивительные вещи. '
      'Для взрослых и школьников. У каждого выпуска есть источники и пометки, что нарисовано условно.</p>')
p += '<div class="vgrid">' + "".join(vcard(h, "../") for h in HIST) + '</div>'
p += '<p class="note" style="margin-top:22px">Новые выпуски появляются здесь после выхода в Instagram.</p></main>' + foot("../") + '</body></html>'
open(f"{ROOT}/istoriya/index.html", "w").write(p)
for i, h in enumerate(HIST):
    d = f'{ROOT}/istoriya/{h["n"]}'; os.makedirs(d, exist_ok=True)
    prev = HIST[i - 1] if i > 0 else None
    nxt = HIST[i + 1] if i + 1 < len(HIST) else None
    p = head(f'{h["title"]} · История бурят', "../../", h["lead"], f'{BASE}istoriya/p/{h["n"]}.jpg') + bar("../../", "h")
    p += f'<main class="wrap hist"><div class="crumbs"><a href="../">История бурят</a> › Выпуск {h["n"]}</div>'
    p += (f'<div class="stage tall"><video id="v" controls playsinline preload="metadata" poster="../p/{h["n"]}.jpg">'
          f'<source src="../v/{h["n"]}.mp4" type="video/mp4"></video></div>')
    p += f'<div class="title"><span class="tag">Выпуск {h["n"]}</span><div class="bur">{e(h["title"])}</div></div><div class="orn"><svg><use href="#horns"/></svg></div>'
    p += f'<div class="story"><p class="lead">{e(h["lead"])}</p><p>{e(h["text"])}</p>'
    if h.get("notes"):
        p += '<details open><summary>Что важно знать</summary><ul>' + "".join(f"<li>{e(x)}</li>" for x in h["notes"]) + '</ul></details>'
    p += '<details><summary>Источники</summary><ul>' + "".join(f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in h["sources"]) + '</ul></details></div>'
    p += '<div class="nav">'
    p += (f'<a class="b" href="../{prev["n"]}/">←<span>{e(prev["title"])}<small>назад</small></span></a>' if prev else '<span></span>')
    p += '<a class="b all" href="../">Все выпуски</a>'
    p += (f'<a class="b" id="nx" href="../{nxt["n"]}/"><span>{e(nxt["title"])}<small>дальше</small></span>→</a>' if nxt else '<span></span>')
    p += '</div></main>' + foot("../../")
    p += '<script>var n=document.getElementById("nx");if(n)document.getElementById("v").addEventListener("ended",function(){n.classList.add("hl")})</script></body></html>'
    open(f"{d}/index.html", "w").write(p)

# ---------------- teachers & parents ----------------
os.makedirs(f"{ROOT}/pedagogam", exist_ok=True)
FILES = [("QR_карточки_A4_по_4.pdf", "Цветные QR-карточки", "PDF для печати: 4 карточки на листе A4, все мультики"),
         ("QR_коды_для_печати_A4.pdf", "Простые QR-коды", "PDF: 9 кодов на листе A4, экономно для ч/б принтера")]
dl = ""
for f, t, d in FILES:
    if os.path.exists(f"{ROOT}/files/{f}"):
        mb = os.path.getsize(f"{ROOT}/files/{f}") / 1e6
        dl += (f'<div class="tile g1"><h3>{t}</h3><p>{d}. {mb:.1f} МБ.</p><div class="btns">'
               f'<a class="btn" href="../files/{f}" download><svg><use href="#dl"/></svg>Скачать</a></div></div>')
p = head(f"Педагогам и родителям · {SITE}", "../", "Как заниматься по бурятским мультикам, QR-карточки для печати и список всех мультиков.", f"{BASE}p/01.jpg?v=2")
p += bar("../", "p") + '<div class="band"></div><main class="wrap page">'
p += ('<h1>Педагогам и родителям</h1><p class="intro">Мультики помогают детям услышать бурятскую речь, запомнить первые слова и выучить короткие стихи. '
      'Здесь собраны советы, QR-карточки для печати и список всех мультиков.</p>')
p += ('<h2 class="h">Как заниматься</h2><ol class="steps">'
      '<li><b>Смотрите вместе</b>Ролики короткие, от 20 секунд до полутора минут. Один-два за раз, не больше.</li>'
      '<li><b>Повторяйте вслух</b>Остановите видео после слова и попросите ребёнка повторить. Хвалите за каждую попытку.</li>'
      '<li><b>Возвращайтесь</b>Дети любят пересматривать. Через день-два включите тот же мультик и спросите, что запомнили.</li>'
      '<li><b>Играйте</b>Покажите игрушку или картинку и спросите бурятское слово: «Энэ юун бэ?» (Что это?).</li></ol>')
p += '<h2 class="h" id="cards">QR-карточки для печати</h2><p class="intro">Наведите камеру телефона на карточку, и мультик откроется сразу. Старые карточки тоже работают.</p>'
p += '<div class="tiles">' + dl + '</div>'
p += '<h2 class="h">Все мультики</h2><table class="list"><tr><th>№</th><th>По-бурятски</th><th>По-русски</th><th class="sec">Раздел</th><th>Длина</th></tr>'
for v in sorted(ALL, key=lambda x: x["n"]):
    p += (f'<tr class="{v["g"]}"><td class="n">{int(v["n"])}</td><td><a href="../{v["n"]}/">{e(v["bur"])}</a></td>'
          f'<td>{e(v["ru"])}</td><td class="sec">{e(v["gname"])}</td><td>{fmt(v["dur"])}</td></tr>')
p += '</table></main>' + foot("../") + '</body></html>'
open(f"{ROOT}/pedagogam/index.html", "w").write(p)
print("built:", len(ALL), "videos,", len(HIST), "history episodes, date", TODAY)
