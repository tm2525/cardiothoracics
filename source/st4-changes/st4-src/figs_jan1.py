"""Drawings and charts for sections that had none (1 January 2027). Every number is in the section the drawing sits in."""
from figs import svg, T, box, arrow, line

L = 'start'


def _bar(x, y, span, v, vmax, cls, label, h=20, lo=None):
    """Bar from zero on a track, value printed beside it. lo draws a range from lo to v."""
    s = f'<rect x="{x}" y="{y}" width="{span}" height="{h}" rx="4" class="f-track"/>'
    a = span * (lo or 0) / vmax
    s += f'<rect x="{x + a:.1f}" y="{y}" width="{max(2, span * v / vmax - a):.1f}" height="{h}" rx="4" class="f-{cls}"/>'
    return s + T(x + span + 8, y + h / 2 + 5, label, 'f-n', L)


# ---------------------------------------------------------------- lung ultrasound (k30)
def k30_drain():
    """Where the needle goes, what D is, and the volume line 16 x D."""
    b = T(12, 22, 'Find the diaphragm first', 'f-h', L)
    b += '<path d="M60 40 L330 40 L330 236 Q200 176 60 262 Z" class="f-b0"/>'                       # fluid
    b += '<path d="M96 40 L330 40 L330 150 Q210 120 112 168 Q92 110 96 40 Z" class="f-b1"/>'           # lung
    b += '<path d="M60 262 Q200 176 330 236 L330 316 L60 316 Z" class="f-warn"/>'                     # below the diaphragm
    for y in (58, 118, 178, 238):
        b += f'<ellipse cx="42" cy="{y}" rx="11" ry="17" class="f-track" style="stroke:currentColor;stroke-opacity:.45"/>'
    b += '<line x1="4" y1="216" x2="92" y2="212" class="f-cut" style="stroke-width:4"/>'
    b += line(205, 140, 205, 205, 'f-cut') + T(213, 178, 'D', 'f-n', L)
    b += T(220, 90, 'Lung') + T(248, 184, 'Fluid', 'f-s', L) + T(195, 282, 'Liver or spleen, below the diaphragm', 'f-s')
    b += T(12, 340, ['Needle just above the lower rib, in the', 'deepest pocket, with the patient kept still'], 'f-s', L)
    x0, y0, w, h = 430, 290, 250, 220
    b += T(392, 22, 'Volume is about 16 × D', 'f-h', L) + T(392, 42, 'mL, after heart surgery', 'f-s', L)
    for v in (0, 200, 400, 600, 800):
        y = y0 - h * v / 800
        b += f'<line x1="{x0}" y1="{y}" x2="{x0 + w}" y2="{y}" class="f-l" style="opacity:.25;stroke-width:1"/>' + T(x0 - 7, y + 5, str(v), 'f-s', 'end')
    for d in (0, 10, 20, 30, 40, 50):
        b += T(x0 + w * d / 50, y0 + 20, str(d), 'f-s')
    b += T(x0 + w / 2, y0 + 40, 'D, widest gap in mm', 'f-s')
    b += f'<line x1="{x0}" y1="{y0}" x2="{x0 + w}" y2="{y0 - h}" class="f-l" style="stroke-width:3"/>'
    px, py = x0 + w * .6, y0 - h * .6
    b += f'<circle cx="{px}" cy="{py}" r="6" class="f-ok"/>' + T(px + 10, py + 20, '30 mm: 480 mL', 'f-n', L)
    b += T(392, 356, ['Drained there at about 500 mL or more, with', 'breathlessness and saturation of 92% or less'], 'f-s', L)
    return svg(386, b)


def k30_blines():
    """Which lung zones have B-lines in four conditions: two lungs, four zones each."""
    b = ''
    P = [('Heart failure', 'Both lungs, even', 'Smooth pleural line', [1] * 8, [], False),
         ('ARDS', 'Both lungs, patchy', 'Thick, broken line; spared areas', [1, 1, 0, 1, 0, 1, 1, 1], [1, 6], True),
         ('Pulmonary fibrosis', 'Both lungs', 'Long-standing', [1] * 8, [], False),
         ('One area only', 'Pneumonia, collapse, contusion,', 'infarct or tumour. Can be normal', [0, 0, 0, 1, 0, 0, 0, 0], [], False)]
    for i, (n, a, c, on, solid, broken) in enumerate(P):
        x = 6 + i * 179
        b += T(x + 86, 20, n, 'f-h')
        for side in (0, 1):
            lx = x + 8 + side * 82
            for z in range(4):
                k, zx, zy = side * 4 + z, lx + (z % 2) * 37, 34 + (z // 2) * 74
                b += f'<rect x="{zx}" y="{zy}" width="35" height="71" rx="6" class="f-{"b1" if on[k] else "track"}"/>'
                dash = ' stroke-dasharray="6 4"' if broken else ''
                b += f'<line x1="{zx + 4}" y1="{zy + 10}" x2="{zx + 31}" y2="{zy + 10}" class="f-l" style="stroke-width:{4 if broken else 2}"{dash}/>'
                if on[k]:
                    for q in (10, 18, 26):
                        b += f'<line x1="{zx + q}" y1="{zy + 13}" x2="{zx + q}" y2="{zy + 66}" class="f-l" style="stroke-width:2.5;opacity:.75"/>'
                if k in solid:
                    b += f'<ellipse cx="{zx + 17}" cy="{zy + 20}" rx="12" ry="8" class="f-warn"/>'
        b += T(x + 86, 204, [a, c], 'f-s')
    b += box(6, 240, 708, 40, ['Positive scan (2012 rule): 3 or more B-lines between two ribs, in 2 or more zones, on both sides'], 'b0', 'f-s')
    b += T(12, 302, 'Each box is one of the eight zones, four a side. Vertical lines: B-lines. Oval: small solid area.', 'f-s', L)
    return svg(312, b)


def k30_heart():
    """Ultrasound against chest film after heart surgery: paired bars from zero."""
    b = T(12, 22, 'Found after heart or lung surgery: ultrasound against film', 'f-h', L)
    y = 40
    for head, rows in [('Any lung complication, day 0 (Touw 2018, 177 patients)', [('Ultrasound', 90, '90%', 'ok'), ('Chest film', 61, '61%', 'b1')]),
                       ('Clinically important ones, days 0 to 3 (Touw 2018)', [('Ultrasound', 26 / .45, '26 of 45', 'ok'), ('Chest film', 17 / .45, '17 of 45', 'b1')]),
                       ('Pneumothorax after drain removal (Erbetta 2026, 60 patients)', [('Trainees, ultrasound', 18 / .19, '18 of 19', 'ok'), ('Chest film', 13 / .19, '13 of 19', 'b1')])]:
        b += T(12, y + 14, head, 'f-s', L)
        y += 24
        for n, v, t, c in rows:
            b += T(168, y + 15, n, 'f-s', 'end') + _bar(178, y, 430, v, 100, c, t)
            y += 25
        y += 12
    b += T(12, y + 12, ['No CT was used to check in Touw, and an expert scan counted as proof in Erbetta.', 'None of these studies shows that patients do better.'], 'f-s', L)
    return svg(y + 40, b)


def k30_lung():
    """Sensitivity of ultrasound for pneumothorax: trauma against after lung surgery."""
    b = T(12, 22, 'Pneumothoraces that ultrasound found (sensitivity)', 'f-h', L)
    y, x0, sp = 40, 250, 380
    rows = [('Trauma, lying flat', None), ('Cochrane 2020, 9 studies', (91, 85, 94), 'ok'), ('After lung surgery, against the film', None),
            ('Galetin 2021, 208 patients', (45, 36, 55), 'warn'), ('Goudie 2011', (21, 0, 0), 'warn'), ('Malik 2020', (59, 0, 0), 'warn'), ('Galetin 2019, gaps of 3 cm or more', (100, 0, 0), 'ok')]
    for r in rows:
        if r[1] is None:
            b += T(12, y + 18, r[0], 'f-n', L)
            y += 28
            continue
        v, lo, hi = r[1]
        b += T(x0 - 10, y + 15, r[0], 'f-s', 'end') + _bar(x0, y, sp, v, 100, r[2], f'{v}%')
        if lo:
            b += f'<line x1="{x0 + sp * lo / 100}" y1="{y + 10}" x2="{x0 + sp * hi / 100}" y2="{y + 10}" class="f-l" style="stroke-width:3"/>'
            for q in (lo, hi):
                b += line(x0 + sp * q / 100, y + 4, x0 + sp * q / 100, y + 16)
        y += 29
    b += T(12, y + 16, ['Line on a bar: 95% confidence interval, where the notes hold one. Specificity was 82 to 99%.', 'Small gaps are missed and large ones found. A normal scan does not rule out a pneumothorax here.'], 'f-s', L)
    return svg(y + 44, b)


def k30_diaphragm():
    """Sniff test traces, and the lowest normal movement by sex and side."""
    b = T(12, 22, 'The sniff, in M-mode', 'f-h', L)
    for y, n, t, d, c in [(40, 'Normal', 'moves towards the probe', -1, 'ok'), (176, 'Paralysed', 'moves away from it', 1, 'warn')]:
        b += f'<rect x="12" y="{y}" width="290" height="92" rx="8" class="f-b0"/>'
        m = y + (62 if d < 0 else 32)
        b += f'<path d="M22 {m} L110 {m} Q134 {m} 146 {m + d * 44} Q160 {m} 186 {m} L292 {m}" class="f-l" style="fill:none;stroke-width:4"/>'
        b += T(150, m + 20 if d < 0 else m - 12, 'sniff', 'f-s')
        b += T(157, y + 110, f'{n}: {t}', 'f-s') + T(20, y + 17, 'probe side', 'f-s', L)
    b += T(336, 22, 'Lowest normal movement, cm (Boussuges 2021)', 'f-h', L)
    y = 38
    for g, rows in [('Quiet breathing', [.9, .9, .9, .9]), ('Sniff', [1.3, 1.5, 1.5, 1.6]), ('Deep breath', [3.3, 3.2, 4.1, 4.2])]:
        b += T(336, y + 15, g, 'f-n', L)
        y += 22
        for n, v, c in zip(('Women, right', 'Women, left', 'Men, right', 'Men, left'), rows, ('ok', 'ok', 'b1', 'b1')):
            b += T(436, y + 13, n, 'f-s', 'end') + _bar(444, y, 220, v, 5, c, f'{v}', 15)
            y += 19
        y += 4
    b += T(336, y + 14, ['EXODUS calls under 2 cm abnormal on quiet breathing.', 'Compare both sides, breathing without the ventilator.'], 'f-s', L)
    return svg(y + 42, b)


# ---------------------------------------------------------------- coronary (c5)
def c5_p2y12():
    """Days off each P2Y12 inhibitor before CABG, on one day line."""
    x0, sp = 150, 540
    X = lambda d: x0 + sp * (d + 7) / 10
    b = T(12, 22, 'Stopping before CABG (ACC/AHA 2025, Table 8)', 'f-h', L)
    b += f'<rect x="{X(-1)}" y="40" width="{X(0) - X(-1)}" height="140" class="f-warn" style="opacity:.55"/>'
    for i, (n, d, t) in enumerate([('Prasugrel', 7, '7 days'), ('Clopidogrel', 5, '5 days'), ('Ticagrelor', 5, '3 to 5 days')]):
        y = 48 + i * 42
        b += T(x0 - 10, y + 20, n, 'f-n', 'end') + f'<rect x="{X(-d)}" y="{y}" width="{X(0) - X(-d)}" height="28" rx="5" class="f-b1"/>'
        if d == 5 and n[0] == 'T':
            b += f'<rect x="{X(-5)}" y="{y}" width="{X(-3) - X(-5)}" height="28" rx="5" class="f-b0"/>'
        b += T(X(-d) + 10, y + 19, t, 'f-n', L)
    b += f'<rect x="{X(1)}" y="48" width="{X(3) - X(1)}" height="112" rx="5" class="f-ok"/>' + T((X(1) + X(3)) / 2, 90, ['Restart', '24 to 72 h', 'when bleeding', 'risk allows'], 'f-s')
    b += line(X(0), 34, X(0), 186, 'f-cut') + T(X(0), 224, 'CABG', 'f-n')
    for d in range(-7, 4):
        b += line(X(d), 182, X(d), 188) + T(X(d), 204, str(d) if d <= 0 else f'+{d}', 'f-s')
    b += T(x0 - 10, 204, 'Day', 'f-s', 'end')
    b += box(12, 238, 696, 44, ['Urgent CABG: ideally at least 24 hours off (shaded day). Going before the full', 'interval may be reasonable.'], 'warn', 'f-s')
    return svg(292, b)


def c5_acs_surgeon():
    """Four situations, what the guideline asks of the surgeon, with class and level."""
    b = T(12, 22, 'Acute coronary syndrome: when the surgeon is needed', 'f-h', L)
    y = 36
    for s, d, c, k in [(['STEMI', 'PCI failed or not feasible,', 'large area at risk'], ['Emergency or urgent CABG'], '2a', 'b1'),
                       (['STEMI, culprit stented', 'Complex LAD or left main', 'disease remains'], ['Elective CABG for the rest', 'Best timing not known'], '2a', 'b1'),
                       (['NSTE-ACS', 'Multivessel disease'], ['Choose CABG or PCI by complexity and', 'comorbidity. Keep heparin going until then'], '1', 'ok'),
                       (['Cardiogenic shock'], ['Culprit revascularised by PCI or CABG,', 'however late. No routine balloon or ECMO'], '1', 'ok'),
                       (['Rupture, VSD or torn', 'papillary muscle'], ['Move to a cardiac surgical centre.', 'Surgery: mortality about 40%'], '1', 'ok')]:
        b += box(12, y, 220, 62, s, 'b0', 'f-s') + arrow(232, y + 31, 262, y + 31) + box(266, y, 352, 62, d, 'b0', 'f-s')
        b += f'<rect x="634" y="{y + 9}" width="74" height="44" rx="9" class="f-{k}"/>' + T(671, y + 36, f'Class {c}', 'f-n')
        y += 72
    b += T(12, y + 12, 'Class from ACC/AHA 2025. In the UK quote ESC 2023, which broadly agrees.', 'f-s', L)
    return svg(y + 24, b)


# ---------------------------------------------------------------- oesophageal perforation (t18)
def t18_before_transfer():
    """Delphi agreement for each step before transfer, with the 75% line."""
    x0, sp = 330, 290
    b = T(12, 22, 'Before transfer: what UK experts agreed (AUGIS 2026)', 'f-h', L)
    y = 42
    rows = [('1. CT with oral contrast first', 97, None, 'ok', '97%'), ('2. Nil by mouth, IV fluids', 100, None, 'ok', '100%'), ('3. IV antibiotics, antifungal and PPI', 100, 82, 'ok', '82 to 100%'),
            ('4. Chest drain, if it does not delay transfer', 77, None, 'ok', '77%'), ('Consider: CT with contrast after a plain CT', 64, None, 'warn', '64%')]
    for n, v, lo, c, t in rows:
        b += T(x0 - 10, y + 15, n, 'f-s', 'end') + _bar(x0, y, sp, v, 100, c, t, lo=lo)
        y += 31
    lx = x0 + sp * .75
    b += f'<line x1="{lx}" y1="36" x2="{lx}" y2="{y}" class="f-cut" stroke-dasharray="5 4"/>' + T(lx, y + 15, '75% needed', 'f-s')
    b += box(12, y + 28, 696, 42, ['Do not pass a nasogastric tube blind. Call the oesophageal centre early.'], 'warn', 'f-n')
    b += T(12, y + 90, 'Share of experts agreeing, not how well a step works: all the evidence was graded low quality.', 'f-s', L)
    return svg(y + 102, b)


# ---------------------------------------------------------------- pulmonary valve (c3)
def c3_pvr_steps():
    """Outflow tract from the front: open, valve seated, patch hood, and the anomalous LAD."""
    b = ''
    for i, (n, sub) in enumerate([('1. Open', ['Through the old patch,', 'clear of a crossing artery']), ('2. Seat the valve', ['Single continuous or', 'semi-continuous suture']), ('3. Close with a hood', ['Patch over the valve if', 'it needs room'])]):
        x = 6 + i * 240
        b += T(x + 112, 22, n, 'f-h')
        b += f'<path d="M{x + 74} 96 L{x + 74} 72 L{x + 20} 48 L{x + 28} 34 L{x + 112} 60 L{x + 196} 34 L{x + 204} 48 L{x + 150} 72 L{x + 150} 96 Q{x + 152} 150 {x + 206} 236 L{x + 24} 236 Q{x + 70} 150 {x + 74} 96 Z" class="f-b0"/>'
        b += f'<path d="M{x + 204} 128 Q{x + 150} 176 {x + 60} 214" class="f-l" style="stroke:#c0392b;stroke-width:5;fill:none"/>'
        if i < 2:
            b += f'<path d="M{x + 112} 78 Q{x + 136} 120 {x + 112} 166 Q{x + 88} 120 {x + 112} 78 Z" class="f-warn"/>'
        if i == 0:
            b += T(x + 112, 226, 'artery crossing', 'f-s')
        if i == 1:
            b += f'<ellipse cx="{x + 112}" cy="112" rx="34" ry="17" class="f-ok"/>'
            for a in ((0, -17), (-28, 9), (28, 9)):
                b += line(x + 112, 112, x + 112 + a[0], 112 + a[1])
        if i == 2:
            b += f'<path d="M{x + 112} 72 Q{x + 156} 116 {x + 112} 170 Q{x + 68} 116 {x + 112} 72 Z" class="f-ok" style="stroke-dasharray:4 3"/>'
        b += T(x + 112, 258, sub, 'f-s')
    b += T(12, 306, 'What kills: check before you open', 'f-h', L)
    for i, (h, t) in enumerate([('Stuck to the sternum', ['CT for the distance;', 'groins ready']), ('Coronary injury', ['2 of 7 early deaths', 'at the Brompton']), ('Air across a hole', ['Septal defect? Arrest', 'the heart first']), ('Ventricular arrhythmia', ['Treat the scar before', 'the valve covers it'])]):
        x = 8 + i * 177
        b += f'<rect x="{x}" y="318" width="170" height="76" rx="9" class="f-warn"/>' + T(x + 85, 340, h, 'f-n') + T(x + 85, 361, t, 'f-s')
    return svg(402, b)


# ---------------------------------------------------------------- perioperative (c10)
def c10_doac_urgent():
    """Patient on a DOAC who needs heart surgery: planned or urgent, and which drug."""
    b = box(250, 10, 220, 40, 'On a DOAC, needs surgery', 'b0', 'f-n')
    b += arrow(300, 50, 130, 78) + arrow(360, 50, 360, 78) + arrow(420, 50, 590, 78)
    for x, h, c, t in [(10, 'Planned', 'ok', ['EACTS 2024: 48 to 96 hours off,', 'by drug and renal function (I B)', 'SCA/STS 2026: at least 2 days if', 'no risk of a raised level; longer', 'for factor Xa inhibitors', 'No routine bridging']),
                       (245, 'Urgent, dabigatran', 'b1', ['1st: idarucizumab 5 g', 'Repeat at 12 to 24 hours', 'if the effect rebounds', '2nd: 4-factor PCC', '25 to 50 IU/kg', 'Dialysis if time allows']),
                       (480, 'Urgent, factor Xa inhibitor', 'warn', ['No andexanet before bypass:', 'heparin is needed', 'Already given? Plan the', 'anticoagulation as a team', '(EACTS 2024: class III C)'])]:
        b += f'<rect x="{x}" y="80" width="225" height="176" rx="10" class="f-{c}"/>' + T(x + 112, 104, h, 'f-n') + T(x + 112, 130, t, 'f-s')
    b += box(10, 272, 695, 40, ['Restart: a team decision, weighing bleeding against clotting. EACTS 2024 says day 2 to 3 should be considered'], 'b0', 'f-s')
    return svg(322, b)


def c10_flying():
    """When each group may fly, on a week line."""
    x0, sp, wk = 190, 480, 8
    X = lambda d: x0 + sp * d / (7 * wk)
    b = T(12, 22, 'Flying as a passenger after surgery', 'f-h', L)
    y = 42
    for n, a, c, w in [(['Heart, chest or', 'aortic surgery'], 10, 14, 'Usually fit'), (['Infarct, no surgery,', 'uncomplicated'], 7, 10, 'Usually fit')]:
        b += T(x0 - 12, y + 14, n, 'f-s', 'end')
        b += f'<rect x="{x0}" y="{y}" width="{X(a) - x0}" height="32" rx="4" class="f-warn"/><rect x="{X(a)}" y="{y}" width="{X(c) - X(a)}" height="32" class="f-b1"/><rect x="{X(c)}" y="{y}" width="{x0 + sp - X(c)}" height="32" rx="4" class="f-ok"/>'
        b += T((x0 + X(a)) / 2, y + 21, 'wait', 'f-s')
        b += T(X(c) + 12, y + 21, f'Day {a} to {c}: {w.lower()} if stable', 'f-s', L)
        y += 44
    b += line(X(42), 38, X(42), 74, 'f-cut') + T(X(42) + 6, 63, 'generally free', 'f-s', L)
    for k in range(wk + 1):
        b += line(X(7 * k), y, X(7 * k), y + 6) + T(X(7 * k), y + 22, str(k), 'f-s')
    b += T(x0 - 12, y + 22, 'Weeks', 'f-s', 'end')
    y += 36
    b += box(12, y, 696, 46, ['Pneumothorax: different rule. No flight until the film shows full resolution,', 'then 7 more days (BTS 2023)'], 'warn', 'f-s')
    for i, t in enumerate([['Must go earlier?', 'Call the airline: medical form'], ['Resting saturation under 92%?', 'Ask for in-flight oxygen'], ['Professional pilot?', 'Earliest 6 months, after assessment']]):
        b += box(12 + i * 234, y + 56, 228, 50, t, 'b0', 'f-s')
    return svg(y + 116, b)


# ---------------------------------------------------------------- thoracic after surgery (t17, t18)
def t17_blood_rct():
    """Early blood pleurodesis trial: median drain days, and drains out by day 7."""
    b = ''
    for x, h, vmax, rows in [(0, 'Median days with the drain', 6, [('Blood', 3.4, '3.4', 'ok'), ('Standard', 5.0, '5.0', 'b1')]), (365, 'Drain out by day 7', 100, [('Blood', 74, '74%', 'ok'), ('Standard', 62, '62%', 'b1')])]:
        b += T(x + 12, 22, h, 'f-h', L)
        for i, (n, v, t, c) in enumerate(rows):
            b += T(x + 84, 55 + i * 34, n, 'f-s', 'end') + _bar(x + 92, 38 + i * 34, 205, v, vmax, c, t, 24)
    b += T(12, 128, ['268 patients with a leak over 40 mL/min on day 1 after VATS. Drain time: p = 0.007; hazard ratio for', 'removal 1.49 (1.11 to 2.01). The abstract gives no infection figures, so do not quote it for safety.'], 'f-s', L)
    return svg(156, b)


def t17_pain_prospect():
    """First-choice block by operation, three PROSPECT documents side by side."""
    b = T(12, 22, 'Which block first? PROSPECT, by operation', 'f-h', L)
    for i, (h, f, n) in enumerate([('VATS', ['Paravertebral block'], ['']), ('Open thoracotomy', ['Epidural', 'or paravertebral block'], ['If neither: erector spinae,', 'rhomboid intercostal or', 'intercostal block']), ('Oesophagectomy', ['Continuous', 'thoracic epidural'], ['Other blocks: promising,', 'not yet recommended'])]):
        x = 10 + i * 236
        b += f'<rect x="{x}" y="36" width="228" height="164" rx="10" class="f-b0"/>' + T(x + 114, 60, h, 'f-n')
        b += box(x + 14, 74, 200, 54, f, 'ok', 'f-n')
        if n[0]:
            b += T(x + 114, 152, n, 'f-s')
    b += box(10, 210, 700, 40, ['With paracetamol and an NSAID or COX-2 inhibitor for everyone having a thoracotomy'], 'b1', 'f-s')
    return svg(260, b)


# ---------------------------------------------------------------- robotic programme (c20)
def c20_robot():
    """Volumes needed before starting, and conversion and death for the two coronary operations."""
    b = T(12, 22, 'Before the first robotic case (EACTS 2026)', 'f-h', L)
    for i, (h, t) in enumerate([('The unit', ['500 heart operations', 'a year for 3 years', 'Mitral: 100 a year']), ('The surgeon', ['Mitral: 75 repairs done', 'MIDCAB: 300 CABG,', '50 of them off-pump']), ('Training', ['20 runs of each module,', 'scoring 90% or more', '3-month fellowship']), ('First cases', ['Dry runs, then proctored', 'One case a day', 'BMI < 30, age < 70'])]):
        x = 8 + i * 178
        b += f'<rect x="{x}" y="36" width="164" height="112" rx="10" class="f-{"ok" if i == 3 else "b1"}"/>' + T(x + 82, 60, h, 'f-n') + T(x + 82, 86, t, 'f-s')
        if i < 3:
            b += arrow(x + 164, 92, x + 177, 92)
    b += T(12, 180, 'Results the document quotes', 'f-h', L)
    y = 194
    for n, rows in [('Robot-assisted MIDCAB', [('Converted', 6.6, 'b1'), ('Died', .4, 'warn')]), ('Totally endoscopic CABG', [('Converted', 10.3, 'b1'), ('Died', 1.3, 'warn')])]:
        b += T(190, y + 26, n, 'f-s', 'end')
        for m, v, c in rows:
            b += T(270, y + 14, m, 'f-s', 'end') + _bar(280, y, 340, v, 12, c, f'{v}%', 18)
            y += 22
        y += 10
    return svg(y + 2, b)
