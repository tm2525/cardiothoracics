"""Drawings for the page k36, Cardioplegia by operation and circulatory arrest (1 January 2027)."""
from figs import svg, T, box, arrow, line


def k36_choose():
    """Four questions that settle route and solution."""
    b = ''
    rows = [
        (['1. Does the aortic', 'valve leak?'], ['Not the root alone', 'Each ostium, or retrograde, or both. Vent early'], 'warn'),
        (['2. Is a coronary', 'blocked or grafted?'], ['Root plus retrograde', 'And down each finished vein graft'], 'b1'),
        (['3. How long is', 'the clamp?'], ['Short, low risk: one dose is fine (del Nido, HTK)', 'Long or complex: plan repeat doses'], 'b1'),
        (['4. Anaemia, small', 'patient, kidney disease?'], ['Blood cardioplegia', 'It dilutes the blood least'], 'b1'),
    ]
    for i, (q, a, c) in enumerate(rows):
        y = 10 + i * 88
        b += box(10, y, 220, 66, q, 'b0', 'f-n')
        b += arrow(230, y + 33, 282, y + 33) + T(256, y + 26, 'Yes' if i != 2 else '', 'f-n')
        b += f'<rect x="284" y="{y}" width="426" height="66" rx="9" class="f-{c}"/>'
        b += T(497, y + 28, a[0], 'f-n') + T(497, y + 48, a[1])
        if i < 3:
            b += arrow(120, y + 66, 120, y + 86)
    b += box(10, 362, 700, 44, ['All four fine: root cardioplegia, any standard solution, heart kept empty'], 'ok', 'f-n')
    b += arrow(120, 340, 120, 360)
    return svg(416, b)


def k36_hca():
    """Operations on the temperature scale."""
    x0, x1, lo, hi = 236, 700, 16, 36

    def X(t):
        return x0 + (x1 - x0) * (t - lo) / (hi - lo)
    b = ''
    top, bot = 54, 424
    for a, c, name, cls in [(16, 20, 'Deep', 'b1'), (20, 24, 'Low-mod.', 'b0'), (24, 28, 'High-mod.', 'ok'), (28, 36, 'Mild', 'b0')]:
        b += f'<rect x="{X(a)}" y="26" width="{X(c) - X(a) - 2}" height="26" rx="5" class="f-{cls}"/>' + T((X(a) + X(c)) / 2, 44, name, 'f-n')
    for t in (16, 20, 24, 28, 32, 36):
        b += f'<line x1="{X(t)}" y1="{top}" x2="{X(t)}" y2="{bot}" class="f-l" style="opacity:.25"/>' + T(X(t), bot + 18, f'{t}°C')
    rows = [
        ('Hemiarch', 24.1, 28, 'with brain perfusion'),
        ('Total arch, FET', 24.1, 28, 'both sides past 40 min'),
        ('Endarterectomy, UK', 20, 20, '20 min at a time'),
        ('Endarterectomy, Pavia', 24, 24, '7 to 10 min at a time'),
        ('Thoracoabdominal', 18, 18, 'if no safe clamp site'),
        ('Tumour in the cava', 18, 20, 'arrest alone'),
        ('Porcelain aorta', 20, 20, 'silent EEG'),
        ('Neonate, arrest alone', 18, 18, 'aim under about 40 min'),
        ('Neonate, perfused', 20, 22, '25 to 50 mL/kg/min'),
    ]
    for i, (n, a, c, note) in enumerate(rows):
        y = top + 12 + i * 40
        b += T(x0 - 12, y + 19, n, 'f-n', 'end')
        if a == c:
            b += f'<circle cx="{X(a)}" cy="{y + 14}" r="9" style="fill:#c0392b"/>'
            tx = X(a) + 16
        else:
            b += f'<rect x="{X(a)}" y="{y + 5}" width="{X(c) - X(a)}" height="18" rx="9" style="fill:#c0392b"/>'
            tx = X(c) + 10
        b += T(tx, y + 19, note, '', 'start')
    b += T(12, 44, 'Core temperature band', 'f-n', 'start')
    return svg(454, b)
