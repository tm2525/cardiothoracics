"""Drawings for the page k30, Lung ultrasound (1 January 2027)."""
from figs import svg, T, box, arrow, line


def _panel(x, y, title, sub, body, w=226, h=170):
    """One ultrasound screen: two ribs with shadows at the top, then whatever the pattern adds."""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" style="fill:#14181d"/>'
    s += body
    s += T(x + w / 2, y + h + 20, title, 'f-n') + T(x + w / 2, y + h + 38, sub, 'f-s')
    return s


def _ribs(x, y, h=170, shade=True):
    s = ''
    for cx in (x + 38, x + 188):
        if shade:
            s += f'<path d="M{cx - 20} {y + 30} L{cx + 20} {y + 30} L{cx + 26} {y + h} L{cx - 26} {y + h} Z" style="fill:#050607"/>'
        s += f'<path d="M{cx - 20} {y + 34} Q{cx} {y + 14} {cx + 20} {y + 34}" style="stroke:#e8e8e8;stroke-width:4;fill:none"/>'
    return s


def _hl(x1, x2, y, o=1, w=4):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" style="stroke:#fff;stroke-width:{w};opacity:{o}"/>'


def _lab(x, y, s, anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font:700 12.5px var(--sans);fill:#ffd75e">{s}</text>'


def k30_patterns():
    """Five schematic scan patterns."""
    b = ''
    x, y = 8, 8
    n = _ribs(x, y) + _hl(x + 62, x + 164, y + 48) + _hl(x + 68, x + 158, y + 90, .55, 3) + _hl(x + 72, x + 154, y + 132, .32, 3)
    n += _lab(x + 113, y + 42, 'pleura, sliding') + _lab(x + 113, y + 84, 'A-line') + _lab(x + 113, y + 126, 'A-line')
    b += _panel(x, y, 'Normal lung', 'Free air has A-lines too, no sliding', n)
    x = 247
    n = _ribs(x, y) + _hl(x + 62, x + 164, y + 48)
    for cx in (78, 113, 148):
        n += f'<path d="M{x + cx - 3} {y + 49} L{x + cx + 3} {y + 49} L{x + cx + 9} {y + 168} L{x + cx - 9} {y + 168} Z" style="fill:#fff;opacity:.82"/>'
    n += _lab(x + 113, y + 40, '3 or more B-lines')
    b += _panel(x, y, 'B-lines', 'Wet or stiff lung', n)
    x = 486
    n = f'<rect x="{x + 4}" y="{y + 40}" width="218" height="86" style="fill:#000"/>' + _hl(x + 4, x + 222, y + 38, .9, 3)
    n += f'<path d="M{x + 4} {y + 44} L{x + 96} {y + 62} Q{x + 84} {y + 92} {x + 4} {y + 104} Z" style="fill:#8f979f"/>'
    n += f'<path d="M{x + 4} {y + 140} Q{x + 120} {y + 84} {x + 222} {y + 140}" style="stroke:#fff;stroke-width:4;fill:none"/>'
    n += f'<path d="M{x + 4} {y + 144} Q{x + 120} {y + 88} {x + 222} {y + 144} L{x + 222} {y + 166} L{x + 4} {y + 166} Z" style="fill:#596069"/>'
    n += _lab(x + 42, y + 80, 'lung') + _lab(x + 160, y + 80, 'fluid') + _lab(x + 118, y + 152, 'diaphragm, then liver or spleen')
    b += _panel(x, y, 'Effusion', 'Dark space, lung moving in it', n)
    y = 246
    x = 8
    n = _ribs(x, y) + _hl(x + 62, x + 164, y + 48)
    n += f'<path d="M{x + 64} {y + 51} L{x + 162} {y + 51} L{x + 168} {y + 120} L{x + 150} {y + 134} L{x + 128} {y + 120} L{x + 106} {y + 138} L{x + 84} {y + 122} L{x + 60} {y + 132} Z" style="fill:#7d858d"/>'
    for dx, dy in [(86, 72), (98, 84), (112, 74), (124, 90), (138, 78), (104, 104), (126, 108)]:
        n += f'<circle cx="{x + dx}" cy="{y + dy}" r="3" style="fill:#fff"/>'
    n += _lab(x + 113, y + 40, 'looks like liver') + _lab(x + 113, y + 158, 'white specks: air in bronchi')
    b += _panel(x, y, 'Consolidation', 'Solid lung touching the pleura', n)
    x = 247
    w = 465
    n = _hl(x + 6, x + w - 6, y + 50)
    import random
    r = random.Random(3)
    for seg, (a, c) in enumerate([(6, 232), (232, w - 6)]):
        if seg == 0:
            for _ in range(330):
                px, py = r.uniform(a, c - 4), r.uniform(58, 162)
                n += f'<circle cx="{x + px:.0f}" cy="{y + py:.0f}" r="1.3" style="fill:#fff;opacity:{r.uniform(.35, .9):.2f}"/>'
        else:
            for k in range(9):
                n += _hl(x + a + 2, x + c, y + 62 + k * 12, .6, 1.6)
    for k in range(4):
        n += _hl(x + 6, x + w - 6, y + 14 + k * 9, .45, 1.4)
    n += f'<line x1="{x + 232}" y1="{y + 52}" x2="{x + 232}" y2="{y + 168}" style="stroke:#ffd75e;stroke-width:3;stroke-dasharray:6 4"/>'
    for lx, tx, ww in [(119, 'sliding: grainy', 116), (346, 'no sliding: flat lines', 150)]:
        n += f'<rect x="{x + lx - ww / 2}" y="{y + 100}" width="{ww}" height="22" rx="4" style="fill:#14181d"/>' + _lab(x + lx, y + 116, tx)
    b += _panel(x, y, 'Lung point, M-mode (time runs left to right)', 'The edge of the pneumothorax crossing under the probe: confirms it', n, w)
    return svg(462, b)


def k30_ptx():
    """Suspected pneumothorax: order of signs."""
    b = box(10, 10, 700, 42, ['Suspected pneumothorax. Probe on the highest part of the chest (front, if supine)'], 'b1', 'f-n')
    b += arrow(360, 52, 360, 72)
    b += box(120, 74, 480, 56, ['Lung sliding? B-lines? Lung pulse?', 'Any one of them at this spot'], 'b0', 'f-n')
    b += arrow(200, 130, 130, 160) + T(150, 142, 'Yes', 'f-n', 'end')
    b += box(10, 162, 240, 74, ['No pneumothorax HERE', 'Scan the other spots too'], 'ok')
    b += arrow(440, 130, 480, 160) + T(474, 142, 'None', 'f-n', 'start')
    b += box(280, 162, 430, 74, ['Possible pneumothorax', 'Or: pleurodesis, adhesions, unventilated lung, bulla'], 'b1')
    b += arrow(380, 236, 330, 268) + T(338, 250, 'Shocked or failing', 'f-n', 'end')
    b += arrow(590, 236, 590, 268) + T(600, 256, 'Stable', 'f-n', 'start')
    b += box(10, 270, 400, 74, ['Consider draining now', 'Do not wait for the lung point or a film'], 'warn')
    b += box(440, 270, 270, 74, ['Slide sideways:', 'is there a lung point?'], 'b0')
    b += arrow(500, 344, 400, 374) + T(430, 358, 'Yes', 'f-n', 'end')
    b += arrow(620, 344, 620, 374) + T(630, 362, 'No', 'f-n', 'start')
    b += box(160, 376, 290, 56, ['Pneumothorax confirmed', 'Further round the side = bigger'], 'warn')
    b += box(480, 376, 230, 56, ['Not settled:', 'chest film or CT'], 'b0')
    return svg(442, b)
