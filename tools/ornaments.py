# Ornaments shared by all pages (hand-drawn SVG)
from urllib.parse import quote
# meander band "алхан хээ"
MEANDER = ("<svg xmlns='http://www.w3.org/2000/svg' width='32' height='24' viewBox='0 0 32 24'>"
           "<path d='M0 21H32M5 21V3H25V17H12V9H19V13' fill='none' stroke='COL' stroke-width='3' stroke-linecap='square'/></svg>")
def meander(col): return "url(\"data:image/svg+xml," + quote(MEANDER.replace("COL", col)) + "\")"
# small diamonds-and-dots band
DIAM = ("<svg xmlns='http://www.w3.org/2000/svg' width='28' height='14' viewBox='0 0 28 14'>"
        "<path d='M7 1L13 7L7 13L1 7Z' fill='C1'/><circle cx='21' cy='7' r='2.4' fill='C2'/></svg>")
def diam(c1, c2): return "url(\"data:image/svg+xml," + quote(DIAM.replace("C1", c1).replace("C2", c2)) + "\")"
# faint ölzii pattern for page background
OLZ_BG = ("<svg xmlns='http://www.w3.org/2000/svg' width='120' height='120' viewBox='0 0 100 100'>"
          "<g fill='none' stroke='%23e9dcc3' stroke-width='3' transform='rotate(45 50 50)'>"
          "<path d='M36 36H64V64H36ZM45.3 36V64M54.6 36V64M36 45.3H64M36 54.6H64'/>"
          "<path d='M36 45.3A6 6 0 1 1 45.3 36M54.6 36A6 6 0 1 1 64 45.3M64 54.6A6 6 0 1 1 54.6 64M45.3 64A6 6 0 1 1 36 54.6'/></g></svg>")
OLZ_BG_URL = "url(\"data:image/svg+xml," + OLZ_BG.replace("#", "%23").replace("<", "%3C").replace(">", "%3E").replace("\"", "'") + "\")"

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="olzy" viewBox="0 0 100 100"><g fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round" transform="rotate(45 50 50)">
<path d="M32 32H68V68H32ZM44 32V68M56 32V68M32 44H68M32 56H68"/>
<path d="M32 44A8 8 0 1 1 44 32M56 32A8 8 0 1 1 68 44M68 56A8 8 0 1 1 56 68M44 68A8 8 0 1 1 32 56"/></g></symbol>
<symbol id="horns" viewBox="0 0 120 60"><g fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round">
<path d="M60 56C60 34 46 18 30 20C16 22 14 40 26 42C34 43 36 33 30 31"/>
<path d="M60 56C60 34 74 18 90 20C104 22 106 40 94 42C86 43 84 33 90 31"/>
<path d="M60 56V8"/><circle cx="60" cy="8" r="4" fill="currentColor"/></g></symbol>
<symbol id="ger" viewBox="0 0 200 120"><path d="M100 10C70 12 30 34 18 52H182C170 34 130 12 100 10Z" fill="#f7efe0"/>
<path d="M18 52H182V108H18Z" fill="#fbf6ec"/><path d="M18 52H182V64H18Z" fill="#c8252c"/>
<path d="M18 64H182" stroke="#f2b632" stroke-width="3"/><path d="M84 72H116V108H84Z" fill="#c8252c"/>
<path d="M84 72H116V108H84Z" fill="none" stroke="#f2b632" stroke-width="3"/><path d="M100 72V108" stroke="#f2b632" stroke-width="2"/>
<path d="M90 8H110L106 2H94Z" fill="#c8252c"/><path d="M30 44L100 16L170 44" fill="none" stroke="#c8a76a" stroke-width="2"/></symbol>
<symbol id="sun" viewBox="0 0 100 100"><g fill="#f2b632"><circle cx="50" cy="50" r="20"/>
<g stroke="#f2b632" stroke-width="6" stroke-linecap="round"><path d="M50 8V20M50 80V92M8 50H20M80 50H92M20 20L28 28M72 72L80 80M80 20L72 28M28 72L20 80"/></g></g></symbol>
<symbol id="play" viewBox="0 0 24 24"><path d="M8 5V19L19 12Z" fill="currentColor"/></symbol>
</svg>"""
