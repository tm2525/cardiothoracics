"""Drawings for Cardiac 6: how far to go in the arch in acute type A dissection (1 January 2027). Arrangement schematics."""
from math import cos, sin, radians
from figs import svg, T, box, arrow, line, bars


def _pt(cx, cy, r, deg):
    return cx + r * cos(radians(deg)), cy - r * sin(radians(deg))


def _graft(d, w=18):
    return f'<path d="{d}" class="f-duct" style="stroke-width:{w};opacity:.8;stroke-linecap:butt"/>'


def _zig(x, y0, y1, w=9, step=8):
    d, y, k = f'M{x - w} {y0}', y0, 0
    while y + step <= y1:
        y += step
        k += 1
        d += f' L{x + (w if k % 2 else -w)} {y}'
    return f'<path d="{d}" class="f-l"/>'


def _panel(x0, y0, head, lines, kind):
    """One aorta: ascending on the left, arch over the top, descending on the right, with one repair drawn in."""
    cx, cy, r = x0 + 74, y0 + 112, 44
    L, R, bot = cx - r, cx + r, y0 + 236
    b = T(x0 + 8, y0 + 18, head, 'f-h', 'start')
    b += f'<path d="M{L} {y0 + 196} L{L} {cy} A{r} {r} 0 0 1 {R} {cy} L{R} {bot}" class="f-vessel" style="stroke-width:28"/>'
    for deg in (128, 96, 64):
        (x1, y1), (x2, y2) = _pt(cx, cy, r, deg), _pt(cx, cy, r + 32, deg)
        b += f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" class="f-vessel" style="stroke-width:10"/>'
    asc = f'M{L} {y0 + 196} L{L} '
    if kind in ('hemi', 'stent'):
        b += _graft(asc + f'{cy - 4}')
        b += line(L - 17, cy - 16, L + 26, cy + 8, 'f-cut')
    if kind == 'amds':
        b += _graft(asc + f'{cy + 14}')
        b += f'<path d="M{L} {cy + 4} L{L} {cy} A{r} {r} 0 0 1 {R} {cy} L{R} {cy + 82}" class="f-stent" style="stroke-width:16;stroke-dasharray:2 5"/>'
        b += line(L - 18, cy + 12, L + 18, cy + 12, 'f-cut')
    if kind == 'stent':
        b += f'<rect x="{R - 10}" y="{cy + 14}" width="20" height="84" rx="4" class="f-ok"/>' + _zig(R, cy + 16, cy + 96)
    if kind == 'zone2':
        ex, ey = _pt(cx, cy, r, 80)
        b += _graft(asc + f'{cy} A{r} {r} 0 0 1 {ex:.1f} {ey:.1f}')
        for deg in (128, 96):
            (x1, y1), (x2, y2) = _pt(cx, cy, r, deg), _pt(cx, cy, r + 26, deg)
            b += _graft(f'M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}', 7)
        (x1, y1), (x2, y2) = _pt(cx, cy, r - 18, 78), _pt(cx, cy, r + 18, 78)
        b += line(round(x1), round(y1), round(x2), round(y2), 'f-cut')
        b += f'<rect x="{R - 10}" y="{cy + 4}" width="20" height="84" rx="4" class="f-dash"/>'
    if kind == 'fet':
        b += _graft(asc + f'{cy} A{r} {r} 0 0 1 {R} {cy}')
        for deg in (128, 96, 64):
            (x1, y1), (x2, y2) = _pt(cx, cy, r, deg), _pt(cx, cy, r + 26, deg)
            b += _graft(f'M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}', 7)
        b += f'<rect x="{R - 10}" y="{cy + 2}" width="20" height="84" rx="4" class="f-ok"/>' + _zig(R, cy + 4, cy + 84)
        b += line(R - 18, cy, R + 18, cy, 'f-cut')
    b += T(R + 24, y0 + 112, lines, 'f-s', 'start')
    return b


def arch_options():
    b = T(12, 20, 'Five ways to finish the distal end', 'f-h', 'start')
    P = [('1 Hemiarch', ['Bevelled cut', 'under the arch.', 'Flap left in', 'the arch'], 'hemi'),
         ('2 Hemiarch + AMDS', ['Straight cut.', 'Bare stent in', 'the arch; cuff', 'seals the join'], 'amds'),
         ('3 Hemiarch + stent graft', ['Covered stent', 'graft dropped', 'into the', 'descending'], 'stent'),
         ('4 Zone 2 arch', ['Two branches', 'moved. TEVAR', 'later if needed', '(grey dashes)'], 'zone2'),
         ('5 Total arch + FET', ['Whole arch and', 'branches; stent', 'graft fixed in', 'the descending'], 'fet')]
    for i, (h, l, k) in enumerate(P):
        b += _panel(4 + (i % 3) * 240, 30 + (i // 3) * 262, h, l, k)
    x, y = 496, 324
    b += T(x, y, 'Key', 'f-h', 'start')
    b += _graft(f'M{x} {y + 24} L{x + 34} {y + 24}', 12) + T(x + 44, y + 28, 'Fabric graft', 'f-s', 'start')
    b += f'<path d="M{x} {y + 50} L{x + 34} {y + 50}" class="f-stent" style="stroke-width:12;stroke-dasharray:2 5"/>' + T(x + 44, y + 54, 'Bare stent (not covered)', 'f-s', 'start')
    b += f'<rect x="{x}" y="{y + 67}" width="34" height="16" rx="3" class="f-ok"/>' + f'<path d="M{x + 2} {y + 81} L{x + 9} {y + 69} L{x + 16} {y + 81} L{x + 23} {y + 69} L{x + 30} {y + 81}" class="f-l"/>' + T(x + 44, y + 80, 'Covered stent graft', 'f-s', 'start')
    b += line(x, y + 102, x + 34, y + 102, 'f-cut') + T(x + 44, y + 106, 'Suture line', 'f-s', 'start')
    b += T(x, y + 140, ['1 to 3 leave the arch in place.', '4 and 5 replace it: longer arrest,', 'bigger operation.'], 'f-s', 'start')
    return svg(556, b)


def arch_choice():
    b = T(12, 20, 'Acute type A: how far to go', 'f-h', 'start')
    b += box(160, 32, 400, 44, ['Resect the tear, open distal anastomosis.', 'Look inside the arch under arrest'], 'b1', 'f-s')
    b += arrow(360, 76, 360, 94)
    b += box(120, 96, 480, 62, ['Any of these?', 'Arch tear the hemiarch cut will not remove; arch over 45 mm;', 'tear in the first part of the descending aorta'], 'b0', 'f-s')
    b += arrow(200, 158, 200, 184) + T(190, 176, 'Yes', 'f-h', 'end')
    b += arrow(520, 158, 520, 184) + T(530, 176, 'No', 'f-h', 'start')
    b += box(10, 186, 340, 78, ['Total arch, usually with FET', 'If the patient is too sick for it: the shortest', 'operation that removes the tear,', 'then TEVAR or redo later'], 'warn', 'f-s')
    b += box(370, 186, 340, 44, ['Dissection runs past the arch (DeBakey I)?'], 'b0', 'f-s')
    b += arrow(450, 230, 450, 284) + T(440, 262, 'No', 'f-h', 'end')
    b += arrow(630, 230, 630, 284) + T(640, 262, 'Yes', 'f-h', 'start')
    b += box(370, 286, 150, 62, ['Hemiarch', '(DeBakey II)'], 'ok', 'f-s')
    b += box(530, 286, 180, 62, ['Hemiarch is still', 'the default.', 'Consider adding:'], 'ok', 'f-s')
    b += arrow(640, 348, 640, 370) + line(580, 348, 580, 359) + line(580, 359, 200, 359) + arrow(200, 359, 200, 371)
    b += box(10, 372, 345, 92, ['AMDS', 'Tear in root or ascending only, arch 20 to 45 mm,', 'trained team. Main case: malperfusion.', 'Not in connective tissue disease'], 'b1', 'f-s')
    b += box(365, 372, 345, 92, ['FET or antegrade stent graft', 'Young or heritable disease (FET), or', 'malperfusion from the descending aorta,', 'in an expert centre'], 'b1', 'f-s')
    b += T(12, 486, ['A teaching summary of EACTS/STS 2024, AATS 2021, ACC/AHA 2022 and the UK Aortic Society 2026 statement,',
                     'not a guideline algorithm. Persistent gut, kidney or limb ischaemia after repair: angiography and stenting.'], 'f-s', 'start')
    return svg(514, b)


def amds_cut():
    b = ''
    for x0, head, good in [(0, 'Usual hemiarch cut: avoid for AMDS', False), (365, 'Straight cut: for AMDS', True)]:
        b += T(x0 + 12, 20, head, 'f-h', 'start')
        cx, cy, r = x0 + 130, 150, 62
        L = cx - r
        b += f'<path d="M{L} {cy + 30} L{L} {cy} A{r} {r} 0 0 1 {cx + r} {cy} L{cx + r} 268" class="f-vessel" style="stroke-width:40"/>'
        for deg in (126, 96, 66):
            (x1, y1), (x2, y2) = _pt(cx, cy, r, deg), _pt(cx, cy, r + 42, deg)
            b += f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" class="f-vessel" style="stroke-width:13"/>'
        if good:
            b += line(L - 26, cy + 8, L + 26, cy + 8, 'f-cut')
            b += f'<ellipse cx="{x0 + 262}" cy="120" rx="27" ry="27" class="f-ok"/>' + T(x0 + 262, 168, ['Round opening:', 'cuff lies flat'], 'f-s')
            b += T(x0 + 222, 224, ['Over 1 cm of aorta', 'left below the', 'innominate artery'], 'f-s', 'start')
        else:
            b += line(L - 24, cy - 28, L + 62, cy + 2, 'f-cut')
            b += f'<ellipse cx="{x0 + 278}" cy="120" rx="44" ry="22" class="f-warn"/>' + T(x0 + 278, 168, ['Oval opening:', 'poor fit for the', 'round cuff'], 'f-s')
    b += T(12, 306, 'The join, in layers from outside in (two suture lines)', 'f-h', 'start')
    for i, (t, c) in enumerate([('Felt strip outside', 'b0'), ('Aortic wall', 'warn'), ('AMDS cuff, unfolded', 'b1'), ('Then the tube graft', 'ok')]):
        b += box(10 + i * 177, 318, 169, 38, [t], c, 'f-s')
    b += T(12, 380, ['First line: cuff to aorta and felt, all the way round. Second line: graft to that first line.',
                     'Leave out the first line and a new tear at the join becomes more likely (UK Aortic Society 2026).'], 'f-s', 'start')
    return svg(408, b)


def amds_evidence():
    h, b = bars([('New tear at the join: hemiarch (White)', 43.3, 'warn'), ('hemiarch + AMDS', 11.8, 'ok'),
                 ('New tear at the join: hemiarch (Pitts)', 45, 'warn'), ('hemiarch + AMDS', 17, 'ok'),
                 ('Death at 30 days: hemiarch (Pitts)', 19, 'b1'), ('hemiarch + AMDS (P = 0.61)', 15, 'b1')],
                '%', 60, 'AMDS: fewer new tears, no proven survival gain', 290)
    b += T(12, h + 12, ['White 2024: two centres, 114 patients, unmatched; CT in 93. Pitts 2025: 54 matched pairs. Neither was randomised.'], 'f-s', 'start')
    return svg(h + 28, b)
