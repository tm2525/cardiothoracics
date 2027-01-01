"""Drawings for the deeper sections of 1 January 2027: tracheostomy and the Dor repair. Own drawings, not to scale."""
from figs import svg, T, box, arrow, line

L = 'start'


def x_trache():
    """Front of the neck with the entry level, and the order of a percutaneous tracheostomy."""
    b = T(12, 22, 'Landmarks, from the front', 'f-h', L)
    b += '<path d="M118 44 L222 44 L208 104 L170 120 L132 104 Z" class="f-b0"/>' + T(170, 78, 'Thyroid', 'f-n') + T(170, 96, 'cartilage', 'f-s')
    b += '<rect x="130" y="132" width="80" height="20" rx="8" class="f-b1"/>' + T(226, 147, 'Cricoid', 'f-n', L)
    for i in range(7):
        y = 162 + i * 24
        b += f'<rect x="136" y="{y}" width="68" height="15" rx="6" class="f-{"ok" if i in (1, 2, 3) else "track"}"/>' + T(126, y + 12, str(i + 1), 'f-s', 'end')
    b += '<path d="M70 176 Q92 168 112 186 L228 186 Q248 168 270 176 L262 222 Q240 232 224 210 L116 210 Q100 232 78 222 Z" class="f-warn" style="opacity:.45"/>'
    b += T(280, 196, ['Thyroid isthmus:', 'divide it'], 'f-s', L)
    b += line(112, 236, 228, 236, 'f-cut') + T(280, 240, ['Skin cut, halfway between', 'cricoid and sternal notch'], 'f-s', L)
    b += '<path d="M60 352 Q170 318 280 352" class="f-l" style="fill:none;stroke-width:4"/>' + T(170, 372, 'Sternal notch', 'f-n')
    b += '<path d="M60 318 Q150 330 288 290" style="fill:none;stroke:#c0392b;stroke-width:9;opacity:.75"/>' + T(296, 296, ['Innominate artery:', 'do not go this low'], 'f-s', L)
    b += T(12, 402, 'Green: ring 2 to 4, where the tube goes in', 'f-s', L)
    x = 470
    b += T(x, 22, 'Percutaneous, in order', 'f-h', L)
    S = [('1', 'Oral tube back, cuff below cords'), ('2', 'Needle, midline, air comes back'), ('3', 'See the tip with the bronchoscope'), ('4', 'Guidewire, then small dilator'),
         ('5', 'Single tapered dilator'), ('6', 'Tube over the guide'), ('7', 'See the carina, or a CO2 trace')]
    for i, (n, t) in enumerate(S):
        y = 40 + i * 50
        b += box(x, y, 244, 36, [t], 'ok' if n in '37' else 'b1', 'f-s')
        if i < 6:
            b += arrow(x + 122, y + 36, x + 122, y + 49)
    return svg(414, b)


def x_dor():
    """Three ventricles: open the scar, circular stitch round a balloon, patch and fold."""
    b = ''
    H = ['1. Open mid-scar', '2. Stitch and size', '3. Patch and fold']
    for i, h in enumerate(H):
        x = 20 + i * 240
        b += T(x + 100, 22, h, 'f-h')
        b += f'<path d="M{x + 30} 50 Q{x - 4} 150 {x + 40} 214" class="f-l" style="fill:none;stroke-width:15;opacity:.55"/>'
        b += f'<path d="M{x + 170} 50 Q{x + 204} 150 {x + 160} 214" class="f-l" style="fill:none;stroke-width:15;opacity:.55"/>'
        b += T(x + 100, 62, 'Mitral valve', 'f-s')
        if i == 0:
            b += f'<path d="M{x + 40} 214 Q{x + 46} 292 {x + 88} 304" style="fill:none;stroke:#c0392b;stroke-width:6"/><path d="M{x + 160} 214 Q{x + 154} 292 {x + 112} 304" style="fill:none;stroke:#c0392b;stroke-width:6"/>'
            b += T(x + 100, 250, 'Scar', 'f-n') + line(x + 100, 288, x + 100, 320, 'f-cut')
        if i == 1:
            b += f'<path d="M{x + 40} 214 Q{x + 30} 270 {x + 8} 296" style="fill:none;stroke:#c0392b;stroke-width:6"/><path d="M{x + 160} 214 Q{x + 170} 270 {x + 192} 296" style="fill:none;stroke:#c0392b;stroke-width:6"/>'
            b += f'<ellipse cx="{x + 100}" cy="146" rx="54" ry="66" class="f-b1"/>' + T(x + 100, 142, ['Balloon', '60 mL/m²'], 'f-n')
            b += f'<ellipse cx="{x + 100}" cy="222" rx="58" ry="12" class="f-cut" style="fill:none;stroke-dasharray:7 5"/>' + T(x + 100, 258, 'Circular stitch', 'f-s')
        if i == 2:
            b += f'<rect x="{x + 40}" y="208" width="120" height="12" rx="6" class="f-ok"/>' + T(x + 100, 196, 'Patch', 'f-n')
            b += f'<path d="M{x + 40} 222 Q{x + 60} 262 {x + 150} 246" style="fill:none;stroke:#c0392b;stroke-width:6"/><path d="M{x + 160} 222 Q{x + 150} 276 {x + 54} 262" style="fill:none;stroke:#c0392b;stroke-width:6"/>'
            b += T(x + 100, 300, 'Scar folded over', 'f-s')
    b += T(12, 344, 'Red: scar. Grey: living muscle. Patch only if the neck is wider than 3 cm; otherwise a direct stitch.', 'f-s', L)
    return svg(356, b)
