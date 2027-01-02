"""Drawings for the sections added on 1 and 2 January 2027 that had none. Own drawings, not to scale.
Each states only what its own section says; the section links the sources. Narrow (440), so they read on a phone."""
from math import log, log10, sin, cos, pi

from figs import svg, T, box, arrow, line
from figs_trialbars import narrow, CMP

L = 'start'
RED, BLU, YEL, GRN = '#c0392b', '#3b74b8', '#c9a227', '#2e8b57'


def H(s, y=22, x=12):
    return T(x, y, s, 'f-h', L)


def S(x, y, s, a=L):
    return T(x, y, s, 'f-s', a)


def P(d, c='var(--ink)', w=2, fill='none', o=1, dash=''):
    return f'<path d="{d}" style="fill:{fill};stroke:{c};stroke-width:{w};opacity:{o};stroke-linejoin:round;stroke-linecap:round{";stroke-dasharray:" + dash if dash else ""}"/>'


def C(x, y, r, c='var(--ink)', w=2, fill='none', o=1, ry=None):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" style="fill:{fill};stroke:{c};stroke-width:{w};opacity:{o}"/>'


def R(x, y, w, h, cls='b0', rx=6, st=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" class="f-{cls}"{f" style={chr(34)}{st}{chr(34)}" if st else ""}/>'


def num(x, y, n):
    return C(x, y, 10, 'var(--sec)', 1.4, 'var(--tint)') + T(x, y + 5, str(n), 'f-n')


def curve(f, a, b, X, Y, n=60):
    return 'M' + ' L'.join(f'{X(a + (b - a) * i / n):.1f} {Y(f(a + (b - a) * i / n)):.1f}' for i in range(n + 1))


def hb(title, rows, vmax, unit='%', foot=(), lab=None):
    """Plain horizontal bars: (label, value, cls, note). Label above the bar."""
    b, y = H(title), 36
    for r in rows:
        w = 330 * r[1] / vmax
        b += T(12, y + 13, r[0], '', L) + (S(428, y + 13, r[3], 'end') if len(r) > 3 else '')
        b += R(12, y + 20, max(2, w), 16, r[2], 3, CMP if r[2] == 'b0' else '') + T(round(12 + max(2, w) + 8, 1), y + 33, f'{r[1]:g}{unit}', 'f-n', L)
        y += 48
    for f in foot:
        b += S(12, y + 14, f)
        y += 17
    return narrow(y + 8, b)


# ---------- bypass and heart protection ----------
def n2_mvo2():
    """Oxygen use of the heart in five states."""
    return hb('Oxygen used by the heart (piglet hearts)', [('Working', 6.7, 'warn'), ('Beating but empty', 3.2, 'b1', 'emptying halves it'), ('Fibrillating', 3.7, 'b1', 'not rest'), ('Stopped, warm', 1.3, 'ok', 'arrest does most of the work'), ('Stopped, 15 °C', 0.3, 'ok', 'cold adds a little')], 6.7, '', ('Units: mL of oxygen per minute per 100 g of muscle.',))


def n2_prime():
    """Worked sum: dilution by the prime."""
    k = 330 / 4650
    b = H('Same red cells, more water: the 50 kg woman')
    for y, lab, tot, hct in ((40, 'Before bypass: 3,250 mL of blood', 3250, '0.33'), (116, 'On bypass: 3,250 + 1,400 mL of prime', 4650, '0.23')):
        b += T(12, y + 12, lab, '', L)
        b += R(12, y + 20, tot * k, 34, 'b0', 4) + R(12, y + 20, 1072 * k, 34, 'warn', 4)
        if tot > 4000:
            b += R(12 + 3250 * k, y + 20, 1400 * k, 34, 'b1', 4) + T(12 + 3950 * k, y + 42, 'prime', 'f-s')
        b += T(12 + 536 * k, y + 42, 'red cells', 'f-s') + T(12 + tot * k + 10, y + 43, hct, 'f-big', L) if tot < 4000 else T(12 + 536 * k, y + 42, 'red cells', 'f-s') + T(428, y + 43, hct, 'f-big', 'end')
    b += S(12, 198, ['3,250 × 0.33 ÷ 4,650 = 0.23, and that is before any cardioplegia.', 'A lowest haematocrit under about 24% goes with later kidney failure.'])
    return narrow(224, b)


def n2_bypass_body():
    """What bypass does, organ by organ."""
    b = H('What bypass does, organ by organ')
    b += C(220, 82, 26, 'var(--line)', 2, 'var(--panel)', 1, 32)
    b += P('M206 112 L206 126 Q166 130 158 160 L160 330 Q162 366 190 372 L250 372 Q278 366 280 330 L282 160 Q274 130 234 126 L234 112 Z', 'var(--line)', 2, 'var(--panel)')
    b += C(220, 78, 17, YEL, 2, 'none', 1, 15)
    b += P('M210 152 Q186 156 180 206 Q182 222 208 214 Z', BLU, 2) + P('M230 152 Q254 156 260 206 Q258 222 232 214 Z', BLU, 2)
    b += P('M212 190 Q232 176 238 200 Q232 224 220 226 Q206 214 212 190 Z', RED, 2, 'var(--warnbg)')
    b += C(188, 272, 9, RED, 2, 'none', 1, 15) + C(252, 272, 9, RED, 2, 'none', 1, 15)
    b += P('M200 306 q10 -12 20 0 q10 12 20 0 M200 322 q10 -12 20 0 q10 12 20 0 M200 338 q10 -12 20 0 q10 12 20 0', YEL, 3)
    I = [(12, 52, 'Brain', ['Emboli. Too low a', 'pressure: delirium.'], 203, 80), (12, 142, 'Lungs', ['Capillary leak:', 'wet, stiff lungs', 'for about a day.'], 182, 190), (12, 250, 'Kidneys', ['First to suffer.', 'Keep oxygen delivery', 'above 272 mL/min/m².'], 179, 272),
         (306, 52, 'Hormones', ['Cortisol and', 'adrenaline rise.', 'Glucose climbs.'], None, 0), (306, 160, 'Blood', ['Diluted and cooled.', 'Cells break; free', 'haemoglobin makes', 'vessels constrict.'], 240, 200), (306, 290, 'Gut', ['Injury markers rise', 'with haemolysis.'], 241, 322)]
    for x, y, h, t, tx, ty in I:
        b += T(x, y, h, 'f-n', L) + S(x, y + 16, t)
        if tx:
            b += line(x + (126 if x < 100 else -6), y + 12, tx, ty, 'f-dash')
    b += S(12, 396, ['Five causes: blood meets plastic and air, flow without a pulse,', 'dilution, cooling, and blood coming back to starved organs.'])
    return narrow(424, b)


def n2_reperfusion():
    """Ischaemia, reperfusion, the mitochondrial pore and the four results."""
    b = H('Two hits: no blood, then blood coming back')
    b += box(12, 38, 190, 44, ['Hit 1: ischaemia', 'the cell starves'], 'b0') + arrow(204, 60, 234, 60) + box(238, 38, 190, 44, ['Hit 2: flow returns', 'saves it, and harms it'], 'warn')
    for i, t in enumerate((['Oxygen', 'radicals'], ['Calcium', 'overload'], ['Acid corrected', 'too fast'])):
        b += box(12 + i * 144, 108, 128, 44, t, 'b1') + arrow(76 + i * 144, 153, 196 + i * 24, 184)
    b += line(333, 84, 333, 96) + line(76, 96, 364, 96) + ''.join(arrow(76 + i * 144, 96, 76 + i * 144, 107) for i in range(3))
    b += box(90, 186, 260, 44, ['A pore opens in the mitochondrion:', 'charge is lost and the cell dies'], 'warn')
    b += T(12, 258, 'What you see', 'f-h', L)
    for i, (h, t) in enumerate((('Arrhythmia', 'usually brief'), ('Stunning', 'weak but alive: recovers'), ('No reflow', 'small vessels stay shut'), ('Lethal injury', 'dies after flow returns'))):
        y = 268 + i * 30
        b += R(12, y, 416, 25, 'ok' if i < 2 else 'warn', 5) + T(22, y + 17, h, 'f-n', L) + T(160, y + 17, t, '', L)
    return narrow(394, b)


def n2_cs_tear():
    """Back of the heart: patch over a torn coronary sinus."""
    b = H('Torn coronary sinus: roof it, do not stitch it')
    b += P('M120 60 Q60 90 70 150 Q80 260 200 300 Q330 262 338 150 Q344 84 282 58 Q200 36 120 60 Z', 'var(--ink)', 1.6, 'var(--warnbg)')
    b += S(200, 84, 'Left atrium, from behind', 'middle')
    b += P('M92 168 Q190 196 300 142 Q322 130 330 118', BLU, 17, 'none', .55) + P('M98 192 Q190 220 306 166', RED, 5) + S(200, 246, 'Circumflex: keep off it', 'middle')
    b += P('M196 170 l10 8 l-7 6 l12 5', 'var(--ink)', 2.5)
    b += P('M160 150 Q206 140 250 148 Q264 168 248 190 Q206 204 162 196 Q148 172 160 150 Z', GRN, 2.5, 'var(--okbg)', .75, '5 4')
    b += line(250, 156, 352, 200, 'f-dash') + S(346, 216, ['Pericardial', 'patch, sewn', 'all round to', 'healthy', 'epicardium'])
    b += S(346, 104, ['Coronary', 'sinus'])
    b += S(12, 326, ['Stop retrograde. Keep the heart empty on bypass. Small tears: fine', 'sutures in epicardium. Ragged tears: the patch. Then do not lift the', 'heart again. Prevent it: delivery pressure under about 40 mmHg.'])
    return narrow(370, b)


def n2_arrest_stroke():
    """Stroke against time in deep arrest."""
    return hb('Stroke rises with minutes of deep arrest', [('7 to 29 minutes', 4, 'ok'), ('30 to 44 minutes', 7.5, 'b1'), ('45 to 59 minutes', 10.7, 'warn'), ('60 to 120 minutes', 14.6, 'warn', 'deaths climb after 65 min')], 14.6, '%', ('656 adults operated on from 1979 to 1991, without brain perfusion.', 'Say the time aloud at 20 minutes, then every 5.'))


def n2_myxoma():
    """Myxoma excision with a rim of septum, and the patch."""
    b = H('Left atrial myxoma: take the base as well')
    for i, h in enumerate(('Cut', 'Patch')):
        x = 12 + i * 216
        b += R(x, 36, 200, 196, 'b0', 10)
        b += T(x + 42, 56, 'Right', 'f-s') + T(x + 42, 71, 'atrium', 'f-s') + T(x + 156, 56, 'Left atrium', 'f-s')
        b += line(x + 84, 38, x + 84, 104) + line(x + 84, 164, x + 84, 230) + T(x + 78, 222, 'septum', 'f-s', 'end')
        if i == 0:
            b += line(x + 84, 104, x + 84, 164)
            b += P(f'M{x + 86} 122 Q{x + 104} 92 {x + 140} 96 Q{x + 182} 104 {x + 176} 140 Q{x + 168} 178 {x + 128} 172 Q{x + 102} 166 {x + 86} 146 Z', RED, 2, 'var(--warnbg)') + T(x + 138, 139, 'tumour', 'f-n')
            b += P(f'M{x + 68} 104 L{x + 96} 104 M{x + 68} 164 L{x + 96} 164', RED, 2.5) + P(f'M{x + 74} 104 L{x + 74} 164', RED, 2, 'none', 1, '5 4')
        else:
            b += P(f'M{x + 84} 100 Q{x + 76} 134 {x + 84} 168', GRN, 7)
            b += T(x + 96, 138, 'patch', 'f-n', L)
    b += S(12, 254, ['One piece, with its base and a full-thickness rim of septum. No handling', 'before the clamp is on. Bag and separate sucker. Look in all four', 'chambers, then test the mitral valve. Echo afterwards, for years.'])
    return narrow(298, b)


def n2_tah_fit():
    """Chest depth at T10 for the artificial heart."""
    b = H('Will it fit? Measure at T10')
    b += C(220, 138, 190, 'var(--ink)', 2, 'var(--panel)', 1, 92)
    b += R(192, 196, 56, 30, 'b0', 10) + T(220, 216, 'T10', 'f-n') + R(186, 50, 68, 12, 'b0', 5) + S(178, 72, 'sternum', 'end')
    b += C(96, 146, 48, BLU, 1.5, 'none', .7, 50) + C(352, 146, 48, BLU, 1.5, 'none', .7, 50) + S(100, 144, 'lung', 'middle') + S(340, 144, 'lung', 'middle')
    b += f'<line x1="220" y1="64" x2="220" y2="195" class="f-l" marker-end="url(#ah)" marker-start="url(#ah)"/>' + T(230, 128, ['about', '10 cm or', 'more'], 'f-n', L)
    b += S(12, 254, ['CT, from the front of the spine to the back of the sternum.', 'About 10 cm is the usual limit for the 70 mL device.'])
    return narrow(280, b)


# ---------- critical care ----------
def n2_pick_drug():
    """Choosing by what you see."""
    b = H('Low pressure after heart surgery: what do you see?')
    R4 = [('Dry and warm', 'low filling, wide open', ['Fluid, then noradrenaline,', 'then vasopressin'], 'b1'), ('Weak left side', 'pressure fair', ['Dobutamine or milrinone'], 'ok'), ('Weak left side', 'pressure poor', ['Adrenaline, or add', 'noradrenaline'], 'ok'), ('Weak right side', 'big right ventricle', ['Vasopressin or noradrenaline,', 'then milrinone and nitric oxide'], 'b1')]
    for i, (h, s, d, c) in enumerate(R4):
        y = 38 + i * 58
        b += R(12, y, 166, 48, 'b0') + T(22, y + 20, h, 'f-n', L) + S(22, y + 37, s) + arrow(180, y + 24, 206, y + 24) + box(210, y, 218, 48, d, c)
    b += R(12, 274, 416, 62, 'warn') + T(22, 294, 'Two drugs rising and lactate not clearing?', 'f-n', L) + S(22, 312, ['Stop adding drugs. Echo for tamponade, graft or valve', 'trouble. Call for mechanical support early.'])
    return narrow(344, b)


def n2_sternum_heal():
    """Bone healing on CT after sternotomy."""
    return hb('Sternum healed on CT', [('At 3 months', 0, 'warn', 'none looked healed'), ('At 6 months', 50, 'b1', 'about half'), ('By about 17 months', 65.9, 'ok', 'a different group')], 100, '%', ('The wires hold the chest while the patient starts to cough, lift and drive.', 'A gap on an early CT without symptoms is expected.'))


def n2_brain_types():
    """Hospital deaths by type of brain injury after CABG."""
    return hb('Hospital deaths after coronary surgery', [('Type 1: stroke, coma', 21, 'warn', '3.1% of patients'), ('Type 2: loss of intellect, or seizures', 10, 'b1', '3.0% of patients'), ('Neither', 2, 'ok')], 25, '%', ('2,108 patients.',))


def n2_shock4():
    """Four kinds of shock as filling, output and resistance."""
    b = H('Four kinds of shock')
    b += S(206, 46, 'Filling', 'middle') + S(292, 46, 'Output', 'middle') + S(384, 46, 'Resistance', 'middle')
    rows = [('Empty', 'bleeding', -1, -1, 1), ('Pump', 'infarct, valve', 1, -1, 1), ('Blocked', 'tamponade, clot, tension', 1, -1, 0), ('Wide open', 'sepsis, after bypass', 0, 1, -1)]
    for i, (h, s, *v) in enumerate(rows):
        y = 56 + i * 60
        b += R(12, y, 416, 52, 'b0') + T(22, y + 22, h, 'f-n', L) + S(22, y + 40, s)
        for x, q in zip((206, 292, 384), v):
            if q:
                b += P(f'M{x} {y + (38 if q > 0 else 14)} L{x} {y + (14 if q > 0 else 38)} M{x - 9} {y + (23 if q > 0 else 29)} L{x} {y + (14 if q > 0 else 38)} L{x + 9} {y + (23 if q > 0 else 29)}', RED if q > 0 else BLU, 4)
            else:
                b += T(x, y + 31, 'varies', 'f-s')
    b += S(12, 312, ['Blocked: the high filling is on the right side. Wide open: output is often', 'high. SVR = (MAP − CVP) ÷ output × 80. Normal 800 to 1,200.'])
    return narrow(338, b)


def n2_repair_clock():
    """Heart muscle after infarction, and a skin wound, on one clock."""
    b = H('What the tissue looks like, and when')
    X = lambda d: 12 + 416 * log10(d / .1) / log10(365 / .1)
    for n, (ttl, seg) in enumerate((('Dying heart muscle', ((.1, .6, 'Nothing', 'to see', 'b0'), (.6, 3, 'White', 'cells', 'b1'), (3, 7, 'Soft,', 'tears', 'warn'), (7, 49, 'Repair', '', 'b1'), (49, 365, 'Scar', '', 'ok'))), ('Wound', ((.1, 1, 'Clot', '', 'b0'), (1, 4, 'Clean-', 'up', 'b1'), (4, 21, 'New', 'tissue', 'b1'), (21, 365, 'Remodelling', '', 'ok'))))):
        y = 40 + n * 84
        b += T(12, y + 12, ttl, 'f-n', L)
        for a, c, t, t2, k in seg:
            b += R(X(a), y + 20, X(c) - X(a) - 2, 40, k, 4) + T((X(a) + X(c)) / 2 - 1, y + (37 if t2 else 45), [t, t2] if t2 else t, 'f-s')
    for d, t in ((1, 'day 1'), (3, '3'), (7, '7'), (21, '3 wk'), (56, '8 wk'), (365, 'a year')):
        b += line(X(d), 190, X(d), 196, 'f-grid') + S(X(d), 210, t, 'end' if d == 365 else 'middle')
    b += S(12, 234, 'Log scale. A healed wound has at most about 80% of old strength.')
    return narrow(244, b)


def n2_taco_trali():
    """Overload and lung injury after transfusion."""
    b = H('Breathless after blood: two causes, opposite treatment')
    for i, (h, c, t) in enumerate((('TACO: overload', 'b1', ['Up to 12 hours after', 'Raised neck veins', 'High pressure', 'Positive balance', 'BNP over 1.5 times', 'the level before']), ('TRALI: lung injury', 'warn', ['Within 6 hours', 'Low oxygen', 'New shadows, both lungs', 'No left atrial pressure', 'as the main cause', 'BNP under 300 fits']))):
        x = 12 + i * 212
        b += R(x, 36, 204, 196, 'b0', 10) + T(x + 102, 56, h, 'f-n')
        for s in (-1, 1):
            cx = x + 102 + s * 30
            b += P(f'M{cx - s * 20} 70 Q{cx + s * 18} 66 {cx + s * 20} 112 Q{cx} 120 {cx - s * 18} 112 Z', BLU, 1.5, 'var(--tint)' if i == 0 else 'var(--warnbg)')
        b += S(x + 12, 142, t)
        b += box(x, 240, 204, 44, [('Remove fluid'), ('Support the lungs;')][i:i + 1] + ([] if i == 0 else ['diuretics do not treat it']), 'ok')
    b += S(12, 306, ['First: stop the blood, check the patient and the bag, give oxygen,', 'call for help, tell the blood bank.'])
    return narrow(332, b)


# ---------- physiology ----------
def n2_ecc():
    """Calcium in one heart muscle cell."""
    b = H('One beat inside the cell: follow the calcium')
    b += R(12, 46, 416, 236, 'b0', 14) + S(300, 36, 'outside the cell', 'middle')
    b += R(70, 38, 54, 18, 'b1', 5) + S(132, 42, '')
    b += f'<line x1="97" y1="30" x2="97" y2="92" class="f-l" marker-end="url(#ah)" style="stroke:{RED};stroke-width:3"/>'
    b += num(54, 88, 1) + S(112, 84, ['L-type channel: a', 'little comes in'])
    b += R(34, 118, 126, 62, 'b1', 10) + T(97, 140, 'Calcium store', 'f-n') + T(97, 158, '(reticulum)', 'f-s')
    b += num(54, 196, 2) + P('M110 180 L150 222', RED, 5) + S(66, 214, '')
    b += S(12 + 12, 230, ['Much larger release', 'from the store'])
    b += R(196, 206, 214, 14, 'ok', 4) + R(218, 228, 170, 14, 'warn', 4) + S(303, 200, 'thin filament, troponin C', 'middle') + S(303, 258, 'myosin pulls', 'middle')
    b += num(180, 196, 3) + S(196, 274, 'Calcium on troponin C: squeeze')
    b += f'<path d="M300 184 Q270 140 164 146" class="f-l" style="stroke:{GRN};stroke-width:3" marker-end="url(#ah)"/>' + num(240, 138, 4) + S(256, 136, ['Pumped back (SERCA).', 'This costs energy.'])
    b += f'<path d="M396 190 L396 36" class="f-l" style="stroke:{GRN};stroke-width:3" marker-end="url(#ah)"/>' + S(386, 72, 'Out, swapped for sodium', 'end')
    b += S(12, 304, ['Relaxing needs energy, so ischaemia harms relaxation first: a stiff heart', 'with a good ejection fraction can still be short of blood.'])
    return narrow(330, b)


def n2_hakki():
    """Hakki formula as curves: valve area from output and gradient."""
    X, Y = lambda o: 50 + (o - 2) / 6 * 360, lambda a: 250 - a / 2 * 200
    b = H('Hakki shortcut: area = output ÷ √gradient')
    b += R(50, Y(1), 360, 250 - Y(1), 'warn', 0, 'stroke:none;opacity:.6') + S(404, 242, 'severe: 1.0 cm² or less', 'end')
    for a in (0, .5, 1, 1.5, 2):
        b += line(50, Y(a), 410, Y(a), 'f-grid') + S(42, Y(a) + 4, f'{a:g}', 'end')
    for o in range(2, 9):
        b += S(X(o), 268, str(o), 'middle')
    for g, c in ((16, GRN), (40, BLU), (64, RED)):
        o1 = min(8, 2 * g ** .5)
        b += P(f'M{X(2):.1f} {Y(2 / g ** .5):.1f} L{X(o1):.1f} {Y(o1 / g ** .5):.1f}', c, 3)
    b += T(330, 58, '16 mmHg', 'f-n', L) + T(366, Y(8 / 40 ** .5) + 28, '40', 'f-n', L) + T(366, Y(.94) + 20, '64', 'f-n', L)
    b += C(X(4), Y(.5), 6, RED, 2, 'var(--bg)') + S(X(4) + 10, Y(.5) + 20, '4 L/min, 64 mmHg: 0.5 cm²')
    b += S(50, 44, 'Valve area, cm²') + S(230, 286, 'Cardiac output, L/min', 'middle')
    b += S(12, 308, ['Same gradient, lower output: a tighter valve. Misleading at low flow or', 'with a very fast or slow heart.'])
    return narrow(334, b)


def n2_murmurs():
    """Shape and timing of six murmurs."""
    b = H('Murmurs as shapes')
    x1, x2, x3 = 118, 250, 392
    b += S(x1, 42, 'S1', 'middle') + S(x2, 42, 'S2', 'middle') + S(x3, 42, 'S1', 'middle') + S(184, 42, 'squeeze', 'middle') + S(320, 42, 'fill', 'middle')
    M = [('Aortic', 'stenosis', 'd', 'Peaks late when severe. S2 soft.'), ('Mitral', 'regurgitation', 's', 'All of systole, broad at the apex.'), ('Obstructive', 'cardiomyopathy', 'd2', 'Louder standing, softer squatting.'), ('Aortic', 'regurgitation', 'e', 'Early, fading. Lean forward, breathe out.'), ('Mitral', 'stenosis', 'm', 'Snap then rumble. Early snap: tight.'), ('Tricuspid', 'regurgitation', 's', 'Louder on breathing in. Big neck V waves.')]
    for i, (a, a2, k, t) in enumerate(M):
        y = 82 + i * 70
        b += T(12, y - 6, a, 'f-n', L) + S(12, y + 10, a2) + line(x1 - 8, y, 420, y, 'f-grid')
        b += P(f'M{x1} {y - 17} V{y + 17}', 'var(--ink)', 5) + P(f'M{x3} {y - 17} V{y + 17}', 'var(--ink)', 5)
        b += P(f'M{x2} {y - (7 if k == "d" else 15)} V{y + (7 if k == "d" else 15)}', 'var(--ink)', 4)
        if k in ('d', 'd2'):
            p = .68 if k == 'd' else .5
            m = x1 + 14 + (x2 - x1 - 26) * p
            b += P(f'M{x1 + 14} {y} L{m} {y - 16} L{x2 - 10} {y} L{m} {y + 16} Z', RED, 1.5, 'var(--warnbg)')
        if k == 's':
            b += P(f'M{x1 + 5} {y - 9} H{x2 - 4} V{y + 9} H{x1 + 5} Z', RED, 1.5, 'var(--warnbg)')
        if k == 'e':
            b += P(f'M{x2 + 5} {y - 15} L{x2 + 96} {y} L{x2 + 5} {y + 15} Z', RED, 1.5, 'var(--warnbg)')
        if k == 'm':
            b += P(f'M{x2 + 26} {y - 14} V{y + 14}', YEL, 3) + P(f'M{x2 + 32} {y - 12} Q{x2 + 62} {y - 4} {x2 + 100} {y - 6} L{x3 - 5} {y - 14} V{y + 14} L{x2 + 100} {y + 6} Q{x2 + 62} {y + 4} {x2 + 32} {y + 12} Z', RED, 1.5, 'var(--warnbg)')
        b += S(x1 - 4, y + 34, t)
    return narrow(478, b)


def n2_west():
    """Zones of the upright lung."""
    b = H('Zones of the upright lung')
    b += P('M120 44 Q60 60 44 180 Q36 262 46 292 Q96 270 150 288 L150 70 Q146 46 120 44 Z', BLU, 2, 'var(--tint)')
    b += line(46, 124, 150, 124, 'f-dash') + line(38, 206, 150, 206, 'f-dash')
    Z = [(66, '1', 'Top', 'Air > artery > vein', 'Little flow. Air wins.', 'V/Q above 1'), (148, '2', 'Middle', 'Artery > air > vein', 'Flow depends on artery against air.', ''), (230, '3', 'Bottom', 'Artery > vein > air', 'Most flow. A wedge pressure is true only here.', 'V/Q below 1')]
    for y, n, h, p, t, v in Z:
        b += T(104, y + 30, n, 'f-big') + T(170, y + 8, f'{h}: {p}', 'f-n', L) + S(170, y + 26, t) + (S(170, y + 43, v) if v else '')
    b += S(12, 316, 'V/Q: air reaching the lung against blood reaching it. Whole lung about 0.8.')
    return narrow(326, b)


def n2_odc():
    """Oxygen dissociation curve with shifts."""
    sev = lambda p: 100 / (23400 / ((p * 7.5) ** 3 + 150 * p * 7.5) + 1) if p > 0 else 0
    X, Y = lambda p: 50 + p / 18 * 360, lambda s: 270 - s * 2.1
    b = H('Oxygen and haemoglobin')
    for s in (0, 25, 50, 75, 100):
        b += line(50, Y(s), 410, Y(s), 'f-grid') + S(44, Y(s) + 4, str(s), 'end')
    for p in (0, 4, 8, 12, 16):
        b += S(X(p), 288, str(p), 'middle')
    b += P(curve(lambda p: sev(p * 1.28), 0, 18, X, Y), BLU, 2, 'none', 1, '6 4') + P(curve(lambda p: sev(p * .78), 0, 18, X, Y), RED, 2, 'none', 1, '6 4') + P(curve(sev, 0, 18, X, Y), 'var(--ink)', 3.2)
    b += line(X(8), Y(0), X(8), Y(sev(8)), 'f-dash') + S(X(8) + 6, 262, '8 kPa: below here it falls fast')
    b += C(X(5.3), Y(75), 5, 'var(--ink)', 2, 'var(--bg)') + S(X(8.4), Y(75) + 5, 'Mixed venous blood: about 75%') + line(X(5.3) + 6, Y(75), X(8.3), Y(75), 'f-dash')
    b += T(62, Y(88), ['Left: holds on', 'cold, alkali'], 'f-s', L) + T(X(8.4), Y(56), ['Right: lets go', 'warm, acid, high CO₂,', 'more 2,3-DPG'], 'f-s', L)
    b += S(50, 44, 'Saturation, %') + S(230, 306, 'Oxygen pressure, kPa', 'middle')
    b += S(12, 328, ['Above about 17 kPa, 100% tells you nothing more. Half the haemoglobin', 'carries half the oxygen, and the oximeter still reads normal.'])
    return narrow(354, b)


def n2_closing():
    """Closing capacity against resting lung volume by age."""
    X, Y = lambda a: 50 + (a - 20) / 60 * 360, lambda v: 240 - v * 170
    b = H('When do the small airways shut?')
    cc = lambda a: .30 + (a - 20) * .0085
    sup, up = cc(44), cc(66)
    b += P(f'M50 {Y(up):.1f} H410', BLU, 3) + P(f'M50 {Y(sup):.1f} H410', BLU, 3, 'none', 1, '7 4') + P(f'M{X(20)} {Y(cc(20)):.1f} L{X(80)} {Y(cc(80)):.1f}', RED, 3)
    for a, v in ((44, sup), (66, up)):
        b += C(X(a), Y(v), 6, 'var(--ink)', 2, 'var(--bg)') + line(X(a), Y(v) + 6, X(a), 240, 'f-dash') + T(X(a), 262, str(a), 'f-n')
    for a in (20, 30, 55, 80):
        b += S(X(a), 262, str(a), 'middle')
    b += line(50, 240, 410, 240) + T(60, Y(up) - 8, 'Resting volume, standing', '', L) + T(60, Y(sup) - 8, 'Resting volume, lying down', '', L) + T(60, Y(cc(20)) + 24, 'Closing capacity', 'f-n', L)
    b += S(230, 280, 'Age in years', 'middle')
    b += S(12, 302, ['Once the red line is above the blue, airways shut in every breath.', 'Lying flat, anaesthesia, obesity and pain push blue down. Smoking pushes', 'red up. Shape only: the two crossing ages are the standard figures.'])
    return narrow(346, b)


def n2_vent_modes():
    """Pressure and volume traces in volume and pressure control."""
    b = H('You set one, the lung decides the other')
    for i, h in enumerate(('Volume control', 'Pressure control')):
        x = 12 + i * 216
        b += T(x + 100, 44, h, 'f-n')
        for k, lab in enumerate(('Pressure', 'Volume')):
            y = 130 + k * 96
            b += line(x, y, x + 200, y, 'f-grid') + S(x, y - 68, lab)
            f = (k == 0) == (i == 0)
            for s in (0, 1):
                a = x + 14 + s * 96
                if i == 0 and k == 0:
                    d = f'M{a} {y - 8} l4 -18 L{a + 40} {y - 52} V{y - 8} H{a + 84}'
                elif i == 0:
                    d = f'M{a} {y} L{a + 40} {y - 46} Q{a + 50} {y - 6} {a + 84} {y}'
                elif k == 0:
                    d = f'M{a} {y - 8} V{y - 46} H{a + 40} V{y - 8} H{a + 84}'
                else:
                    d = f'M{a} {y} Q{a + 8} {y - 42} {a + 40} {y - 46} Q{a + 50} {y - 6} {a + 84} {y}'
                b += P(d, BLU if f else GRN, 2.5)
        b += S(x, 250, [('You set the breath size.'), ('You set the pressure.')][i]) + T(x, 267, ('Watch the pressure.', 'Watch the volume.')[i], 'f-n', L)
    b += S(12, 292, ['Green: what you set. Blue: the result, which changes with the lung.', 'Limits: 4 to 8 mL/kg predicted weight, plateau 30 cmH₂O or less.'])
    return narrow(318, b)


def n2_peak_plateau():
    """Peak and plateau pressure, and the radius rule."""
    b = H('High peak pressure: tube or lung?')
    for i, (h, pk, pl, c, t) in enumerate((('Normal', 20, 15, GRN, ['']), ('Resistance', 40, 16, YEL, ['kink, sputum,', 'bronchospasm']), ('Stiff lung or chest', 40, 34, RED, ['oedema, collapse, one', 'lung, tension']))):
        x, Y = 12 + i * 142, lambda p: 168 - p * 2.6
        b += T(x + 64, 46, h, 'f-n') + line(x, 168, x + 130, 168, 'f-grid')
        b += P(f'M{x} {Y(5)} H{x + 14} l5 -8 L{x + 52} {Y(pk):.1f} L{x + 62} {Y(pl):.1f} H{x + 92} Q{x + 98} {Y(6):.1f} {x + 130} {Y(5)}', c, 3)
        b += S(x + 56, Y(pk) - 2, 'peak') if pk < 30 else S(x + 46, Y(pk) + 2, 'peak', 'end')
        b += S(x + 96, Y(pl) + 4, 'plateau') if i != 1 else S(x + 84, Y(pl) - 8, 'plateau', 'middle')
        b += T(x + 64, 188, t, 'f-s')
    b += H('Half the radius, sixteen times the resistance', 240)
    b += C(50, 284, 30, BLU, 3, 'var(--tint)') + C(50, 284, 0.1) + T(94, 289, 'resistance 1', '', L) + C(252, 284, 30, 'var(--line)', 1.5) + C(252, 284, 15, RED, 3, 'var(--warnbg)') + T(296, 289, 'resistance 16', 'f-n', L)
    b += S(12, 334, ['So 1 mm of swelling hardly matters to an adult and can stop a baby', 'breathing. Driving pressure = plateau − PEEP.'])
    return narrow(360, b)


def n2_gamblegram():
    """Strong ions: normal, saline and lactate, as example columns."""
    b = H('Why saline makes acid: the columns must match')
    k, y0 = 1.5, 262
    D = [('Normal', 144, [(104, 'chloride', 'b0'), (24, 'bicarb', 'ok'), (16, 'albumin etc', 'b1')]), ('After saline', 144, [(114, 'chloride', 'b0'), (14, 'bicarb', 'ok'), (16, 'albumin etc', 'b1')]), ('Lactic acid', 144, [(104, 'chloride', 'b0'), (14, 'bicarb', 'ok'), (10, 'lactate', 'warn'), (16, 'albumin etc', 'b1')])]
    for i, (h, na, col) in enumerate(D):
        x = 12 + i * 144
        b += R(x, y0 - na * k, 36, na * k, 'b0', 3) + f'<text x="{x + 22}" y="{y0 - 70}" class="f-t f-s" text-anchor="middle" transform="rotate(-90 {x + 22} {y0 - 70})">sodium + potassium</text>'
        y = y0
        for v, t, c in col:
            y -= v * k
            b += R(x + 40, y, 88, v * k, c, 3) + T(x + 84, y + v * k / 2 + 4.5, f'{t} {v}' if t != 'albumin etc' else 'albumin etc', 'f-s')
        b += T(x + 64, y0 + 20, h, 'f-n')
    b += S(12, 306, ['More chloride or more lactate leaves less room for bicarbonate, so the pH', 'falls. Saline: normal anion gap. Lactate: wide gap. Example numbers in', 'mmol/L. Low albumin makes room and can hide the acid.'])
    return narrow(350, b)


def n2_clot_tests():
    """Which factor each clotting test sees."""
    b = H('What each clotting test sees')
    b += R(12, 36, 200, 116, 'b1', 10) + T(112, 56, 'PT / INR', 'f-n') + T(112, 82, 'tissue factor', 'f-s') + T(112, 110, 'VII', 'f-big')
    b += S(112, 136, 'Warfarin, liver, low vitamin K', 'middle')
    b += R(228, 36, 200, 116, 'b1', 10) + T(328, 56, 'APTT', 'f-n') + T(328, 92, 'XII  XI  IX  VIII', 'f-n') + S(328, 118, ['Heparin, haemophilia,', 'lupus anticoagulant'], 'middle')
    b += arrow(112, 153, 180, 180) + arrow(328, 153, 260, 180)
    b += R(100, 182, 240, 60, 'b0', 10) + T(220, 204, 'Both see:  X  V  II  fibrinogen', 'f-n') + S(220, 226, 'the common end', 'middle')
    b += arrow(220, 243, 220, 262) + R(100, 264, 240, 44, 'ok', 10) + T(220, 283, 'Thrombin time: the last step', 'f-n') + S(220, 300, 'heparin, low fibrinogen', 'middle')
    b += R(12, 322, 416, 46, 'warn', 10) + T(22, 342, 'None of them sees platelets or von Willebrand factor.', 'f-n', L) + S(22, 359, 'A normal screen does not rule out a bleeding problem. Ask the history.')
    return narrow(376, b)


def n2_abx_curve():
    """Three ways an antibiotic kills, on one concentration curve."""
    X, Y = lambda t: 46 + t / 12 * 300, lambda c: 250 - c * 19
    f = lambda t: 10 * (t / .6) if t < .6 else 10 * 2.718 ** (-(t - .6) / 3.2)
    b = H('Three ways to give enough')
    tm = .6 + 3.2 * log(10 / 2)
    b += P(curve(f, 0, 12, X, Y) + f' L{X(12)} {Y(0)} Z', 'none', 0, 'var(--tint)') + P(curve(f, 0, 12, X, Y), BLU, 3)
    b += line(46, 250, 356, 250) + line(46, 250, 46, 44) + f'<line x1="46" y1="{Y(2)}" x2="352" y2="{Y(2)}" class="f-cut"/>' + T(358, Y(2) + 4, 'MIC', 'f-n', L)
    b += C(X(.6), Y(10), 6, 'var(--ink)', 2, 'var(--bg)') + num(X(.6) + 22, Y(10) - 2, 1) + T(X(.6) + 38, Y(10) - 4, ['High peak: gentamicin, amikacin.', 'One big daily dose.'], '', L)
    b += f'<line x1="{X(.14)}" y1="{Y(2) + 12}" x2="{X(tm)}" y2="{Y(2) + 12}" class="f-l" marker-end="url(#ah)" marker-start="url(#ah)"/>' + num(X(tm) + 20, Y(2) + 14, 2)
    b += num(X(1.9), Y(3.6), 3)
    b += S(200, 268, 'Time', 'middle')
    b += num(24, 296, 2) + T(42, 301, 'Time above the MIC: penicillins, cephalosporins,', '', L) + T(42, 318, 'meropenem. Give often, or run slowly.', '', L)
    b += num(24, 344, 3) + T(42, 349, 'Total exposure (shaded area): vancomycin, quinolones,', '', L) + T(42, 366, 'linezolid. Serious MRSA: AUC/MIC 400 to 600.', '', L)
    return narrow(382, b)


def n2_af_triggers():
    """Where atrial fibrillation starts: 65 foci in four veins."""
    b = H('Where AF starts: 65 points in the lung veins')
    b += P('M140 70 Q220 50 300 70 Q334 130 300 196 Q220 222 140 196 Q106 130 140 70 Z', 'var(--ink)', 2, 'var(--warnbg)') + S(220, 128, ['Left atrium,', 'from behind'], 'middle')
    for x, y, n, t, a in ((112, 88, 31, 'Left superior', -1), (112, 178, 11, 'Left inferior', -1), (328, 88, 17, 'Right superior', 1), (328, 178, 6, 'Right inferior', 1)):
        b += P(f'M{x - a * 18} {y} L{x + a * 64} {y + (-8 if y < 120 else 8)}', BLU, 26, 'none', .35)
        b += C(x + a * 30, y + (-4 if y < 120 else 4), 8 + n * .42, RED, 2, 'var(--bg)') + T(x + a * 30, y + (1 if y < 120 else 9), str(n), 'f-n')
        b += T(x + a * 34, y + (-36 if y < 120 else 46), t, 'f-s')
    b += S(12, 250, ['45 patients, 69 starting points: 65 in the veins (94%), 2 to 4 cm inside.', 'So every lesion set begins by isolating the lung veins.'])
    b += H('Why it stays', 300)
    for i, (h, t, c) in enumerate((('Trigger', ['veins'], 'b1'), ('Electrical change', ['reverses in days'], 'b1'), ('Scar', 'less reversible', 'warn'))):
        b += R(12 + i * 144, 312, 128, 56, c) + T(76 + i * 144, 332, h, 'f-n') + S(76 + i * 144, 348, t, 'middle') + (arrow(141 + i * 144, 340, 155 + i * 144, 340) if i < 2 else '')
    return narrow(380, b)


# ---------- cardiac ----------
def heart(x, y, s=1.0, o=1):
    """Plain heart outline with great vessels, about 200 x 230 at s = 1, origin at its centre."""
    return (f'<g transform="translate({x} {y}) scale({s})" style="opacity:{o}">'
            + P('M-34 -62 Q-72 -46 -76 4 Q-70 66 24 104 Q96 84 92 8 Q86 -44 40 -64 Z', 'var(--ink)', 2, 'var(--warnbg)')
            + P('M-30 -60 Q-34 -112 2 -116 Q40 -118 52 -92', 'var(--ink)', 2) + P('M-4 -62 Q-6 -84 6 -88 Q20 -90 26 -66', 'var(--ink)', 2) + '</g>')


def n2_explant():
    """Two kinds of TAVI frame: where to clamp and open, and how to free it."""
    b = H('Taking out a TAVI valve: short or tall frame')
    for i, (h, top, t) in enumerate((('Short, balloon-expandable', 176, ['Free it in an endarterectomy', 'plane. Cut the frame with heavy', 'scissors and fold it inwards.']), ('Tall, self-expanding', 112, ['Ice-cold saline softens it. Snare', 'the top to shrink it, then peel', 'it down off the aortic wall.']))):
        x = 112 + i * 216
        b += T(x, 46, h, 'f-n')
        b += P(f'M{x - 32} 62 L{x - 34} 150 Q{x - 58} 176 {x - 36} 212 L{x - 46} 250 M{x + 32} 62 L{x + 34} 150 Q{x + 58} 176 {x + 36} 212 L{x + 46} 250', RED, 3)
        w = 26
        b += P(' '.join(f'M{x - w + 13 * k} {top} L{x - w + 13 * (k + 1)} 218 M{x - w + 13 * (k + 1)} {top} L{x - w + 13 * k} 218' for k in range(4)) + f' M{x - w} {top} H{x + w} M{x - w} 218 H{x + w}', BLU, 1.8)
        cl = 72 if i else 84
        b += P(f'M{x - 52} {cl} H{x + 52}', 'var(--ink)', 5) + S(x + 56, cl + 4, 'clamp')
        o = 100 if i else 128
        b += P(f'M{x - 46} {o} H{x + 46}', GRN, 3, 'none', 1, '6 4') + S(x + 50, o + 4, 'open')
        b += S(x - 100, 274, t)
    b += R(12, 326, 416, 64, 'warn') + T(22, 346, 'Look before you size the next valve', 'f-n', L) + S(22, 364, ['Torn sinus, coronary openings, anterior mitral leaflet, and the', 'conduction tissue below the membranous septum.'])
    return narrow(398, b)


def n2_ramt():
    """CT rule for the right chest approach to the aortic valve."""
    b = H('Will the right chest work? CT at the pulmonary artery')
    b += C(220, 160, 196, 'var(--ink)', 2, 'var(--panel)', 1, 104) + R(192, 222, 56, 26, 'b0', 10) + T(220, 240, 'spine', 'f-s')
    b += R(206, 62, 62, 13, 'b0', 5) + S(276, 92, 'sternum')
    b += line(206, 62, 206, 190, 'f-cut') + C(196, 132, 28, RED, 3, 'var(--warnbg)') + T(186, 137, 'aorta', 'f-s')
    b += P('M232 120 Q262 112 282 134 Q262 158 232 150 Z', BLU, 2, 'var(--tint)') + S(290, 138, 'pulmonary artery')
    b += f'<line x1="120" y1="76" x2="172" y2="116" class="f-l" marker-end="url(#ah)" marker-start="url(#ah)" style="stroke:{GRN}"/>' + S(60, 128, ['under', '10 cm'])
    b += S(12, 288, ['1. More than half the aorta lies to the right of the sternal edge (red line).', '2. It is under about 10 cm from the skin. 3. It leans more than 45°.', 'Also: groin arteries clean and 6 mm or more. The patient\'s right is on the', 'left of the picture. Pacing wire on before the clamp comes off.'])
    return narrow(350, b)


def n2_endart():
    """Open and closed coronary endarterectomy."""
    b = H('Coronary endarterectomy: open or closed')
    for i, (h, t) in enumerate((('Open: long cut', 'Lift the core in full view, feather the far end, close with a long patch.'), ('Closed: short cut', 'Gentle pull and the core slides out. It can snap and leave a flap.'))):
        y = 44 + i * 128
        b += T(12, y + 6, h, 'f-n', L)
        b += P(f'M12 {y + 24} H428 M12 {y + 66} H428', RED, 3) + P(f'M12 {y + 30} H{300 if i == 0 else 380} Q{340 if i == 0 else 410} {y + 45} {300 if i == 0 else 380} {y + 60} H12 Z', YEL, 1.5, YEL, .45)
        a, c = (70, 330) if i == 0 else (120, 176)
        b += P(f'M{a} {y + 24} H{c}', 'var(--bg)', 5) + P(f'M{a} {y + 20} Q{(a + c) / 2} {y + 6} {c} {y + 20}', GRN, 2.5, 'none', 1, '6 4')
        if i == 0:
            b += T(200, y + 50, 'solid core', 'f-s')
        else:
            b += P(f'M176 {y + 44} Q150 {y + 40} 140 {y + 12}', YEL, 9, 'none', .8) + f'<line x1="140" y1="{y + 16}" x2="134" y2="{y - 8}" class="f-l" marker-end="url(#ah)"/>' + P(f'M330 {y + 30} l8 8 l-6 8 l8 12', RED, 2.5) + S(346, y + 48, 'may snap')
        b += S(12, y + 86, t)
    b += S(12, 302, ['Pooled studies: more deaths (risk ratio 1.84), infarction (1.99) and', 'stroke (1.37). The arteries were worse to begin with. Bare wall clots', 'easily, so most add a second antiplatelet drug once bleeding stops.'])
    return narrow(346, b)


def n2_taaa_stage():
    """Staged clamps in open thoracoabdominal repair."""
    b = H('Thoracoabdominal repair: walk the clamp down')
    St = [('1', ['Top join'], 92, 150), ('2', ['Ribs: T8 to L1'], 150, 214), ('3', ['Gut and kidneys'], 214, 288)]
    for i, (n, t, a, c) in enumerate(St):
        x = 70 + i * 144
        b += num(x - 48, 48, n) + T(x - 32, 53, t[0], 'f-n', L)
        b += P(f'M{x} 76 V{a} M{x} {c} V322', RED, 22, 'none', .5) + P(f'M{x} {c} V318', RED, 30, 'none', .3)
        if a > 92:
            b += P(f'M{x} 92 V{a}', 'var(--ink)', 1, 'none', 0) + R(x - 10, 92, 20, a - 92, 'b1', 3)
        b += R(x - 10, a, 20, c - a, 'ok', 3)
        b += P(f'M{x - 24} {a if i == 0 else a} H{x + 24} M{x - 24} {c} H{x + 24}' if i else f'M{x - 24} 84 H{x + 24} M{x - 24} {c} H{x + 24}', 'var(--ink)', 5)
        if i >= 1:
            b += P(f'M{x + 10} 176 h18 M{x + 10} 192 h18', RED, 4)
        if i == 2:
            b += P(f'M{x + 10} 234 h22 M{x + 10} 248 h22 M{x - 10} 264 h-22 M{x + 10} 264 h22', RED, 5)
        b += P(f'M{x - 40} 84 V306 H{x - 14}', BLU, 3, 'none', 1, '6 4')
    b += S(12, 344, ['Green: the part open and without blood. Blue boxes: graft already sewn.', 'Dashed: left heart bypass keeps the body below perfused, at 32 to 34 °C.', 'Gut and right kidney go on as one island, the left kidney on its own.', 'In heritable disease use separate branches, not an island.'])
    return narrow(404, b)


def n2_carotid_subclav():
    """Left carotid to subclavian bypass before a stent covers the subclavian."""
    b = H('Left carotid to subclavian bypass')
    b += P('M70 300 V214 Q72 150 150 150 Q236 150 240 214 V300', RED, 34, 'none', .45) + P('M222 168 V60', RED, 17, 'none', .55) + P('M252 196 Q262 132 300 118 L420 108', RED, 17, 'none', .55)
    b += P('M224 92 L318 110', GRN, 12) + T(262, 84, 'graft', 'f-n')
    b += R(226, 176, 30, 124, 'b1', 4, 'fill:none;stroke-width:3;stroke-dasharray:4 3') + S(266, 290, 'stent')
    b += P('M246 158 l22 14 M268 156 l-22 18', 'var(--ink)', 4) + S(284, 168, 'origin blocked after')
    b += P('M330 50 Q318 90 330 140', YEL, 3.5) + S(340, 62, ['phrenic nerve, on', 'scalenus anterior']) + P('M282 44 Q276 80 288 106', BLU, 3.5) + S(276, 38, 'thoracic duct', 'end')
    b += S(206, 60, 'left carotid', 'end') + S(420, 136, 'left subclavian', 'end') + S(150, 156, 'arch', 'middle')
    b += T(12, 330, 'Always, before covering it, if there is:', 'f-n', L) + S(12, 348, ['a left mammary graft to the heart, a dominant or single left vertebral', 'artery, a left arm fistula, or long coverage with old aortic repair.'])
    return narrow(374, b)


def n2_block():
    """Entrance and exit block after isolating a lung vein."""
    b = H('Has the line worked? Test both ways')
    for i, (h, t) in enumerate((('Entrance block', ['Record on the vein.', 'Result: silence.']), ('Exit block', ['Pace the vein.', 'Result: the vein captures,', 'the atrium ignores it.']))):
        x = 12 + i * 216
        b += T(x + 100, 46, h, 'f-n') + R(x, 56, 200, 116, 'b0', 10)
        b += P(f'M{x + 34} 114 H{x + 78}', BLU, 46, 'none', .3) + C(x + 146, 114, 46, 'var(--ink)', 2, 'var(--warnbg)') + S(x + 46, 82, 'vein', 'middle') + S(x + 148, 90, 'atrium', 'middle')
        b += P(f'M{x + 92} 84 V144', RED, 5)
        zz = lambda a, c: P(f'M{a} {c} l6 -10 l7 20 l7 -20 l6 10', 'var(--ink)', 2.5)
        if i == 0:
            b += zz(x + 142, 122) + f'<line x1="{x + 138}" y1="122" x2="{x + 102}" y2="122" class="f-l" marker-end="url(#ah)"/>' + P(f'M{x + 22} 118 H{x + 74}', 'var(--ink)', 2.5)
        else:
            b += zz(x + 24, 118) + f'<line x1="{x + 56}" y1="118" x2="{x + 84}" y2="118" class="f-l" marker-end="url(#ah)"/>' + P(f'M{x + 122} 118 H{x + 172}', 'var(--ink)', 2.5)
        b += S(x, 192, t)
    b += S(12, 250, ['Red: the ablation line. Cardiovert first: you need sinus or paced rhythm.', '16% of veins with entrance block still had no exit block. Turn the output', 'down until only the vein captures. One clamp bite is not enough: three', 'rounds on average. At 3 weeks 15% had lost the block.'])
    return narrow(312, b)


def n2_vt():
    """Scar related ventricular tachycardia: circuit, resection, freezing."""
    b = H('Why it keeps firing, and what the surgeon does')
    for i, h in enumerate(('The circuit', 'The operation')):
        x = 12 + i * 216
        b += T(x + 100, 46, h, 'f-n') + R(x, 56, 200, 176, 'b0', 10)
        b += C(x + 100, 144, 44, '#c9c3b6', 2, 'var(--bg)', 1, 50)
        if i == 0:
            b += T(x + 100, 141, ['dense', 'scar'], 'f-s')
            b += f'<path d="M{x + 100} 82 A58 62 0 1 1 {x + 99} 82" class="f-l" style="stroke:{RED};stroke-width:5;stroke-dasharray:10 6"/>' + f'<line x1="{x + 156}" y1="130" x2="{x + 158}" y2="146" class="f-l" style="stroke:{RED};stroke-width:3" marker-end="url(#ah)"/>'
        else:
            b += T(x + 100, 141, ['inner scar', 'stripped out'], 'f-s')
            for k in range(12):
                b += C(x + 100 + 58 * cos(k * pi / 6), 144 + 62 * sin(k * pi / 6), 16, BLU, 2, 'var(--tint)', .8)
    b += S(12, 252, ['Slow conduction here,', 'between scar and muscle']) + S(228, 252, ['Overlapping frozen rings,', 'above all near the mitral ring'])
    b += S(12, 296, ['Then rebuild the ventricle with a patch and graft what can be grafted.', 'Most patients still need a defibrillator.'])
    return narrow(322, b)


def n2_parasternal():
    """Superficial and deep parasternal block planes."""
    b = H('Parasternal block: above or below the muscle')
    b += R(12, 40, 416, 26, 'b0', 0) + S(220, 58, 'skin and fat', 'middle')
    b += R(12, 68, 416, 34, 'warn', 0, 'opacity:.8') + S(150, 90, 'pectoralis major', 'middle')
    b += R(20, 110, 84, 42, 'b0', 8) + T(62, 136, 'sternum', 'f-s')
    b += R(106, 114, 322, 30, 'warn', 0) + S(300, 134, 'intercostal muscles', 'middle')
    b += R(12, 168, 416, 26, 'b0', 0) + S(300, 186, 'pleura and lung', 'middle')
    b += C(140, 157, 7, RED, 2, RED) + C(158, 157, 6, BLU, 2, BLU)
    b += P('M176 108 H262', GRN, 10, 'none', .7) + P('M184 156 H262', BLU, 10, 'none', .4)
    b += f'<line x1="330" y1="34" x2="262" y2="106" class="f-l" marker-end="url(#ah)"/>'
    b += num(24, 218, 1) + T(42, 223, 'Superficial: above the intercostal muscles (green)', '', L) + num(24, 246, 2) + T(42, 251, 'Deep: below them, beside the mammary vessels (blue)', '', L)
    b += S(12, 278, ['Both block the front branches of the intercostal nerves. Neither covers', 'drain sites below the ribs. Count the surgeon\'s local anaesthetic too.'])
    return narrow(304, b)


def n2_hcm_levels():
    """Where the cavity is blocked, and the way in."""
    b = H('Three places, three ways in')
    for i, (h, t, w) in enumerate((('Outflow', ['From the aorta'], 0), ('Middle', ['From the apex,', 'or both ways'], 1), ('Apex', ['From the apex: make', 'a bigger cavity'], 2))):
        x = 76 + i * 144
        b += T(x, 46, h, 'f-n')
        b += P(f'M{x - 52} 70 Q{x - 66} 190 {x} 262 Q{x + 66} 190 {x + 52} 70 Z', 'var(--ink)', 2, 'var(--warnbg)')
        cav = (f'M{x - 20} 70 Q{x - 2} 96 {x - 20} 124 Q{x - 30} 190 {x} 232 Q{x + 32} 190 {x + 26} 70 Z', f'M{x - 32} 70 Q{x - 34} 120 {x - 7} 156 Q{x - 24} 200 {x} 240 Q{x + 24} 200 {x + 9} 156 Q{x + 36} 120 {x + 28} 70 Z', f'M{x - 34} 70 Q{x - 38} 130 {x} 172 Q{x + 38} 130 {x + 30} 70 Z')[w]
        b += P(cav, RED, 1.5, 'var(--bg)')
        b += P((f'M{x - 20} 86 Q{x - 2} 96 {x - 14} 114', f'M{x - 20} 140 L{x - 7} 156 L{x - 17} 176', f'M{x - 22} 150 L{x} 174 L{x + 22} 150')[w], GRN, 5)
        b += f'<line x1="{x + 2}" y1="{54 if w == 0 else 292}" x2="{x + 2}" y2="{84 if w == 0 else 252}" class="f-l" style="stroke:{GRN};stroke-width:3" marker-end="url(#ah)"/>'
        b += T(x, 310, t, 'f-s')
    b += S(12, 350, ['Green line: muscle to take. Midventricular: about 10% of hypertrophic', 'cardiomyopathy, and it goes with apical aneurysm. Open the apex on a', 'line beside the left anterior descending artery. Close with felt strips.'])
    return narrow(394, b)


def n2_root_near():
    """The aortic root, CT view, with what lies next to each stitch."""
    b = H('The aortic root: what is next door')
    cx, cy = 220, 172
    p = lambda a, r: (round(cx + r * cos(a * pi / 180), 1), round(cy + r * sin(a * pi / 180), 1))
    b += C(cx, cy, 78, 'var(--ink)', 2, 'var(--bg)')
    for a in (-30, 90, -150):
        b += line(cx, cy, *p(a, 78))
    b += T(220, 132, 'Right', 'f-n') + T(184, 200, 'Non', 'f-n') + T(258, 200, 'Left', 'f-n')
    def arc(a1, a2, c, r=90, w=11):
        (x1, y1), (x2, y2) = p(a1, r), p(a2, r)
        return P(f'M{x1} {y1} A{r} {r} 0 0 1 {x2} {y2}', c, w, 'none', .8)
    b += arc(-172, -132, RED) + arc(62, 118, GRN) + arc(-78, -28, BLU)
    b += C(*p(-96, 78), 7, RED, 2, 'var(--bg)') + C(*p(25, 78), 7, RED, 2, 'var(--bg)')
    b += S(12, 92, ['Membranous', 'septum and', 'the bundle:', 'heart block'])
    b += S(220, 288, 'Aortomitral curtain: all fibrous, then the mitral leaflet', 'middle')
    b += S(312, 84, ['Right ventricular', 'outflow and', 'pulmonary valve'])
    b += S(204, 74, 'right coronary', 'end') + S(306, 212, 'left coronary')
    b += S(12, 314, ['CT view: front at the top, the patient\'s right on the left. The ring is a', 'bit more than half fibrous, and that part is only a couple of millimetres', 'thick. The muscle crescent averages 6 mm.'])
    return narrow(356, b)


def n2_bundle():
    """Course of the conduction bundle in relation to the membranous septum."""
    b = H('The bundle below the membranous septum')
    b += P('M12 66 Q80 120 146 66 M146 66 Q214 120 280 66', 'var(--ink)', 2.5) + T(80, 60, 'Right cusp', 'f-n') + T(214, 60, 'Non-coronary cusp', 'f-n')
    b += P('M108 92 L184 92 L170 132 L122 132 Z', GRN, 2, 'var(--okbg)') + T(146, 116, 'septum', 'f-s')
    b += R(12, 134, 268, 54, 'warn', 4) + S(216, 168, 'muscle', 'middle') + P('M262 150 Q200 140 146 142 Q90 144 60 184', YEL, 6) + S(24, 206, 'yellow: the bundle')
    b += S(296, 84, ['Top edge is', '1.7 mm from', 'the right cusp', 'and 0.8 mm', 'from the non-'.replace('non-', 'other.')])
    b += T(12, 236, 'Where it runs', 'f-h', L)
    x = 12
    for v, t, c in ((50, 'right side 50%', 'ok'), (30, 'left side 30%', 'warn'), (20, 'bare 20%', 'warn')):
        b += R(x, 246, 416 * v / 100 - 3, 34, c, 4) + T(x + 416 * v / 200 - 2, 268, t, '')
        x += 416 * v / 100
    b += S(12, 300, ['Bare: just under the lining, below the septum. The last two are exposed.', 'A septum under 1.5 mm on CT predicted new block in 126 patients, but', 'on only eight events. Keep bites shallow between these two cusps.'])
    return narrow(344, b)


def n2_root_cuts():
    """Four root enlargements on one ring, CT view."""
    b = H('Four cuts to enlarge the root')
    cx, cy, r = 130, 150, 66
    p = lambda a, q: (round(cx + q * cos(a * pi / 180), 1), round(cy + q * sin(a * pi / 180), 1))
    b += P('M58 208 Q130 320 202 208', GRN, 2, 'var(--okbg)') + S(130, 300, 'mitral leaflet', 'middle')
    b += C(cx, cy, r, 'var(--ink)', 2.5, 'var(--bg)')
    for a in (-30, 90, -150):
        b += line(cx, cy, *p(a, r))
    b += S(130, 116, 'Right', 'middle') + S(100, 176, 'Non', 'middle') + S(160, 176, 'Left', 'middle')
    b += C(*p(-96, r), 5, RED, 2, 'var(--bg)') + S(112, 58, ['right', 'coronary'], 'end')
    def cut(a, q0, q1, c, n):
        (x1, y1), (x2, y2), (x3, y3) = p(a, q0), p(a, q1), p(a, q1 + 14)
        return P(f'M{x1} {y1} L{x2} {y2}', c, 5) + num(x3, y3, n)
    b += cut(138, 58, 92, RED, 1) + cut(90, 58, 106, BLU, 2) + cut(-58, 58, 88, YEL, 3)
    (x1, y1), (x2, y2) = p(38, 78), p(128, 78)
    b += P(f'M{x1} {y1} A78 78 0 0 1 {x2} {y2}', GRN, 4, 'none', 1, '7 4') + num(*p(32, 92), 4)
    Q = [('1  Nicks', ['Non-coronary sinus.', 'One valve size.', 'Hazard: mitral valve']), ('2  Manouguian', ['Left and non commissure,', 'onto the leaflet. Two sizes.', 'Hazard: mitral valve']), ('3  Konno', ['Front, into the right sinus.', 'Opens the outflow as well.', 'Hazard: first septal artery']), ('4  Y-incision', ['Under the ring to both', 'trigones. Stop 2 to 3 mm', 'short at each end.'])]
    for i, (h, t) in enumerate(Q):
        b += T(256, 44 + i * 72, h, 'f-n', L) + S(256, 60 + i * 72, t)
    b += S(12, 338, 'CT view: front at the top, the patient\'s right on the left. Position only.')
    return narrow(348, b)


def n2_mitral_near():
    """Distances from the mitral ring to the circumflex, and the other hazards."""
    b = H('Round the mitral ring: where a stitch does harm')
    b += P('M120 92 Q220 62 320 92 Q356 178 300 232 Q220 268 140 232 Q84 178 120 92 Z', 'var(--ink)', 3, 'var(--warnbg)') + P('M118 122 Q160 196 220 190 Q280 196 322 122', 'var(--ink)', 2)
    b += T(220, 136, 'anterior leaflet', 'f-s') + T(160, 214, 'P1', 'f-n') + T(220, 228, 'P2', 'f-n') + T(282, 214, 'P3', 'f-n')
    b += P('M62 66 Q84 104 88 150 Q92 214 150 262 Q190 286 232 290', RED, 8, 'none', .8) + P('M330 268 Q250 306 150 288 Q104 268 78 214', BLU, 9, 'none', .35)
    b += T(44, 142, ['5.5', 'mm'], 'f-n') + S(12, 180, ['closest:', 'P1 side']) + T(244, 276, '12 mm', 'f-n')
    b += R(330, 184, 22, 22, 'warn', 11) + S(358, 196, ['AV node,', 'above this', 'commissure'])
    b += P('M168 66 Q220 50 272 66', GRN, 6) + S(220, 48, 'aortic valve behind the curtain', 'middle')
    b += S(12, 316, ['Red: circumflex. Blue: coronary sinus. One heart in four has a gap under', '3 mm. Left dominance: P2 is at risk too. Needle 2 mm outside the hinge at', 'the back, aimed at the ventricle, and 1 mm outside it in front.', 'New lateral wall motion problem after repair? Think circumflex first.'])
    return narrow(376, b)


def n2_lad():
    """Cross-section: buried LAD, its vein, and how deep is too deep."""
    b = H('Finding a buried LAD, in cross-section')
    b += P('M12 88 Q220 48 428 88 V210 H12 Z', 'none', 0, YEL, .28) + P('M12 150 Q220 124 428 150 V250 H12 Z', 'none', 0, 'var(--warnbg)')
    b += P('M12 150 Q220 124 428 150', 'var(--ink)', 1.5) + P('M12 88 Q220 48 428 88', 'var(--ink)', 1.5) + S(400, 112, 'fat', 'end') + S(404, 178, 'muscle', 'end')
    b += P('M12 250 H210 Q226 200 246 250 H428', 'var(--ink)', 1.5) + S(60, 268, 'right ventricle') + S(300, 268, 'left ventricle')
    b += C(252, 108, 15, BLU, 3, 'var(--tint)') + S(274, 104, 'great cardiac vein') + C(198, 156, 10, RED, 3, 'var(--bg)') + T(136, 170, 'LAD', 'f-n')
    b += f'<line x1="176" y1="72" x2="176" y2="186" class="f-l" marker-end="url(#ah)" marker-start="url(#ah)"/>' + T(100, 106, ['stop at', 'about 4 mm'], 'f-n')
    b += S(12, 294, ['The artery is usually to the right of the vein. Deeper than about 4 mm', 'risks the right ventricle: switch to a fine probe passed back from the', 'distal LAD. If you enter the ventricle, mend the hole with 6-0 at once.'])
    return narrow(338, b)


def n2_ita_phrenic():
    """Mammary artery and phrenic nerve, and the cut in the pericardium."""
    b = H('Left mammary artery and the phrenic nerve')
    b += P('M120 78 Q236 74 276 190 Q300 276 240 318 Q120 316 74 240 Q58 110 120 78 Z', 'var(--ink)', 1.8, 'var(--panel)') + S(122, 250, 'pericardium', 'middle')
    b += P('M196 48 V330', RED, 6, 'none', .35, '9 6') + S(190, 342, 'where it lay, on the chest wall', 'middle')
    b += P('M204 36 Q196 44 200 56 Q262 96 282 128 Q298 158 262 180 L226 198', RED, 6)
    b += P('M186 34 Q204 62 236 86 Q276 120 288 200 Q296 262 264 314', YEL, 5)
    b += C(206, 62, 20, 'var(--ink)', 2) + S(240, 46, ['High up they lie together, the nerve', 'just behind and medial. See it first.'])
    b += P('M214 190 H266', GRN, 5, 'none', 1, '8 5') + P('M232 160 Q222 200 236 290', RED, 4) + S(244, 296, 'LAD')
    b += S(318, 150, ['Red: the artery,', 'freed and laid', 'to the LAD']) + S(318, 226, ['Yellow: the', 'phrenic nerve'])
    b += S(12, 368, ['The shortest way to the LAD runs beside the nerve. Cut the pericardium', 'sideways (green) to within 1 cm of it, and stop.'])
    return narrow(394, b)


def n2_basilica():
    """Leaflet splitting to keep a coronary open."""
    b = H('BASILICA: split the leaflet, save the coronary')
    for i, h in enumerate(('Not split', 'Split first')):
        x = 112 + i * 216
        b += T(x, 46, h, 'f-n') + P(f'M{x - 36} 58 V118 Q{x - 74} 160 {x - 40} 214 M{x + 36} 58 V118 Q{x + 74} 160 {x + 40} 214', 'var(--ink)', 2.5)
        b += P(f'M{x + 52} 128 L{x + 92} 116', RED, 12, 'none', .6) + S(x + 64, 104, 'coronary', 'middle')
        b += P(' '.join(f'M{x - 26 + 13 * k} 120 L{x - 13 + 13 * k} 212 M{x - 13 + 13 * k} 120 L{x - 26 + 13 * k} 212' for k in range(4)) + f'M{x - 26} 120 H{x + 26} M{x - 26} 212 H{x + 26}', BLU, 1.8)
        b += P(f'M{x - 40} 212 Q{x - 36} 150 {x - 32} 108', GRN, 6)
        if i == 0:
            b += P(f'M{x + 40} 212 Q{x + 44} 150 {x + 34} 100', GRN, 6) + T(x, 240, 'old leaflet shuts the door', 'f-s')
        else:
            b += P(f'M{x + 40} 212 Q{x + 44} 196 {x + 44} 180', GRN, 6) + f'<path d="M{x + 30} 150 Q{x + 46} 138 {x + 74} 124" class="f-l" style="stroke:{RED};stroke-width:3" marker-end="url(#ah)"/>' + T(x, 240, 'blood passes through the split', 'f-s')
    b += S(12, 266, ['Obstruction follows 0.7% of valves put in by catheter and kills 40 to 50%.', 'Registry, 214 patients: still blocked in 4.7%, stroke 2.8%, 30-day deaths', '2.8%. LAMPOON does the same to the anterior mitral leaflet.'])
    return narrow(310, b)


def n2_stats():
    """Three statistical traps as small pictures."""
    b = H('Three traps, as pictures (invented shapes, no data)')
    b += T(12, 50, '1. Immortal time', 'f-n', L)
    b += R(12, 60, 120, 20, 'warn', 3) + R(132, 60, 180, 20, 'b1', 3) + S(72, 74, 'waiting', 'middle') + S(222, 74, 'after transplant', 'middle') + R(12, 86, 130, 20, 'b0', 3, CMP) + S(76, 100, 'no transplant', 'middle')
    b += S(12, 126, ['To be transplanted you must survive the wait. Counting that time as', 'benefit flatters the operation. Ask: did both clocks start together?'])
    b += T(12, 176, '2. Competing risks', 'f-n', L) + line(12, 284, 200, 284) + line(12, 284, 12, 188)
    b += P('M12 284 Q80 240 196 196', RED, 3) + P('M12 284 Q80 252 196 234', GRN, 3) + S(120, 200, 'Kaplan-Meier', 'end') + S(196, 258, 'true share', 'end')
    b += S(12, 304, ['Patients who die cannot wear out', 'a valve. Kaplan-Meier overstates it.'])
    b += T(228, 176, '3. Crossing curves', 'f-n', L) + line(228, 284, 420, 284) + line(228, 284, 228, 188)
    b += P('M228 192 L240 222 Q320 242 418 248', BLU, 3) + P('M228 192 Q300 210 418 276', RED, 3) + S(418, 242, 'surgery', 'end') + S(400, 282, '')
    b += S(330, 204, 'no surgery')
    b += S(228, 304, ['One hazard ratio cannot describe', 'this. Ask for restricted mean time.'])
    return narrow(330, b)


def n2_lr():
    """Likelihood ratios of valve signs on a log scale."""
    X = lambda v: 20 + 400 * (log10(v) + 2) / 4.2
    b = H('How much does each sign help?')
    b += S(X(1) - 8, 46, '← makes it less likely', 'end') + S(X(1) + 8, 46, 'makes it more likely →')
    Rr = [('Aortic stenosis: no murmur over right carotid', .05, .10, GRN), ('Aortic stenosis: slow-rising carotid pulse', 2.8, 130, RED), ('Aortic stenosis: murmur peaks late', 8, 101, RED), ('Aortic stenosis: soft second sound', 3.1, 50, RED), ('Aortic regurgitation: early diastolic murmur', 8.8, 32, RED), ('Aortic regurgitation: no such murmur', .1, .1, GRN), ('Mitral regurgitation: murmur broad at apex', 6.8, 6.8, RED)]
    for i, (t, a, c, k) in enumerate(Rr):
        y = 58 + i * 42
        b += T(12, y + 13, t, '', L) + S(428, y + 13, f'{a:g}' if a == c else f'{a:g} to {c:g}', 'end') + line(X(1), y + 18, X(1), y + 38, 'f-dash')
        b += P(f'M{X(a):.1f} {y + 28} H{X(c):.1f}', k, 9) if a != c else C(X(a), y + 28, 6, k, 2, k)
    y = 58 + len(Rr) * 42 + 4
    b += line(20, y, 420, y, 'f-grid')
    for v in (.01, .1, 1, 10, 100):
        b += line(X(v), y, X(v), y + 6, 'f-grid') + S(X(v), y + 20, f'{v:g}', 'middle')
    b += S(12, y + 42, ['Likelihood ratio, log scale. Over 10 or under 0.1 changes your mind.', 'Bars show the range across studies. Most named signs help little.'])
    return narrow(y + 68, b)


def n2_driving():
    """Weeks off driving a car."""
    return hb('Driving a car again (UK, ordinary licence)', [('Pacemaker', 1, 'ok', 'tell DVLA'), ('Valve by catheter', 2, 'ok', 'no need to tell'), ('Coronary or valve surgery', 4, 'b1', 'no need to tell'), ('Heart transplant', 6, 'b1'), ('LVAD', 13, 'warn', 'tell DVLA; considered after 3 months'), ('Defibrillator after an arrest or VT', 26, 'warn', 'tell DVLA; 6 months')], 26, ' wk', ('Aortic aneurysm: tell DVLA from 6 cm, and stop at 6.5 cm or more.', 'Dissection: stop and tell DVLA. Lorry and bus rules are stricter.', 'Rules change: open the DVLA page before you advise.'))


# ---------- congenital ----------
def n2_fetal():
    """Share of the two ventricles' output in each fetal vessel."""
    b = H('Before birth: where each 100 mL of output goes')
    def bx(x, y, w, h, t, v, c='b0'):
        return R(x, y, w, h, c, 8) + T(x + w / 2, y + 18, t, 'f-s') + (T(x + w / 2, y + 37, v, 'f-n') if v else '')
    ar = lambda d, w, c: P(d, c, w, 'none', .55)
    b += ar('M104 92 H160', 11, BLU) + ar('M104 272 H132 V150 H160', 11, RED) + ar('M240 116 H300', 11, RED) + ar('M240 176 H270 V196 H300', 21, '#7a5195') + ar('M352 90 V62', 15, RED) + ar('M352 220 V232', 21, '#7a5195') + ar('M390 256 H408 V300', 6, BLU) + ar('M330 256 V300', 15, '#7a5195')
    b += bx(12, 68, 92, 48, 'Upper cava', '29', 'b1') + bx(12, 248, 92, 48, 'Umbilical vein', '29', 'warn')
    b += R(160, 62, 80, 156, 'b0', 8) + T(200, 84, 'Right', 'f-n') + T(200, 101, 'heart', 'f-n')
    b += R(300, 62, 104, 62, 'b0', 8) + T(352, 82, 'Left heart', 'f-n') + S(352, 100, 'through the', 'middle') + S(352, 115, 'foramen: 29', 'middle')
    b += S(352, 50, 'ascending aorta 41', 'middle')
    b += bx(300, 172, 104, 48, 'Lung artery', '56', 'b1')
    b += R(300, 232, 60, 30, 'ok', 6) + T(330, 252, 'duct 41', 'f-s') + R(370, 232, 62, 30, 'b0', 6) + T(401, 252, 'lungs 16', 'f-s')
    b += R(240, 300, 130, 34, 'warn', 6) + T(305, 321, 'descending aorta 55', 'f-s')
    b += S(12, 316, ['Best blood comes from the', 'placenta and is streamed to', 'the brain and heart.'])
    b += S(12, 376, ['Late pregnancy MRI, rounded, so the numbers do not add up exactly.', 'At birth the lungs open, the placenta goes, and foramen and duct close.'])
    return narrow(400, b)


def n2_tga_lvoto():
    """Rastelli, REV and Nikaidoh side by side with 20-year freedom from reoperation."""
    b = H('Three repairs for a narrow left outflow')
    N = [('Rastelli', ['Long tunnel to aorta.', 'Conduit to the lungs.'], 'Conduits wear out'), ('REV', ['Shorter tunnel. Lung', 'artery joined to RV.'], 'Lung valve leaks'), ('Nikaidoh', ['Root moved back over', 'the left ventricle.'], 'Coronaries limit it')]
    for i, (h, t, w) in enumerate(N):
        x = 12 + i * 144
        b += T(x + 64, 46, h, 'f-n') + R(x, 54, 128, 150, 'b0', 10)
        b += P(f'M{x + 14} 190 Q{x + 10} 130 {x + 40} 124 H{x + 92} Q{x + 120} 130 {x + 114} 190 Z', 'var(--ink)', 1.6, 'var(--bg)') + S(x + 34, 184, 'RV', 'middle') + S(x + 96, 184, 'LV', 'middle')
        b += P(f'M{x + 64} 190 V{168 if i < 2 else 176}', 'var(--ink)', 4)
        if i == 0:
            b += P(f'M{x + 90} 168 Q{x + 62} 150 {x + 44} 116 V66', RED, 12, 'none', .7) + P(f'M{x + 26} 150 Q{x + 8} 100 {x + 60} 84 L{x + 92} 76', BLU, 10, 'none', .6) + P(f'M{x + 76} 124 h18', 'var(--ink)', 4)
        elif i == 1:
            b += P(f'M{x + 88} 166 Q{x + 74} 146 {x + 62} 116 V66', RED, 12, 'none', .7) + P(f'M{x + 30} 140 Q{x + 24} 108 {x + 40} 84 L{x + 30} 68', BLU, 10, 'none', .6)
        else:
            b += P(f'M{x + 92} 166 V66', RED, 12, 'none', .7) + P(f'M{x + 34} 146 Q{x + 32} 104 {x + 46} 68', BLU, 10, 'none', .6)
        b += T(x + 64, 222, t, 'f-s') + T(x + 64, 260, w, 'f-s')
    b += T(12, 288, 'No reoperation 20 years on (one centre)', 'f-n', L)
    for i, (h, v, t, c) in enumerate((('Rastelli', 32.1, '32.1%, 48 patients', 'warn'), ('REV', 85.2, '85.2%, 24 patients', 'ok'), ('Nikaidoh', 100, '7 patients only', 'b0'))):
        y = 298 + i * 24
        b += T(12, y + 14, h, '', L) + R(84, y, 210 * v / 100, 18, c, 3) + S(84 + 210 * v / 100 + 8, y + 14, t)
    b += S(12, 384, ['Survival: 75.5%, 76.7% and 42.9%. Seven is too few to judge Nikaidoh.', 'Red: blood to the body. Blue: blood to the lungs.'])
    return narrow(410, b)


def n2_vsd_cusp():
    """Aortic cusp drawn into a subarterial defect."""
    b = H('The cusp is sucked into the hole')
    for i, (h, t) in enumerate((('Early', ['A jet under the valve', 'pulls on the cusp.']), ('Later', ['The cusp plugs the hole.', 'Smaller shunt, leaking valve.']))):
        x = 12 + i * 216
        b += T(x + 100, 46, h, 'f-n') + R(x, 54, 200, 178, 'b0', 10)
        b += P(f'M{x + 84} 62 V120 M{x + 160} 62 V120', RED, 4) + S(x + 122, 76, 'aorta', 'middle')
        b += P(f'M{x + 84} 158 V226', 'var(--ink)', 16) + S(x + 70, 206, 'septum', 'end') + S(x + 140, 216, 'LV', 'middle') + S(x + 34, 94, 'RV', 'middle') + P(f'M{x + 160} 120 V222', 'var(--ink)', 3)
        b += P(f'M{x + 160} 120 Q{x + 146} 146 {x + 122} 138', GRN, 4)
        if i == 0:
            b += P(f'M{x + 84} 120 Q{x + 98} 146 {x + 122} 138', GRN, 4) + f'<line x1="{x + 126}" y1="160" x2="{x + 40}" y2="146" class="f-l" style="stroke:{RED};stroke-width:4" marker-end="url(#ah)"/>'
        else:
            b += P(f'M{x + 84} 120 Q{x + 56} 142 {x + 76} 152 Q{x + 96} 154 {x + 112} 140', GRN, 4) + f'<line x1="{x + 117}" y1="110" x2="{x + 117}" y2="184" class="f-l" style="stroke:{RED};stroke-width:4" marker-end="url(#ah)"/>'
        b += S(x, 252, t)
    b += S(12, 296, ['So a shrinking shunt is not always good news. Subarterial holes: close', 'early, even if small. Mild leak: closing the hole is often enough.', 'Moderate or more: repair the cusp too.'])
    return narrow(340, b)


def n2_neck_ecmo():
    """Right neck cannulation in a baby: vessels and tip positions."""
    b = H('Baby on ECMO: right neck, two tubes')
    b += P('M76 60 Q74 100 40 124 M250 60 Q256 100 312 124', 'var(--ink)', 1.8) + P('M60 128 H290', 'var(--line)', 2)
    b += P('M134 330 Q66 318 70 250 Q74 206 128 204 Q236 196 250 262 Q246 330 134 330 Z', 'var(--ink)', 1.8, 'var(--panel)') + S(212, 292, 'heart', 'middle')
    b += P('M118 60 V206', BLU, 24, 'none', .35) + P('M152 60 V150 Q156 168 176 176 Q226 178 234 214', RED, 22, 'none', .35) + S(250, 200, 'aorta')
    b += P('M118 40 V262', BLU, 7) + P('M152 40 V150', RED, 6)
    b += C(135, 92, 4, YEL, 2, YEL) + S(104, 84, 'vein', 'end') + S(170, 84, 'artery')
    b += P('M100 112 H178', 'var(--ink)', 2, 'none', 1, '4 4')
    b += num(238, 150, 1) + line(160, 150, 226, 150, 'f-dash') + S(256, 146, ['Artery first. Tip at the mouth', 'of the innominate, about a', 'third of notch to xiphoid.'])
    b += num(286, 248, 2) + line(122, 258, 274, 248, 'f-dash') + S(304, 234, ['Vein next. Tip', 'low in the right', 'atrium, about half', 'that distance.'])
    b += S(12, 354, ['Vein lateral, artery medial, vagus (yellow) between and behind. Touch the', 'vein as little as you can: it goes into spasm. Heparin before the tubes,', 'the baby paralysed so that no air is sucked in. Check with film and echo.'])
    return narrow(398, b)


# ---------- thoracic ----------
def n2_bronch_light():
    """Sensitivity and specificity of white light, autofluorescence and narrow band."""
    b = H('Finding early central cancer by bronchoscope')
    b += R(12, 35, 14, 12, 'ok', 3) + S(32, 46, 'cancers found (sensitivity)') + R(212, 35, 14, 12, 'b0', 3, CMP) + S(232, 46, 'normal called normal')
    for i, (t, a, c) in enumerate((('White light', 51, 86), ('Autofluorescence', 93, 52), ('Both together', 86, 71), ('Narrow band', 100, 43))):
        y = 62 + i * 64
        b += T(12, y + 10, t, '', L)
        b += R(12, y + 16, 3.3 * a, 15, 'ok', 3) + T(20 + 3.3 * a, y + 28, f'{a}%', 'f-n', L) + R(12, y + 35, 3.3 * c, 15, 'b0', 3, CMP) + T(20 + 3.3 * c, y + 47, f'{c}%', '', L)
    b += S(12, 332, ['Extra light finds more cancer and raises more false alarms. Use it for an', 'abnormal sputum test, to map a tumour or to follow up, not to screen.'])
    return narrow(358, b)


def n2_ribs_move():
    """Pump handle, bucket handle and diaphragm."""
    b = H('How breathing moves the wall')
    b += T(76, 46, 'Pump handle', 'f-n') + P('M40 70 Q34 150 46 230', 'var(--ink)', 5) + P('M40 92 Q84 100 104 132 M42 130 Q86 142 110 176', 'var(--ink)', 3) + P('M106 120 L114 196', 'var(--ink)', 5)
    b += P('M40 92 Q90 88 122 112 M42 130 Q94 130 128 156 M124 104 L132 178', GRN, 2.5, 'none', 1, '6 4') + arrow(112, 160, 134, 142) + T(76, 256, ['Upper ribs push the', 'sternum forward'], 'f-s')
    b += T(220, 46, 'Bucket handle', 'f-n') + P('M220 70 V228', 'var(--ink)', 5) + P('M220 130 Q178 140 170 178 Q184 196 220 200 M220 130 Q262 140 270 178 Q256 196 220 200', 'var(--ink)', 3)
    b += P('M220 130 Q164 122 154 156 Q176 190 220 200 M220 130 Q276 122 286 156 Q264 190 220 200', GRN, 2.5, 'none', 1, '6 4') + arrow(168, 176, 150, 150) + arrow(272, 176, 290, 150) + T(220, 256, ['Lower ribs swing', 'out'], 'f-s')
    b += T(364, 46, 'Diaphragm', 'f-n') + P('M312 76 Q304 160 308 228 M418 76 Q424 160 420 228', 'var(--ink)', 3) + P('M308 220 Q322 126 364 132 Q408 126 420 220', 'var(--ink)', 3.5) + P('M308 224 Q324 168 364 172 Q406 168 420 224', GRN, 2.5, 'none', 1, '6 4') + arrow(364, 138, 364, 166) + T(364, 256, ['Goes down: about 70%', 'of quiet breathing'], 'f-s')
    b += S(12, 300, ['Green: breathing in. A flat diaphragm, as in emphysema, pulls the lower', 'ribs in instead. Its nerve is C3 to C5, so its pain is felt at the shoulder.'])
    return narrow(326, b)


def n2_hyperinfl():
    """Normal lung, emphysema and after volume reduction."""
    b = H('Why removing lung can help breathing')
    for i, (h, t, top, dome, wid, c) in enumerate((('Normal', ['Good recoil holds', 'the airways open'], 74, 150, 46, GRN), ('Emphysema', ['Floppy and overfull:', 'flat, weak diaphragm'], 64, 204, 58, RED), ('After reduction', ['Recoil back, and a', 'curved diaphragm'], 70, 168, 50, GRN))):
        x = 76 + i * 144
        b += T(x, 46, h, 'f-n')
        b += P(f'M{x - 10} {top} Q{x - wid - 6} {top + 6} {x - wid} 220 M{x + 10} {top} Q{x + wid + 6} {top + 6} {x + wid} 220', 'var(--ink)', 3)
        b += P(f'M{x - wid + 4} 214 Q{x - wid / 2} {dome} {x} {dome + 10} Q{x + wid / 2} {dome} {x + wid - 4} 214 Q{x + wid - 2} {top + 20} {x + 6} {top + 8} V{dome - 20} H{x - 6} V{top + 8} Q{x - wid + 2} {top + 20} {x - wid + 4} 214 Z', BLU, 1.3, 'var(--tint)')
        b += P(f'M{x - wid} 220 Q{x - wid / 2} {dome + 4} {x} {dome + 14} Q{x + wid / 2} {dome + 4} {x + wid} 220', c, 5)
        if i == 1:
            b += ''.join(C(x + a, 104 + d, e, RED, 1.2) for a, d, e in ((-26, 0, 9), (-34, 22, 7), (26, 2, 9), (34, 24, 7), (-22, 26, 6), (22, 26, 6)))
        if i == 2:
            b += P(f'M{x - 40} 104 L{x - 12} 88 M{x + 40} 104 L{x + 12} 88', 'var(--ink)', 3, 'none', 1, '4 4')
        b += T(x, 246, t, 'f-s')
    b += S(12, 290, ['It gives back recoil and a curved diaphragm. It does not add lung. If', 'pressure falls after intubation in emphysema, think of trapped air:', 'disconnect, let the chest empty, then a slow rate and a long time out.'])
    return narrow(334, b)


def n2_bulla():
    """Good and poor candidates for bullectomy, and results."""
    b = H('Giant bulla: who does well?')
    for i, (h, t) in enumerate((('Does well', ['Half the chest or more. Good lung', 'squashed beside it: crowded', 'vessels and bronchi.']), ('Does badly', ['Holes everywhere: no good', 'lung waiting to expand.', '']))):
        x = 12 + i * 216
        b += T(x + 100, 46, h, 'f-n')
        b += P(f'M{x + 120} 58 Q{x + 40} 60 {x + 30} 226 Q{x + 90} 196 {x + 164} 222 L{x + 166} 100 Q{x + 160} 58 {x + 120} 58 Z', BLU, 2, 'var(--tint)')
        if i == 0:
            b += P(f'M{x + 118} 62 Q{x + 48} 66 {x + 40} 150 Q{x + 84} 186 {x + 158} 148 Q{x + 166} 70 {x + 118} 62 Z', RED, 2, 'var(--bg)') + T(x + 102, 116, 'bulla', 'f-n')
            b += P(f'M{x + 160} 176 Q{x + 110} 176 {x + 60} 196 M{x + 160} 182 Q{x + 116} 188 {x + 74} 204 M{x + 160} 188 Q{x + 130} 196 {x + 104} 202', 'var(--ink)', 1.6)
        else:
            for a, d, e in ((70, 104, 16), (104, 84, 15), (138, 92, 14), (62, 146, 15), (98, 126, 17), (136, 134, 16), (72, 186, 14), (106, 170, 15), (142, 176, 14)):
                b += C(x + a, d, e, RED, 1.5, 'var(--bg)')
        b += S(x, 246, t)
    b += T(12, 304, 'FEV1 after surgery, 43 patients, % of predicted', 'f-n', L)
    for i, (t, v, c) in enumerate((('Before', 34, 'b0'), ('6 months', 55, 'ok'), ('3 years', 49, 'ok'))):
        y = 314 + i * 24
        b += T(12, y + 14, t, '', L) + R(84, y, 4 * v, 18, c, 3, CMP if c == 'b0' else '') + T(92 + 4 * v, y + 14, f'{v}%', 'f-n', L)
    b += S(12, 402, ['Air leak beyond 7 days: 53%, so warn the patient. A giant bulla can look', 'like a pneumothorax: no drain until the CT is read, unless dying.'])
    return narrow(428, b)


def n2_preserve():
    """Temperatures and methods for keeping donor organs."""
    b = H('Keeping donor organs: how cold, how long')
    Y = lambda t: 300 - t / 40 * 240
    b += P(f'M220 {Y(0)} V{Y(40)}', 'var(--line)', 10) + S(220, 52, '°C', 'middle')
    for t in (4, 10, 37):
        b += C(220, Y(t), 13, 'var(--ink)', 2, 'var(--bg)') + T(220, Y(t) + 5, str(t), 'f-n')
    b += T(106, 46, 'Lungs', 'f-h') + T(334, 46, 'Hearts', 'f-h')
    b += R(12, 56, 190, 78, 'ok') + T(22, 76, 'Warm rig (EVLP)', 'f-n', L) + S(22, 94, ['Tests and rescues', 'doubtful lungs'])
    b += R(12, 190, 190, 60, 'b1') + T(22, 210, '10 °C box', 'f-n', L) + S(22, 228, 'Longer storage, early data')
    b += R(12, 258, 190, 60, 'b0') + T(22, 278, 'Ice', 'f-n', L) + S(22, 296, 'Under about 6 to 8 hours')
    b += R(238, 56, 190, 78, 'ok') + T(248, 76, 'Warm and beating', 'f-n', L) + S(248, 94, ['After circulatory death,', 'and long trips. Watch lactate'])
    b += R(238, 190, 190, 60, 'b1') + T(248, 210, 'Cold with oxygen (HOPE)', 'f-n', L) + S(248, 228, 'Early failure 11% against 28%')
    b += R(238, 258, 190, 60, 'b0') + T(248, 278, 'Ice', 'f-n', L) + S(248, 296, 'Best under 4 hours')
    b += S(12, 342, ['HOPE trial: 204 hearts, main outcome 44% lower but just short of', 'significance.'])
    return narrow(366, b)


def n2_hlt():
    """Heart-lung block passed behind the phrenic strips."""
    b = H('Heart-lung transplant: lungs go behind the nerves')
    b += R(12, 40, 416, 210, 'b0', 12) + S(24, 60, 'front of the chest, open')
    for s, x in ((-1, 90), (1, 350)):
        b += P(f'M{x - s * 30} 100 Q{x + s * 52} 84 {x + s * 58} 170 Q{x + s * 54} 226 {x - s * 26} 222 Z', BLU, 2, 'var(--tint)')
    b += P('M220 66 V112 M220 112 L150 150 M220 112 L290 150', 'var(--ink)', 9, 'none', .55) + P('M166 132 Q220 104 274 132 Q292 190 224 226 Q150 196 166 132 Z', 'var(--ink)', 2, 'var(--warnbg)') + T(220, 176, 'heart', 'f-n')
    for x in (128, 312):
        b += R(x - 11, 76, 22, 164, 'b0', 4) + P(f'M{x} 72 Q{x - 4} 150 {x} 244', YEL, 5)
    b += S(64, 168, 'lung', 'middle') + S(376, 168, 'lung', 'middle') + P('M206 74 H234', GRN, 4) + S(240, 78, 'join')
    b += S(12, 272, ['Yellow: a phrenic nerve, left on its own strip of pericardium on each side.', 'The block goes in with each lung passed behind its strip. Then only four', 'joins: trachea, aorta and the two cavae.']) + T(12, 334, 'Survival', 'f-n', L)
    for i, (t, v) in enumerate((('3 months', 71), ('1 year', 63), ('5 years', 44), ('10 years', 31))):
        y = 342 + i * 22
        b += S(12, y + 13, t) + R(76, y, 3 * v, 16, 'b1', 3) + T(84 + 3 * v, y + 13, f'{v}%', 'f-n', L)
    return narrow(436, b)


def n2_reboa():
    """Aortic balloon: helps only for bleeding below it, and the UK trial."""
    b = H('Aortic balloon: never for bleeding above it')
    b += P('M96 52 Q60 60 52 120 L56 300 H176 L180 120 Q172 60 136 52 Z', 'var(--line)', 2, 'var(--panel)') + P('M92 110 Q100 70 124 82 Q130 90 128 110 V290 M128 236 L112 300 M128 236 L148 300', RED, 11, 'none', .55) + P('M56 196 Q116 164 178 196', 'var(--ink)', 2)
    b += C(128, 152, 10, BLU, 3, 'var(--tint)', 1, 20) + P('M128 172 V236 L148 300', BLU, 3)
    b += R(196, 48, 232, 78, 'warn') + T(206, 68, 'Above: open the chest', 'f-n', L) + S(206, 86, ['Chest wound, aortic tear', 'or tamponade: never a', 'balloon.'])
    b += R(196, 176, 232, 62, 'b0') + T(206, 196, 'Below: belly or pelvis', 'f-n', L) + S(206, 214, ['Still do not delay bleeding', 'control for it.'])
    b += T(12, 328, 'UK trial, 90 patients: dead at 90 days', 'f-n', L)
    for i, (t, v, c) in enumerate((('With balloon', 54, 'warn'), ('Without', 42, 'b0'))):
        y = 338 + i * 24
        b += T(12, y + 14, t, '', L) + R(108, y, 4.6 * v, 18, c, 3, CMP if c == 'b0' else '') + T(116 + 4.6 * v, y + 14, f'{v}%', 'f-n', L)
    b += S(12, 404, 'An 86.9% chance that it does harm.')
    return narrow(414, b)


def n2_fluid_source():
    """Where pleural fluid can come from outside the chest."""
    b = H('Fluid that starts somewhere else')
    b += P('M180 50 Q128 58 122 120 L126 330 H314 L318 120 Q312 58 260 50 Z', 'var(--line)', 2, 'var(--panel)')
    b += P('M206 70 Q150 74 142 176 Q176 156 208 172 Z M234 70 Q290 74 298 176 Q264 156 232 172 Z', BLU, 1.6, 'var(--tint)') + P('M142 156 Q176 140 208 152 L208 172 Q176 156 142 176 Z M298 148 Q264 134 232 146 L232 172 Q264 156 298 176 Z', BLU, 0, BLU, .5)
    b += P('M220 56 V190', YEL, 6) + P('M228 84 Q246 96 244 190', RED, 7, 'none', .6) + P('M136 186 Q190 170 226 192 Q206 226 142 224 Z', '#8a5a44', 1.5, '#8a5a44', .5) + P('M206 236 Q250 224 296 232 Q286 248 210 250 Z', YEL, 1.5, YEL, .5) + C(160, 262, 11, RED, 1.5, 'var(--warnbg)', 1, 17) + C(282, 262, 11, RED, 1.5, 'var(--warnbg)', 1, 17) + C(190, 310, 11, '#7a5195', 2, 'var(--bg)')
    Z = [(12, 200, ['Liver: right side,', 'clear, sometimes', 'no ascites seen'], 140, 204), (12, 272, ['Kidney: fluid', 'creatinine above', 'blood'], 149, 264), (12, 330, ['Ovary (Meigs):', 'more often right'], 180, 312), (330, 76, ['Gullet torn: often', 'left, low pH, high', 'amylase, food'], 224, 72), (330, 146, ['Aorta: new left', 'fluid with pain.', 'CT before needle'], 250, 150), (330, 232, ['Pancreas: left,', 'very high amylase'], 292, 240)]
    for x, y, t, tx, ty in Z:
        b += S(x, y, t) + line(x + (104 if x < 100 else -5), y - 4, tx, ty, 'f-dash')
    b += S(12, 378, ['Also an abscess under the diaphragm: small clear effusion, fever and', 'shoulder pain. Drain the abscess, not just the chest.'])
    return narrow(404, b)


def n2_film_signs():
    """Silhouette, hilum overlay and cervicothoracic signs."""
    b = H('Three signs that place a mass on a plain film')
    for i, (h, t) in enumerate((('Silhouette', ['Heart border lost:', 'the mass touches it,', 'so it is in front']), ('Hilum overlay', ['Vessels seen through', 'it: the mass is not', 'at the hilum']), ('Cervicothoracic', ['Seen clearly above', 'the collarbone: it', 'is at the back']))):
        x = 76 + i * 144
        b += T(x, 46, h, 'f-n') + R(x - 64, 56, 128, 140, 'b0', 8, 'fill:#20262b;stroke:var(--line)')
        b += P(f'M{x - 8} 62 V190 M{x + 8} 62 V190', '#8d979f', 1.5) + P(f'M{x - 20} 118 Q{x - 24} 180 {x - 12} 188 M{x + 12} 112 Q{x + 24} 130 {x + 40} 184', '#d8dde1', 3, '#5d676e', .9)
        b += P(f'M{x - 60} 84 Q{x - 30} 70 {x - 10} 82 M{x + 60} 84 Q{x + 30} 70 {x + 10} 82', '#d8dde1', 3)
        if i == 0:
            b += C(x + 32, 140, 21, '#eef1f3', 0, '#c7ced3', .95)
        if i == 1:
            b += C(x + 24, 122, 22, '#eef1f3', 1, '#aab3b9', .6) + P(f'M{x + 12} 118 L{x + 34} 108 M{x + 12} 122 L{x + 38} 124 M{x + 12} 126 L{x + 32} 140', '#ffffff', 3)
        if i == 2:
            b += C(x + 30, 82, 20, '#eef1f3', 2, '#c7ced3', .9)
        b += T(x, 216, t, 'f-s')
    return narrow(260, b)


def n2_node_lines():
    """Node station borders on trachea, azygos, pulmonary artery and ligament."""
    b = H('Node stations: the five lines')
    b += P('M196 44 V150 L120 232 M244 44 V150 L320 232 M220 186 L170 244 M220 186 L270 244', 'var(--ink)', 2.5) + S(186, 52, 'trachea', 'end')
    b += P('M350 52 Q312 46 296 74 Q290 96 300 118', RED, 24, 'none', .3) + S(330, 92, 'aorta') + P('M262 170 Q310 160 356 186', BLU, 24, 'none', .45) + S(374, 170, ['left main', 'pulmonary', 'artery']) + P('M150 84 Q150 122 190 128', BLU, 14, 'none', .45) + S(136, 100, 'azygos', 'end')
    b += P('M244 44 V150', GRN, 5) + P('M132 136 H196', GRN, 4, 'none', 1, '7 4') + P('M248 156 H300', GRN, 4, 'none', 1, '7 4') + P('M304 118 L304 156', YEL, 6) + P('M220 186 L170 244 M220 186 L270 244', GRN, 5)
    for x, y, t in ((214, 110, '4R'), (150, 160, '10R'), (272, 134, '4L'), (328, 142, '5'), (220, 232, '7'), (330, 220, '10L')):
        b += T(x, y, t, 'f-n')
    for i, t in enumerate(('Right or left: the left edge of the trachea, not its middle.', '4R to 10R: lower edge of the azygos vein.', '4L to 10L: upper rim of the left main pulmonary artery.', '4L to 5: the ligament (yellow). Station 5 is lateral to it.', '7: between the inner edges of the two main bronchi.')):
        b += num(22, 272 + i * 24, i + 1) + T(40, 277 + i * 24, t, '', L)
    b += S(12, 398, 'Only 11% of ligaments are calcified on CT, so that line is usually a guess.')
    return narrow(408, b)


def n2_vein_variants():
    """How often a lobe drains to an unexpected vein."""
    return hb('Lobes whose veins drain somewhere unexpected', [('Right middle lobe', 15.3, 'warn'), ('Right lower lobe', 9.5, 'b1'), ('Right upper lobe', 8.0, 'b1'), ('Left upper lobe', 2.6, 'ok')], 20, '%', ('Right side 32.8%, left side 2.6%. Right upper lobectomy: a middle lobe', 'vein crosses the horizontal fissure in 32%. Right lower: it joined the', 'inferior vein in 7.4%. Follow every branch before you staple.'))
