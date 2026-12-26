# Hand-drawn SVG art for the site header
def horns_row(x0, x1, y, n, col):
    out = []
    for i in range(n):
        cx = x0 + (x1 - x0) * (i + .5) / n
        out.append(f'<g transform="translate({cx:.1f} {y}) scale(.16)"><use href="#horns" color="{col}" width="120" height="60" x="-60" y="-30"/></g>')
    return "".join(out)

GER = f"""<svg class="ger" viewBox="0 0 360 210" role="img" aria-label="Юрта">
<defs>
 <linearGradient id="roofG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#efe2c8"/></linearGradient>
 <linearGradient id="wallG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9dcc2"/><stop offset=".45" stop-color="#fffaf0"/><stop offset="1" stop-color="#e2d3b6"/></linearGradient>
 <linearGradient id="doorG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2473a"/><stop offset="1" stop-color="#b71f27"/></linearGradient>
 <linearGradient id="postG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a2b"/><stop offset=".5" stop-color="#c58a4a"/><stop offset="1" stop-color="#7a4b22"/></linearGradient>
 <pattern id="mndr" width="16" height="10" patternUnits="userSpaceOnUse" y="106"><rect width="16" height="10" fill="#1d4e9e"/><path d="M0 9H16M2.5 9V1H12.5V7H6V4H9.5V5.5" fill="none" stroke="#f2b632" stroke-width="1.3"/></pattern>
 <pattern id="lattice" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M0 12L12 0M-3 3L3 -3M9 15L15 9" stroke="#d9c7a3" stroke-width="1.2"/><path d="M0 0L12 12" stroke="#e4d5b8" stroke-width="1"/></pattern>
</defs>
<!-- hills and ground -->
<path d="M4 210C30 166 100 150 180 150C260 150 330 166 356 210Z" fill="#3fa36b"/>
<path d="M30 210C60 182 120 174 180 174C240 174 300 182 330 210Z" fill="#2f8f5b"/>
<!-- smoke -->
<path d="M180 30C172 20 188 14 180 4" fill="none" stroke="#ffffff" stroke-opacity=".6" stroke-width="5" stroke-linecap="round"/>
<path d="M188 26C182 18 196 12 190 2" fill="none" stroke="#ffffff" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/>
<!-- shadow -->
<ellipse cx="180" cy="184" rx="122" ry="10" fill="#1f5e3c" opacity=".45"/>
<!-- wall -->
<path d="M70 104H290V180H70Z" fill="url(#wallG)"/>
<path d="M70 104H290V180H70Z" fill="url(#lattice)" opacity=".55"/>
<!-- wall ropes -->
<path d="M70 132H290M70 160H290" stroke="#b08a55" stroke-width="2.5"/>
<path d="M70 132H290M70 160H290" stroke="#e8cf9c" stroke-width="1" stroke-dasharray="3 4"/>
<!-- top band with meander -->
<path d="M70 104H290V118H70Z" fill="#1d4e9e"/>
<path d="M70 106H290V116H70Z" fill="url(#mndr)"/>
<!-- roof -->
<path d="M58 106C80 80 130 50 160 40H200C230 50 280 80 302 106Z" fill="url(#roofG)"/>
<path d="M58 106C80 80 130 50 160 40H200C230 50 280 80 302 106" fill="none" stroke="#d8c39c" stroke-width="2"/>
<!-- roof poles (уни) -->
<g stroke="#c9a46a" stroke-width="1.4" opacity=".55"><path d="M165 42L80 102M172 42L120 104M180 42V104M188 42L240 104M195 42L280 102"/></g>
<!-- roof ornament: red band + horns -->
<path d="M58 106C62 101 66 97 70 93H290C294 97 298 101 302 106Z" fill="#c8252c"/>
<path d="M70 93H290" stroke="#f2b632" stroke-width="2"/>
{horns_row(82, 278, 99.5, 9, "#f2b632")}
<g color="#b5322a">
 <g transform="translate(118 66) scale(.32) rotate(-28)"><use href="#horns" width="120" height="60" x="-60" y="-30"/></g>
 <g transform="translate(180 60) scale(.34)"><use href="#horns" width="120" height="60" x="-60" y="-30"/></g>
 <g transform="translate(242 66) scale(.32) rotate(28)"><use href="#horns" width="120" height="60" x="-60" y="-30"/></g>
</g>
<!-- toono (crown) -->
<ellipse cx="180" cy="40" rx="22" ry="6" fill="#c8252c"/>
<ellipse cx="180" cy="38" rx="17" ry="4" fill="#f2b632"/>
<path d="M163 38H197M180 34V42M168 35L192 41M192 35L168 41" stroke="#b71f27" stroke-width="1.5"/>
<path d="M170 34Q180 24 190 34Z" fill="#c8252c"/>
<!-- door -->
<path d="M156 124H204V180H156Z" fill="#f2b632"/>
<path d="M160 128H200V180H160Z" fill="url(#doorG)"/>
<path d="M180 128V180" stroke="#f2b632" stroke-width="2"/>
<g transform="translate(170 150) scale(.15)" color="#f2b632"><use href="#olzy" width="100" height="100" x="-50" y="-50"/></g>
<g transform="translate(190 150) scale(.15)" color="#f2b632"><use href="#olzy" width="100" height="100" x="-50" y="-50"/></g>
<path d="M164 136H176M184 136H196M164 170H176M184 170H196" stroke="#f9d27a" stroke-width="2"/>
<path d="M150 180H210V185H150Z" fill="#8a5a2b"/>
<!-- serge (hitching post) -->
<g>
 <rect x="313.5" y="76" width="9" height="106" rx="4" fill="url(#postG)"/>
 <path d="M312 92H324M312 120H324M312 150H324" stroke="#5e3a18" stroke-width="3" stroke-linecap="round"/>
 <path d="M318 78L310 70L318 58L326 70Z" fill="#c58a4a" stroke="#5e3a18" stroke-width="1.5"/>
 <circle cx="318" cy="54" r="4" fill="#f2b632"/>
 <path d="M318 104C330 108 336 118 344 114" fill="none" stroke="#4aa3e0" stroke-width="5" stroke-linecap="round"/>
 <path d="M318 106C326 114 326 126 334 130" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>
</g>
<!-- grass + flowers -->
<g fill="#5cc27f"><path d="M40 186l4-12 3 12zM52 188l3-9 3 9zM110 190l4-11 3 11zM250 190l3-10 4 10zM292 188l4-12 3 12zM330 190l3-9 3 9z"/></g>
<g><circle cx="98" cy="186" r="3" fill="#ffd84a"/><circle cx="262" cy="188" r="3" fill="#ff8fb1"/><circle cx="34" cy="192" r="3" fill="#ffffff"/><circle cx="342" cy="194" r="3" fill="#ffd84a"/></g>
</svg>"""

SUN = """<svg class="sun" viewBox="0 0 120 120" aria-hidden="true">
<defs>
 <radialGradient id="sunC" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#fff3a6"/><stop offset=".55" stop-color="#ffd13b"/><stop offset="1" stop-color="#f59e1b"/></radialGradient>
 <radialGradient id="sunGlow"><stop offset="0" stop-color="#ffe680" stop-opacity=".55"/><stop offset="1" stop-color="#ffe680" stop-opacity="0"/></radialGradient>
</defs>
<circle cx="60" cy="60" r="58" fill="url(#sunGlow)"/>
<g class="rays">""" + "".join(
    f'<path transform="rotate({k*30} 60 60)" d="M60 6C66 16 66 22 60 30C54 22 54 16 60 6Z" fill="{"#ffc83a" if k % 2 == 0 else "#ff9f2e"}"/>'
    + f'<circle transform="rotate({k*30+15} 60 60)" cx="60" cy="14" r="3" fill="#fff0a0"/>' for k in range(12)) + """</g>
<circle cx="60" cy="60" r="27" fill="url(#sunC)"/>
<circle cx="60" cy="60" r="31" fill="none" stroke="#fff0a0" stroke-width="2" stroke-dasharray="2 5" stroke-linecap="round"/>
<path d="M49 56q3-4 6 0M65 56q3-4 6 0" fill="none" stroke="#8a4b10" stroke-width="2.6" stroke-linecap="round"/>
<path d="M51 66q9 8 18 0" fill="none" stroke="#8a4b10" stroke-width="2.6" stroke-linecap="round"/>
<circle cx="46" cy="64" r="4" fill="#ff8a5c" opacity=".55"/><circle cx="74" cy="64" r="4" fill="#ff8a5c" opacity=".55"/>
</svg>"""

# Emblem supplied by the user (fire, sun and crescent), redrawn as SVG
EMBLEM = """<svg class="emblem" viewBox="0 0 300 530" role="img" aria-label="Огонь, солнце и луна">
<defs><mask id="fireHoles"><rect width="300" height="260" fill="#fff"/>
<path d="M118 104C106 124 104 142 118 154C132 142 130 124 118 104Z" fill="#000"/>
<path d="M182 104C170 124 168 142 182 154C196 142 194 124 182 104Z" fill="#000"/></mask></defs>
<g fill="#f7d34a">
 <g mask="url(#fireHoles)">
  <circle cx="150" cy="172" r="58"/>
  <path d="M90 178C80 140 98 112 88 68C118 90 132 122 128 162Z"/>
  <path d="M210 178C220 140 202 112 212 68C182 90 168 122 172 162Z"/>
  <path d="M118 160C110 115 150 88 142 10C174 46 194 96 182 160Z"/>
 </g>
 <circle cx="150" cy="345" r="105"/>
 <path d="M8 383A142 142 0 0 0 292 383A159 159 0 0 1 8 383Z"/>
</g>
</svg>"""
