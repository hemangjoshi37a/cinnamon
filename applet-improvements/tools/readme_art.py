#!/usr/bin/env python3
"""Draws the README's SVG art into ../docs/art (needs fontTools and the Ubuntu Sans font).
Text becomes outlines, so it looks the same everywhere. Palette: Mint green to cinnamon."""
import math
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).resolve().parent.parent / 'docs/art'
OUT.mkdir(parents=True, exist_ok=True)
FONT = '/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf'
FONTS = {}

MINT, LEAF, AMBER, CINNAMON = '#9fd36b', '#6fb04a', '#e2a65a', '#c8693c'
INK, CARD, LINE = '#eef3e6', '#1e231b', '#8fae6a'


def font(weight):
    if weight not in FONTS:
        f = instantiateVariableFont(TTFont(FONT), {'wght': weight, 'wdth': 100})
        FONTS[weight] = (f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)
    return FONTS[weight]


def text(s, x, y, size, weight=700, gap=0.0, anchor='l'):
    glyphs, cmap, upm = font(weight)
    k = size / upm
    w = sum(glyphs[cmap.get(ord(c), '.notdef')].width * k + gap for c in s) - gap
    x -= {'l': 0, 'm': w / 2, 'r': w}[anchor]
    d = []
    for c in s:
        g = glyphs[cmap.get(ord(c), '.notdef')]
        pen = SVGPathPen(glyphs, ntos=lambda v: ('%.2f' % v).rstrip('0').rstrip('.'))
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        d.append(pen.getCommands())
        x += g.width * k + gap
    return ''.join(d), w


GRAD = (f'<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{MINT}"/><stop offset=".55" stop-color="{AMBER}"/>'
        f'<stop offset="1" stop-color="{CINNAMON}"/></linearGradient>')
BG = ('<linearGradient id="bg" x1="0" x2="1" y2="1"><stop offset="0" stop-color="#151a13"/><stop offset=".6" stop-color="#1c1d16"/>'
      '<stop offset="1" stop-color="#2a1e16"/></linearGradient>')


def save(name, w, h, body, defs=''):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
                            f'<defs>{GRAD}{BG}{defs}</defs>{body}</svg>\n')


def wave(x0, x1, y, amp, period, phase):
    return 'M' + 'L'.join(f'{x:.1f} {y + amp * math.sin((x - x0) / period * 2 * math.pi + phase):.2f}' for x in range(int(x0), int(x1) + 1, 8))


def header(name, title):
    W, H = 1000, 70
    d, w = text(title, 4, 36, 30, 700, 0.6)
    fr = ';'.join(wave(0, W, 55, 4, 90, -p * math.pi / 4) for p in range(9))
    save(f'h-{name}.svg', W, H,
         f'<path d="{d}" fill="url(#g)"/>'
         f'<path d="{wave(0, W, 55, 4, 90, 0)}" fill="none" stroke="url(#g)" stroke-width="2.5" stroke-linecap="round" mask="url(#m)">'
         f'<animate attributeName="d" values="{fr}" dur="4s" repeatCount="indefinite"/></path>',
         '<linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#fff" stop-opacity=".55"/>'
         '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="m"><rect width="1000" height="70" fill="url(#f)"/></mask>')


def icon(kind):                        # drawn in a 24x24 box
    s = 'fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"'
    return {
        'sound': f'<path {s} d="M4 9.5h3.500L12 5.500v13L7.500 14.500H4z"/><path {s} d="M16 9l5 5M21 9l-5 5"/>',
        'calendar': f'<rect {s} x="3" y="5" width="18" height="16" rx="2.500"/><path {s} d="M3 10h18M8 3v4M16 3v4"/><rect x="13" y="13.500" width="4" height="4" rx="1" fill="currentColor"/>',
        'drive': f'<rect {s} x="7" y="3" width="10" height="9" rx="1.500"/><path {s} d="M5 12h14v6.500a2.500 2.500 0 0 1-2.500 2.500h-9A2.500 2.500 0 0 1 5 18.500z"/><path {s} d="M10 6.500h.1M14 6.500h.1"/>',
        'menu': f'<rect {s} x="3" y="3" width="18" height="18" rx="3"/><path {s} d="M7 8h7M7 12h10M7 16h6"/><path {s} d="M19 13v6M17 17l2 2 2-2"/>',
        'windows': f'<rect {s} x="3" y="4" width="14" height="11" rx="2"/><rect {s} x="9" y="8" width="7" height="5" rx="1"/><path {s} d="M3 20h18"/><rect x="5" y="18.500" width="5" height="3" rx="1" fill="currentColor"/>',
        'power': f'<rect {s} x="3" y="7" width="16" height="10" rx="2"/><path {s} d="M21 10.500v3"/><path {s} d="M11.500 8.800 9 12.200h3.500L10 15.400"/>',
        'try': f'<path {s} d="M12 3v11M7.500 9.500 12 14l4.500-4.500"/><path {s} d="M4 16v2.500A2.500 2.500 0 0 0 6.500 21h11a2.500 2.500 0 0 0 2.500-2.500V16"/>',
        'list': f'<path {s} d="M8 6h13M8 12h13M8 18h13"/><circle cx="4" cy="6" r="1.300" fill="currentColor"/><circle cx="4" cy="12" r="1.300" fill="currentColor"/><circle cx="4" cy="18" r="1.300" fill="currentColor"/>',
        'spices': f'<path {s} d="M12 21c-4.500-2-7-5.500-7-10 3 0 5.500 1.300 7 3.500 1.500-2.200 4-3.500 7-3.500 0 4.500-2.500 8-7 10z"/><path {s} d="M12 14.500V3M9 6l3-3 3 3"/>',
    }[kind]


def scallop(cx, cy, r, lobes=9):
    pts = []
    for i in range(180):
        a = math.radians(i * 2)
        q = r * (1 + .055 * math.cos(lobes * a))
        pts.append(f'{cx + q * math.cos(a):.1f} {cy + q * math.sin(a):.1f}')
    return 'M' + 'L'.join(pts) + 'Z'


def badge(name, back, front):
    save(f'i-{name}.svg', 64, 64, f'<path d="{scallop(32, 32, 28)}" fill="{back}"><animateTransform attributeName="transform" type="rotate" '
         f'from="0 32 32" to="40 32 32" dur="6s" repeatCount="indefinite"/></path><g transform="translate(17 17) scale(1.25)" color="{front}">{icon(name)}</g>')


def pill(name, label, filled=False, kind=None):
    pad, size = 22, 14.5
    lead = 26 if kind else 0
    d, w = text(label, pad + lead, 27, size, 700 if filled else 600, 0.8)
    W = round(w + 2 * pad + lead)
    back = 'url(#g)' if filled else '#23291f'
    fg = '#1b1f17' if filled else '#fff'
    ic = f'<g transform="translate({pad - 4} 11) scale(.83)" color="{fg}">{icon(kind)}</g>' if kind else ''
    save(f'{name}.svg', W, 42, f'<rect x="1" y="1" width="{W - 2}" height="40" rx="20" fill="{back}" stroke="{LINE}" stroke-opacity=".7"/>{ic}<path d="{d}" fill="{fg}"/>')


APPLETS = [('sound', 'SOUND'), ('calendar', 'CALENDAR'), ('drive', 'DRIVES'), ('menu', 'MENU'), ('windows', 'WINDOW LIST'), ('power', 'POWER')]
COLS = [('#35482a', '#dff2c8'), ('#4d3522', '#ffe0c2')]


def banner():
    W, H = 1200, 330
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="28" fill="url(#bg)" stroke="{LINE}" stroke-opacity=".45"/>',
         f'<path d="{wave(30, W - 30, 70, 10, 330, 0)}" fill="none" stroke="{MINT}" stroke-opacity=".12" stroke-width="2"/>',
         f'<path d="{wave(30, W - 30, 120, 12, 420, 1.4)}" fill="none" stroke="{AMBER}" stroke-opacity=".12" stroke-width="2"/>']
    d, _ = text('CINNAMON APPLET IMPROVEMENTS', W / 2, 92, 46, 800, 1.5, 'm')
    b.append(f'<path d="{d}" fill="url(#g)"/>')
    d, _ = text('Six fixes for the applets that ship with Cinnamon, each shown before and after', W / 2, 132, 19, 500, 0.3, 'm')
    b.append(f'<path d="{d}" fill="{INK}" fill-opacity=".85"/>')
    # a panel with the six applets; each lights up in turn and gets a tick
    b.append(f'<rect x="80" y="196" width="{W - 160}" height="70" rx="16" fill="#101310" stroke="{LINE}" stroke-opacity=".35"/>')
    n, dur = len(APPLETS), 7.2
    for i, (kind, label) in enumerate(APPLETS):
        x = 80 + (W - 160) / n * (i + .5)
        y = 231
        back, front = COLS[i % 2]
        t0 = .08 + i * .12
        kt = f'0;{t0:.3f};{t0 + .04:.3f};.92;1'
        b.append(f'<circle cx="{x:.1f}" cy="{y}" r="24" fill="{back}"/>'
                 f'<circle cx="{x:.1f}" cy="{y}" r="24" fill="none" stroke="url(#g)" stroke-width="3" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/></circle>'
                 f'<g transform="translate({x - 14.4:.1f} {y - 14.4}) scale(1.2)" color="{front}">{icon(kind)}</g>')
        b.append(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/>'
                 f'<circle cx="{x + 18:.1f}" cy="{y - 18}" r="9" fill="{MINT}"/><path d="M{x + 13.5:.1f} {y - 18}l3 3 5-6" fill="none" stroke="#1b1f17" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>')
        d, _ = text(label, x, 300, 13, 600, 1.4, 'm')
        b.append(f'<path d="{d}" fill="{INK}" fill-opacity=".8"/>')
    save('banner.svg', W, H, ''.join(b))


def keys():
    """The calendar's keys and what they do."""
    W, H = 1200, 170
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="24" fill="url(#bg)" stroke="{LINE}" stroke-opacity=".45"/>']
    arrow = {'L': 'M17 12H7m4-4-4 4 4 4', 'R': 'M7 12h10m-4-4 4 4-4 4', 'U': 'M12 17V7m-4 4 4-4 4 4', 'D': 'M12 7v10m-4-4 4 4 4-4'}
    groups = [(['L', 'R'], 'DAY'), (['U', 'D'], 'WEEK'), (['PG UP', 'PG DN'], 'MONTH'), (['HOME'], 'TODAY')]
    x, i = 60, 0
    for keys_, label in groups:
        x0 = x
        for k in keys_:
            w = 56 if k in arrow else 26 + text(k, 0, 0, 15, 700, 1)[1]
            delay = i * .35
            b.append(f'<g><rect x="{x}" y="44" width="{w:.0f}" height="56" rx="12" fill="#2b3226" stroke="{LINE}" stroke-opacity=".8"/>'
                     f'<rect x="{x}" y="44" width="{w:.0f}" height="56" rx="12" fill="url(#g)" opacity="0">'
                     f'<animate attributeName="opacity" values="0;0;.9;0;0" keyTimes="0;{delay / 4.2:.3f};{(delay + .12) / 4.2:.3f};{(delay + .5) / 4.2:.3f};1" dur="4.2s" repeatCount="indefinite"/></rect>')
            if k in arrow:
                b.append(f'<g transform="translate({x + 10} 54) scale(1.5)"><path d="{arrow[k]}" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
            else:
                d, _ = text(k, x + w / 2, 78, 15, 700, 1, 'm')
                b.append(f'<path d="{d}" fill="{INK}"/></g>')
            x += w + 12
            i += 1
        d, _ = text(label, (x0 + x - 12) / 2, 132, 15, 600, 1.6, 'm')
        b.append(f'<path d="{d}" fill="{AMBER}"/>')
        x += 56
    save('keys.svg', W, H, ''.join(b))


def drives():
    """One mounts-updated signal reaching the applet instances, before and after the fix."""
    W, H = 1200, 380
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="28" fill="url(#bg)" stroke="{LINE}" stroke-opacity=".45"/>',
         f'<path d="M600 30V350" stroke="{LINE}" stroke-opacity=".3" stroke-width="2" stroke-dasharray="6 8"/>']
    dur = 3.6
    boxes = ['LIVE APPLET', 'AFTER RELOAD 1', 'AFTER RELOAD 2', 'AFTER RELOAD 3', 'REMOVED FROM PANEL']
    for side, (title, colour, live) in enumerate((('BEFORE', '#d9775a', 5), ('AFTER', MINT, 1))):
        ox = side * 600
        d, _ = text(title, ox + 40, 58, 22, 800, 2)
        b.append(f'<path d="{d}" fill="{colour}"/>')
        # signal source
        sx, sy = ox + 92, 210
        b.append(f'<circle cx="{sx}" cy="{sy}" r="34" fill="#2b3226" stroke="{LINE}"/>'
                 f'<circle cx="{sx}" cy="{sy}" r="34" fill="none" stroke="{AMBER}" stroke-width="3"><animate attributeName="r" values="34;34;58" keyTimes="0;.05;.35" dur="{dur}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.05;.35;1" dur="{dur}s" repeatCount="indefinite"/></circle>'
                 f'<g transform="translate({sx - 14.4} {sy - 14.4}) scale(1.2)" color="{INK}">{icon("drive")}</g>')
        for k, label in enumerate(('MOUNT', 'CHANGES')):
            d, _ = text(label, sx, sy + 56 + k * 17, 12, 600, 1.2, 'm')
            b.append(f'<path d="{d}" fill="{INK}" fill-opacity=".75"/>')
        for i, label in enumerate(boxes):
            y = 98 + i * 50
            bx = ox + 240
            on = i < live
            p = f'M{sx + 34} {sy}C{sx + 100} {sy} {bx - 70} {y + 18} {bx} {y + 18}'
            b.append(f'<path d="{p}" fill="none" stroke="{colour if on else "#5d6656"}" stroke-opacity="{.55 if on else .35}" stroke-width="2.2"'
                     f'{"" if on else " stroke-dasharray=\"4 6\""}/>')
            b.append(f'<rect x="{bx}" y="{y}" width="200" height="36" rx="10" fill="#262c22" stroke="{colour if on else "#5d6656"}" stroke-opacity=".8"/>')
            if on:
                b.append(f'<circle r="5" fill="{colour}"><animateMotion path="{p}" keyPoints="0;0;1;1" keyTimes="0;.06;.32;1" calcMode="spline" keySplines="0 0 1 1;.3 0 .2 1;0 0 1 1" dur="{dur}s" repeatCount="indefinite"/>'
                         f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.06;.32;.36;1" dur="{dur}s" repeatCount="indefinite"/></circle>'
                         f'<rect x="{bx}" y="{y}" width="200" height="36" rx="10" fill="{colour}" opacity="0"><animate attributeName="opacity" values="0;0;.55;0;0" keyTimes="0;.32;.36;.6;1" dur="{dur}s" repeatCount="indefinite"/></rect>')
            d, _ = text(label, bx + 100, y + 23, 12.5, 600, 1, 'm')
            b.append(f'<path d="{d}" fill="{INK}" fill-opacity="{.95 if on else .4}"/>')
            if not on:
                d, _ = text('DISCONNECTED', bx + 212, y + 23, 11, 600, 1)
                b.append(f'<path d="{d}" fill="{MINT}" fill-opacity=".7"/>')
        # counter, top right of each half
        d, _ = text(str(live), ox + 418, 70, 48, 800, 0, 'r')
        b.append(f'<path d="{d}" fill="{colour}"><animate attributeName="fill-opacity" values=".35;.35;1;1;.35" keyTimes="0;.34;.4;.85;1" dur="{dur}s" repeatCount="indefinite"/></path>')
        for k, label in enumerate(('MENU REBUILDS', 'PER MOUNT CHANGE')):
            d, _ = text(label, ox + 428, 50 + k * 17, 12, 600, 1.2)
            b.append(f'<path d="{d}" fill="{INK}" fill-opacity=".75"/>')
    save('drives.svg', W, H, ''.join(b))


for n, t in (('summary', 'SIX FIXES AT A GLANCE'), ('sound', 'SOUND: MUTED STAYS MUTED'), ('calendar', 'CALENDAR: USE THE KEYBOARD'),
             ('drives', 'REMOVABLE DRIVES: NO LEFTOVERS'), ('menu', 'MENU: SCROLL OVER A CONTEXT MENU'),
             ('windows', 'WINDOW LIST: DIALOGS DON\'T BLOCK IT'), ('power', 'POWER: KEEP THE DEVICE LIST'),
             ('try', 'TRY THEM'), ('more', 'MORE IMPROVED APPLETS')):
    header(n, t)
for i, (k, _) in enumerate(APPLETS):
    badge(k, *COLS[i % 2])
pill('b-try', 'TRY THEM', True, 'try')
pill('b-summary', 'SUMMARY', False, 'list')
pill('b-spices', 'MORE APPLETS', False, 'spices')
for n, t in (('t-cinnamon', 'CINNAMON 6.6'), ('t-x11', 'X11'), ('t-gpl', 'GPL-2.0'), ('t-fixes', '6 FIXES')):
    pill(n, t)
banner()
keys()
drives()
