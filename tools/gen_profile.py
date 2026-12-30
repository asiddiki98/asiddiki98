import random, os, html
OUT = __import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'assets')
random.seed(2049)

CYAN = '#00f0ff'; MAG = '#ff2a6d'; AMBER = '#ffb000'; VIOLET = '#9d4edd'; BG0 = '#05010d'; BG1 = '#140a2e'
MONO = "'SFMono-Regular', 'Menlo', 'Consolas', 'Courier New', monospace"
SANS = "'Helvetica Neue', 'Arial Narrow', 'Arial', sans-serif"

def defs_common():
    return f'''
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="3" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="softglow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="1.6" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="2" fill="#000" opacity="0.22"/>
  </pattern>'''

def rain(w, h, n, color='#9fe8ff', op=0.35, dur=(0.6, 1.3)):
    out = []
    for i in range(n):
        x = random.uniform(0, w + 120); l = random.uniform(10, 26); d = random.uniform(*dur); delay = -random.uniform(0, 2)
        out.append(f'<line x1="{x:.1f}" y1="-30" x2="{x-6:.1f}" y2="{-30+l:.1f}" stroke="{color}" stroke-width="1" opacity="{op*random.uniform(.5,1):.2f}" style="animation:fall {d:.2f}s linear {delay:.2f}s infinite"/>')
    return f'<g class="rain">{"".join(out)}</g>'

def skyline(w, base, layers):
    g = []
    for li, (hmin, hmax, color, wincolor, winp) in enumerate(layers):
        x = -20
        while x < w + 20:
            bw = random.randint(26, 70); bh = random.randint(hmin, hmax)
            y = base - bh
            g.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh+5}" fill="{color}"/>')
            if random.random() < 0.25:  # antenna
                g.append(f'<line x1="{x+bw/2}" y1="{y}" x2="{x+bw/2}" y2="{y-random.randint(10,40)}" stroke="{color}" stroke-width="2"/>')
                if li == len(layers)-1:
                    g.append(f'<circle cx="{x+bw/2}" cy="{y-8}" r="2" fill="{MAG}" class="blink" style="animation-delay:{-random.uniform(0,2):.2f}s"/>')
            # windows
            for wy in range(y + 8, base - 6, 9):
                for wx in range(x + 5, x + bw - 6, 8):
                    if random.random() < winp:
                        c = random.choice(wincolor)
                        cls = ' class="flick"' if random.random() < 0.08 else ''
                        delay = f' style="animation-delay:{-random.uniform(0,6):.2f}s"' if cls else ''
                        g.append(f'<rect x="{wx}" y="{wy}" width="3" height="4" fill="{c}" opacity="{random.uniform(.35,.95):.2f}"{cls}{delay}/>')
            x += bw + random.randint(-4, 6)
    return ''.join(g)

STYLE = f'''
  <style>
    @keyframes fall {{ to {{ transform: translate(-60px, 480px); }} }}
    @keyframes blink {{ 0%,60% {{ opacity: 1 }} 61%,100% {{ opacity: .1 }} }}
    @keyframes flick {{ 0%,92%,100% {{ opacity: .9 }} 93% {{ opacity: .1 }} 95% {{ opacity: .8 }} 97% {{ opacity: .05 }} }}
    @keyframes glitch {{ 0%,88%,100% {{ transform: translate(0,0) }} 89% {{ transform: translate(-3px,1px) }} 91% {{ transform: translate(3px,-1px) }} 93% {{ transform: translate(-1px,0) }} }}
    @keyframes neon {{ 0%,18%,22%,25%,53%,57%,100% {{ opacity: 1 }} 20%,24%,55% {{ opacity: .35 }} }}
    @keyframes type {{ from {{ width: 0 }} }}
    @keyframes caret {{ 50% {{ opacity: 0 }} }}
    @keyframes sweep {{ 0% {{ transform: translateY(-10px) }} 100% {{ transform: translateY(var(--h, 300px)) }} }}
    @keyframes spin {{ to {{ transform: rotate(360deg) }} }}
    @keyframes pulse {{ 0%,100% {{ opacity: .35 }} 50% {{ opacity: 1 }} }}
    @keyframes drift {{ from {{ transform: translateX(-260px) }} to {{ transform: translateX(1460px) }} }}
    .blink {{ animation: blink 1.6s steps(1) infinite }}
    .flick {{ animation: flick 5s infinite }}
    .glitch {{ animation: glitch 4s infinite }}
    .neon {{ animation: neon 6s infinite }}
    .pulse {{ animation: pulse 2.4s ease-in-out infinite }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important }} }}
  </style>'''

def svg(w, h, body, extra_defs=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">
<defs>{defs_common()}{extra_defs}</defs>{STYLE}
{body}
</svg>
'''

# ---------------------------------------------------------------- header
W, H = 1200, 420
sky = f'''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{BG0}"/><stop offset=".55" stop-color="{BG1}"/><stop offset="1" stop-color="#3a0d3a"/></linearGradient>
  <radialGradient id="haze" cx=".5" cy="1" r=".7"><stop offset="0" stop-color="{MAG}" stop-opacity=".45"/><stop offset="1" stop-color="{MAG}" stop-opacity="0"/></radialGradient>
  <radialGradient id="moon" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{AMBER}" stop-opacity=".9"/><stop offset=".6" stop-color="{AMBER}" stop-opacity=".25"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>'''
base = 420
city = skyline(W, base, [
    (120, 230, '#1a0f33', ['#3b2a6b'], 0.10),
    (70, 190, '#0e0820', [CYAN, AMBER, '#ff6b9a'], 0.16),
    (40, 120, '#06030f', [AMBER, CYAN], 0.12),
])
spinner = f'''<g style="animation: drift 18s linear infinite">
    <g transform="translate(0,118)">
      <path d="M0 10 L40 4 L70 10 L40 16 Z" fill="#0a0614" stroke="{CYAN}" stroke-width="1" opacity=".9"/>
      <circle cx="68" cy="10" r="2.5" fill="{AMBER}" filter="url(#glow)"/>
      <circle cx="4" cy="10" r="1.8" fill="{MAG}" class="blink"/>
      <path d="M70 10 L260 0 L260 20 Z" fill="{AMBER}" opacity=".07"/>
    </g></g>'''
title = f'''<g class="glitch" font-family="{SANS}" font-weight="800" text-anchor="middle">
    <text x="603" y="182" font-size="92" letter-spacing="14" fill="{MAG}" opacity=".75">AZIM SIDDIKI</text>
    <text x="597" y="178" font-size="92" letter-spacing="14" fill="{CYAN}" opacity=".75">AZIM SIDDIKI</text>
    <text x="600" y="180" font-size="92" letter-spacing="14" fill="#f4fbff" filter="url(#glow)">AZIM SIDDIKI</text>
  </g>'''
sub = f'''<g font-family="{MONO}" font-size="17" letter-spacing="4" text-anchor="middle">
    <text x="600" y="226" fill="{AMBER}" class="neon" filter="url(#softglow)">FULLSTACK SOFTWARE ENGINEER</text>
    <text x="600" y="256" fill="{CYAN}" opacity=".85">QUEENS, NY  ◆  SECTOR 718  ◆  2026</text>
  </g>'''
hud = f'''<g font-family="{MONO}" font-size="11" fill="{CYAN}" opacity=".75">
    <path d="M24 24 h60 M24 24 v40 M1176 24 h-60 M1176 24 v40" stroke="{CYAN}" stroke-width="2" fill="none"/>
    <text x="34" y="48">SYS://LINK ESTABLISHED</text>
    <text x="1166" y="48" text-anchor="end">LAT 40.7282  LON -73.7949</text>
    <text x="34" y="66" fill="{MAG}" class="blink">● REC</text>
    <text x="1166" y="66" text-anchor="end" fill="{AMBER}">ACID RAIN ADVISORY: ACTIVE</text>
  </g>'''
neonsign = f'''<g font-family="{SANS}" font-weight="700" font-size="22" class="neon" style="animation-delay:-2s">
    <rect x="1034" y="268" width="38" height="104" fill="#0b0418" stroke="{MAG}" stroke-width="2" filter="url(#softglow)"/>
    <text x="1053" y="296" fill="{MAG}" text-anchor="middle" filter="url(#softglow)">コ</text>
    <text x="1053" y="324" fill="{MAG}" text-anchor="middle" filter="url(#softglow)">ー</text>
    <text x="1053" y="352" fill="{MAG}" text-anchor="middle" filter="url(#softglow)">ド</text>
  </g>
  <g font-family="{SANS}" font-weight="700" font-size="15" class="neon" style="animation-delay:-4.3s">
    <rect x="118" y="300" width="104" height="30" fill="#0b0418" stroke="{CYAN}" stroke-width="2" filter="url(#softglow)"/>
    <text x="170" y="320" fill="{CYAN}" text-anchor="middle" letter-spacing="3" filter="url(#softglow)">NOODLES</text>
  </g>'''
body = f'''<rect width="{W}" height="{H}" fill="url(#sky)"/>
  <circle cx="930" cy="110" r="120" fill="url(#moon)"/>
  <ellipse cx="600" cy="420" rx="760" ry="230" fill="url(#haze)"/>
  {spinner}
  {city}
  {neonsign}
  {title}
  {sub}
  {hud}
  {rain(W, H, 140)}
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="{CYAN}" stroke-opacity=".35" stroke-width="2"/>'''
open(f'{OUT}/header.svg', 'w').write(svg(W, H, body, sky))

# ---------------------------------------------------------------- dossier
W, H = 1200, 400
def typed(x, y, label, value, i, color='#e8f9ff'):
    delay = 0.4 + i * 0.55
    chars = len(value)
    return f'''<text x="{x}" y="{y}" font-family="{MONO}" font-size="14" fill="{CYAN}" opacity=".7" letter-spacing="2">{label}</text>
    <text x="{x+190}" y="{y}" font-family="{MONO}" font-size="16" fill="{color}" letter-spacing="1" style="opacity:0;animation: show .01s linear {delay:.2f}s forwards">{html.escape(value)}</text>'''
rows = [
    ('DESIGNATION', 'AZIM SIDDIKI'),
    ('MODEL', 'FULLSTACK ENGINEER // N-718'),
    ('ORIGIN', 'QUEENS, NEW YORK'),
    ('PRIOR FUNCTION', 'BARTENDER  +  CS MAJOR (PARALLEL)'),
    ('LEISURE PROTOCOLS', 'HANDBALL  ·  ANIME  ·  ANCIENT HISTORY'),
    ('PRIME DIRECTIVE', 'LEARN.  BUILD.  EXPERIENCE THE UNIVERSE.'),
]
fields = ''.join(typed(470, 118 + i * 38, l, v, i, AMBER if i == 0 else '#e8f9ff') for i, (l, v) in enumerate(rows))
eye = f'''<g transform="translate(220,205)">
    <circle r="132" fill="#07020f" stroke="{CYAN}" stroke-opacity=".4"/>
    <g style="transform-origin:0 0;animation: spin 24s linear infinite">
      <circle r="118" fill="none" stroke="{CYAN}" stroke-width="1" stroke-dasharray="2 6" opacity=".7"/>
      <circle r="104" fill="none" stroke="{MAG}" stroke-width="1" stroke-dasharray="30 10 4 10" opacity=".6"/>
    </g>
    <path d="M-110 0 Q0 -78 110 0 Q0 78 -110 0 Z" fill="#0d0620" stroke="{CYAN}" stroke-width="2" filter="url(#softglow)"/>
    <circle r="46" fill="url(#iris)"/>
    <g style="transform-origin:0 0;animation: spin 9s linear infinite reverse" opacity=".8">
      {''.join(f'<line x1="0" y1="18" x2="0" y2="44" stroke="{AMBER}" stroke-width="1" opacity="{random.uniform(.25,.8):.2f}" transform="rotate({a})"/>' for a in range(0,360,12))}
    </g>
    <circle r="17" fill="#000"/>
    <circle cx="-8" cy="-9" r="5" fill="#fff" opacity=".85"/>
    <circle r="46" fill="none" stroke="{AMBER}" stroke-width="2" class="pulse"/>
    <line x1="-140" x2="140" y1="0" y2="0" stroke="{MAG}" stroke-width="2" opacity=".85" filter="url(#softglow)" style="animation: eyescan 3.2s ease-in-out infinite alternate"/>
    <text y="160" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{CYAN}" opacity=".8">VOIGHT-KAMPFF // IRIS SCAN</text>
  </g>'''
iris = f'''<radialGradient id="iris" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#2a1600"/><stop offset=".45" stop-color="{AMBER}"/><stop offset=".8" stop-color="#7a3d00"/><stop offset="1" stop-color="#1a0a00"/></radialGradient>'''
body = f'''<style>
    @keyframes show {{ to {{ opacity: 1 }} }}
    @keyframes eyescan {{ from {{ transform: translateY(-60px) }} to {{ transform: translateY(60px) }} }}
  </style>
  <rect width="{W}" height="{H}" fill="{BG0}"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="{CYAN}" stroke-opacity=".35" stroke-width="2"/>
  <path d="M440 40 H1170 M440 360 H1170" stroke="{CYAN}" stroke-opacity=".25"/>
  <text x="470" y="72" font-family="{SANS}" font-weight="800" font-size="26" letter-spacing="8" fill="#f4fbff" filter="url(#softglow)">IDENTITY FILE</text>
  <text x="1170" y="72" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{MAG}" class="blink">◉ SUBJECT: HUMAN (PROBABLY)</text>
  {fields}
  <text x="470" y="390" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{CYAN}" opacity=".5">FILE NO. 0x7A5-AS98  //  CLEARANCE: OPEN SOURCE  //  STATUS: <tspan fill="#39ff88">ONLINE</tspan></text>
  {eye}
  <rect width="{W}" height="{H}" fill="url(#scan)"/>'''
open(f'{OUT}/dossier.svg', 'w').write(svg(W, H, body, iris))

# ---------------------------------------------------------------- stack
groups = [
    ('FRONTEND', CYAN, ['JavaScript', 'React', 'Redux', 'HTML', 'CSS', 'SCSS', 'jQuery', 'Webpack']),
    ('BACKEND', MAG, ['Ruby', 'Ruby on Rails', 'Node.js', 'Express.js', 'RSpec']),
    ('DATA', AMBER, ['PostgreSQL', 'SQL', 'SQLite3', 'MongoDB', 'Mongoose']),
    ('OPS', VIOLET, ['Git', 'AWS', 'Heroku']),
]
W = 1200; y = 70; parts = []
for gi, (name, color, items) in enumerate(groups):
    parts.append(f'<text x="40" y="{y+22}" font-family="{MONO}" font-size="13" letter-spacing="4" fill="{color}" filter="url(#softglow)">{name}</text>')
    x = 200
    for ii, t in enumerate(items):
        tw = 22 + len(t) * 10.2
        d = gi * 0.5 + ii * 0.12
        parts.append(f'''<g style="opacity:0;animation: show .4s ease-out {d:.2f}s forwards">
      <rect x="{x}" y="{y}" width="{tw:.0f}" height="34" rx="3" fill="{color}" fill-opacity=".08" stroke="{color}" stroke-width="1.5" filter="url(#softglow)"/>
      <text x="{x+tw/2:.0f}" y="{y+22}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="#eafcff">{t}</text></g>''')
        x += tw + 12
    y += 56
H = y + 20
body = f'''<style>@keyframes show {{ to {{ opacity: 1 }} }}</style>
  <rect width="{W}" height="{H}" fill="{BG0}"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="{MAG}" stroke-opacity=".35" stroke-width="2"/>
  <text x="40" y="44" font-family="{SANS}" font-weight="800" font-size="22" letter-spacing="8" fill="#f4fbff" filter="url(#softglow)">INSTALLED MODULES</text>
  <text x="1160" y="44" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{CYAN}" opacity=".7">21 / 21 LOADED <tspan class="blink">▮</tspan></text>
  {''.join(parts)}
  <rect width="{W}" height="{H}" fill="url(#scan)"/>'''
open(f'{OUT}/stack.svg', 'w').write(svg(W, H, body))

# ---------------------------------------------------------------- project cards
projects = [
    ('TalentShare', 'SOCIAL PLATFORM FOR CREATIVES', ['Art, photography, music & dance —', 'showcase work, gain exposure,', 'chat with fans.'], 'JS · REACT · SCSS', CYAN, '01'),
    ('WebFlix', 'STREAMING PLATFORM', ['Browse and stream your favorite', 'movies and TV shows.', ''], 'RUBY · RAILS · JS', MAG, '02'),
    ('Dino-Might', 'ARCADE GAME', ['Jump the dynamite. It gets faster.', 'Time it right or get blown', 'into extinction.'], 'VANILLA JS · SCSS', AMBER, '03'),
]
for name, kind, lines, tech, color, num in projects:
    W, H = 380, 250
    shape = f"M1 1 H{W-30} L{W-1} 30 V{H-1} H30 L1 {H-30} Z"
    body = f'''<clipPath id="card"><path d="{shape}"/></clipPath>
  <path d="{shape}" fill="{BG0}"/>
  <path d="{shape}" fill="{color}" fill-opacity=".05" stroke="{color}" stroke-width="2" filter="url(#softglow)"/>
  <text x="24" y="40" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{color}">// PROJECT {num}</text>
  <text x="{W-24}" y="40" text-anchor="end" font-family="{MONO}" font-size="12" fill="{color}" class="blink">●</text>
  <text x="24" y="84" font-family="{SANS}" font-weight="800" font-size="32" letter-spacing="3" fill="#f4fbff" filter="url(#softglow)">{name.upper()}</text>
  <text x="24" y="110" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{color}" opacity=".9">{kind}</text>
  {''.join(f'<text x="24" y="{142+i*20}" font-family="{MONO}" font-size="13" fill="#c9d6e8">{html.escape(l)}</text>' for i, l in enumerate(lines))}
  <line x1="24" x2="{W-24}" y1="206" y2="206" stroke="{color}" stroke-opacity=".35"/>
  <text x="24" y="230" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{color}">{tech}</text>
  <text x="{W-24}" y="230" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="2" fill="#f4fbff">ACCESS ▸</text>
  <rect width="{W}" height="{H}" fill="url(#scan)" clip-path="url(#card)"/>'''
    open(f'{OUT}/project-{name.lower()}.svg', 'w').write(svg(W, H, body))

# ---------------------------------------------------------------- contact buttons
for key, label, color in [('linkedin', 'LINKEDIN', CYAN), ('angellist', 'ANGELLIST', AMBER), ('email', 'TRANSMIT EMAIL', MAG), ('website', 'PORTFOLIO', '#39ff88')]:
    W = 60 + len(label) * 13; H = 52
    body = f'''<path d="M1 1 H{W-14} L{W-1} 14 V{H-1} H14 L1 {H-14} Z" fill="{BG0}"/>
  <path d="M1 1 H{W-14} L{W-1} 14 V{H-1} H14 L1 {H-14} Z" fill="{color}" fill-opacity=".08" stroke="{color}" stroke-width="2" filter="url(#softglow)"/>
  <text x="{W/2}" y="32" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="16" letter-spacing="3" fill="{color}" filter="url(#softglow)" class="neon">{label}</text>'''
    open(f'{OUT}/btn-{key}.svg', 'w').write(svg(W, H, body))

# ---------------------------------------------------------------- footer quote
W, H = 1200, 230
body = f'''<rect width="{W}" height="{H}" fill="{BG0}"/>
  <radialGradient id="fh" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".35"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
  <rect width="{W}" height="{H}" fill="url(#fh)"/>
  {rain(W, H, 70, op=.25)}
  <g text-anchor="middle">
    <text x="600" y="104" font-family="{SANS}" font-style="italic" font-weight="700" font-size="38" letter-spacing="2" fill="#f4fbff" filter="url(#glow)" class="neon">“We are the universe experiencing itself.”</text>
    <text x="600" y="150" font-family="{MONO}" font-size="15" letter-spacing="6" fill="{AMBER}" filter="url(#softglow)">— ALAN WATTS</text>
    <text x="600" y="200" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{CYAN}" opacity=".55">END OF TRANSMISSION <tspan class="blink">▮</tspan></text>
  </g>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="{VIOLET}" stroke-opacity=".45" stroke-width="2"/>'''
open(f'{OUT}/footer.svg', 'w').write(svg(W, H, body))

# ---------------------------------------------------------------- divider
W, H = 1200, 24
body = f'''<line x1="0" x2="{W}" y1="12" y2="12" stroke="{CYAN}" stroke-opacity=".25"/>
  <rect x="0" y="10" width="160" height="4" fill="{MAG}" filter="url(#softglow)" style="animation: slide 4s ease-in-out infinite alternate"/>
  <style>@keyframes slide {{ from {{ transform: translateX(0) }} to {{ transform: translateX({W-160}px) }} }}</style>'''
open(f'{OUT}/divider.svg', 'w').write(svg(W, H, body))
print('ok', sorted(os.listdir(OUT)))
