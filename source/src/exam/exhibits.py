"""Exhibits for the Exam page: our own drawings. Colours come from the page (shell.css), so they follow light and dark. Teaching drawings, not recordings."""
import math
I, A, V, M, L = 'var(--ink)', 'var(--art)', 'var(--vein)', 'var(--mute)', 'var(--line)'
X = {}
def put(k, h, body, alt, cap='Our drawing, not a patient recording.'):
    X[k] = dict(s=f'<svg viewBox="0 0 440 {h}" role="img" aria-label="{alt}" font-family="inherit" font-size="15" fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</svg>', c=cap)
def T(x, y, s, c=M, a='start', w=400, z=15): return f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-weight="{w}" font-size="{z}">{s}</text>'
def P(d, c=I, w=2.5, f='none', e=''): return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{f}" {e}/>'
def line(pts, c=I, w=2.5, e=''): return P('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), c, w, e=e)
def C(x, y, r, c=I, w=2.5, f='none'): return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" stroke-width="{w}" fill="{f}"/>'
def R(x, y, w, h, c=I, sw=2.5, f='none', r=4, e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" stroke="{c}" stroke-width="{sw}" fill="{f}" {e}/>'
bump = lambda t, m, s: math.exp(-((t - m) / s) ** 2)
sm = lambda x: max(0., min(1., x)) ** 2 * (3 - 2 * max(0., min(1., x)))

# ---- flow-volume loops
def loop(x0, w, y0, ex, ins, c=I, e=''):
    n = 60; top = [(x0 + w * i / n, y0 - ex(i / n)) for i in range(n + 1)]; bot = [(x0 + w * (1 - i / n), y0 + ins(1 - i / n)) for i in range(n + 1)]
    return line(top + bot, c, 3, e)
nex = lambda t: 95 * sm(t / .12) * (1 - sm((t - .1) / .9) ** .8); nin = lambda t: 80 * math.sin(math.pi * t) ** .7 if 0 < t < 1 else 0
fl = lambda f, k: lambda t: min(f(t), k)
ax = lambda x0, w: P(f'M{x0} 30V230M{x0 - 6} 130H{x0 + w + 14}', M, 1.5) + T(x0 + w / 2, 254, 'Volume', a='middle')
put('flowvol-fixed', 262, ax(110, 230) + T(18, 60, 'Out') + T(18, 205, 'In') + loop(110, 230, 130, fl(lambda t: 200 * sm(t / .08) * sm((1 - t) / .22), 36), fl(lambda t: 200 * sm(t / .1) * sm((1 - t) / .1), 34)) + T(18, 134, 'Flow', w=600),
    'Flow-volume loop. The breathing-out part above the line and the breathing-in part below it are both low and flat on top.')
put('flowvol-variable', 290, ax(50, 150) + ax(265, 150) + T(4, 60, 'Out') + T(4, 205, 'In') + loop(50, 150, 130, nex, nin, M) + loop(265, 150, 130, nex, fl(lambda t: 200 * sm(t / .1) * sm((1 - t) / .1), 27)) + T(125, 280, 'Healthy', I, 'middle', 600) + T(340, 280, 'This patient', I, 'middle', 600),
    'Two flow-volume loops. The healthy loop has a peak above the line and a deep round curve below. In the patient the part above is the same and the part below is low and flat.')

# ---- forest plot
rows = [('Trial 1', .55, .35, .86, 7), ('Trial 2', 1.32, .92, 1.9, 8), ('Trial 3', .70, .47, 1.04, 7), ('Trial 4', 1.02, .84, 1.24, 12), ('Trial 5', .62, .36, 1.07, 6)]
fx = lambda v: 250 + 130 * math.log(v) / math.log(2.4)
b = P(f'M{fx(1)} 40V232', M, 1.5)
for i, (n, m, lo, hi, s) in enumerate(rows):
    y = 58 + i * 32; b += T(4, y + 5, n, I) + line([(fx(lo), y), (fx(hi), y)], I, 2) + f'<rect x="{fx(m) - s:.1f}" y="{y - s}" width="{2 * s}" height="{2 * s}" fill="{V}"/>'
y = 220; b += T(4, y + 5, 'Pooled', I, w=700) + P(f'M{fx(.64):.1f} {y}L{fx(.86):.1f} {y - 10}L{fx(1.15):.1f} {y}L{fx(.86):.1f} {y + 10}Z', A, 2, A)
b += T(4, 22, 'Risk ratio for death (95% CI)', I, w=600) + ''.join(T(round(fx(v)), 256, str(v), a='middle') for v in (.5, 1, 2)) + T(226, 280, 'Operation better', a='end') + T(262, 280, 'Medical care better') + T(4, 306, 'Pooled 0.86 (0.64 to 1.15). I² = 72%', I, w=600)
put('forest', 314, b, 'Forest plot of five trials. Trials 1, 3 and 5 lie to the left of the line of no effect, trial 2 to the right and trial 4 on the line. Pooled risk ratio 0.86, 95% confidence interval 0.64 to 1.15, I squared 72%.', 'Made-up data for practice.')

# ---- pressures
def ao(t, p=118, d=72, slow=0, notch=1):  # one beat, t 0..1 ; systole .08-.42
    up = sm((t - .08) / (.1 + slow)); q = d + (p - d) * up
    if t > .24 + slow: q = d + (p - d) * (1 - sm((t - .24 - slow) / (.9 - slow)) ** .55)
    return q - (7 * bump(t, .43, .018) - 5 * bump(t, .47, .03)) * notch
def beat(t, aug):
    q = ao(t, notch=not aug)
    if aug: q = max(q, 0) + 46 * sm((t - .33) / .07) * (1 - sm((t - .62) / .3)) ; q -= 26 * bump(t, .97, .07)
    return q
Y = lambda q: 250 - (q - 40) * 1.5
pts = [(20 + 100 * (k + i / 50), Y(beat(i / 50, k % 2 == 1))) for k in range(4) for i in range(50)]
put('iabp-early', 292, line(pts, A, 3) + ''.join(P(f'M{20 + 100 * k + 43:.0f} 66V250', M, 1.2, e='stroke-dasharray="4 5"') for k in range(4)) + T(20, 22, 'Arterial pressure, balloon pump at 1:2', I, w=600) + T(20, 44, 'Dashed lines: where the aortic valve normally closes', M, z=14) + T(70, 280, 'Alone', a='middle') + T(170, 280, 'Balloon', a='middle') + T(270, 280, 'Alone', a='middle') + T(370, 280, 'Balloon', a='middle'),
    'Arterial pressure trace at one to two. In balloon beats the second rise starts before the dashed line that marks aortic valve closure, and runs into the first peak with no notch between.')

def vent(t, s, edp, dip):  # ventricle: systole then dip and plateau
    sy = s * sm((t - .05) / .1) * (1 - sm((t - .36) / .09)); di = edp * (1 - .75 * bump(t, .5, .05)) if dip else edp * .5
    return max(sy, di if t > .4 or t < .1 else 0)
yy = lambda q: 235 - q * 1.55
lv, rv = [], []
SL, SR = (122, 108, 96, 112), (42, 50, 60, 46)
for k in range(4):
    for i in range(60):
        t = i / 60; lv.append((40 + 98 * (k + t), yy(vent(t, SL[k], 22, 1)))); rv.append((40 + 98 * (k + t), yy(vent(t, SR[k], 21, 1) - 1)))
put('constriction', 300, P('M40 30V235H432', M, 1.5) + ''.join(T(34, yy(v) + 5, str(v), a='end') for v in (0, 50, 100)) + line(lv, A, 3) + line(rv, V, 3) + T(40, 20, 'mmHg') + T(70, 262, 'Out') + T(262, 262, 'Breathing in', a='middle') + P('M168 268H318', M, 1.5) + T(40, 290, 'Left ventricle', A, w=600) + T(170, 290, 'Right ventricle', V, w=600),
    'Left and right ventricular pressures over four beats. Diastolic pressures are high and equal with an early dip then a plateau. With breathing in, the left systolic peak falls while the right rises.')

lv, a_ = [], []
yq = lambda q: 250 - q * 1.05
for k in range(3):
    for i in range(60):
        t = i / 60; lv.append((40 + 130 * (k + t), yq(max(190 * math.sin(math.pi * max(0, min(1, (t - .03) / .42))) ** .8 if .03 < t < .45 else 0, 8 + 8 * t))))
        s = 66 + 54 * (sm((t - .08) / .26) if t < .34 else 1 - sm((t - .34) / .74) ** .8) if t > .08 else 66 + 54 * (1 - sm((t + .66) / .74) ** .8); a_.append((40 + 130 * (k + t), yq(s)))
put('as-trace', 300, P('M40 30V250H432', M, 1.5) + ''.join(T(34, yq(v) + 5, str(v), a='end') for v in (0, 100, 200)) + line(lv, A, 3) + line(a_, V, 3) + T(44, 22, 'mmHg') + T(40, 284, 'Left ventricle', A, w=600) + T(170, 284, 'Aorta', V, w=600),
    'Left ventricular and aortic pressures over three beats. The left ventricular peak is about 190 and the aortic peak about 120, with a slow aortic rise.')

# ---- viscoelastic test, K-M, drain, ECGs, lung tests
def tem(y, amp, name, val, ct):
    up = [(40 + 380 * i / 60, y - amp * sm((i / 60 - ct) / .42) ** .6) for i in range(61)]; dn = [(x, 2 * y - v) for x, v in up][::-1]
    return P('M' + 'L'.join(f'{x:.1f} {v:.1f}' for x, v in up + dn) + 'Z', V, 2, V, 'fill-opacity=".25"') + T(40, y - 48, name, I, w=700) + T(425, y - 48, val, I, 'end')
put('rotem', 282, tem(84, 30, 'EXTEM', 'CT 68 s · A10 34 mm (43 to 65)', .12) + tem(200, 4, 'FIBTEM', 'A10 4 mm (7 to 23)', .12) + T(40, 260, 'Platelets 140. Bleeding 300 ml in the last hour.', I),
    'Two viscoelastic traces. EXTEM: clotting time 68 seconds, amplitude at ten minutes 34 mm, which is low. FIBTEM: amplitude at ten minutes 4 mm, which is very low.', 'Made-up result. Normal ranges vary with the device and laboratory.')
S = lambda h, t: math.exp(-h * t)
kx, ky = lambda t: 50 + t * 62, lambda s: 240 - s * 200
def km(h, c):
    d = f'M{kx(0)} {ky(1)}'; t = 0
    while t < 6: t = min(6, t + .2); d += f'H{kx(t):.1f}V{ky(S(h, t)):.1f}'
    return P(d, c, 3)
put('km', 342, P('M50 34V240H430', M, 1.5) + ''.join(T(44, ky(v / 100) + 5, f'{v}%', a='end', z=14) for v in (0, 50, 100)) + ''.join(T(kx(v), 260, v, a='middle') for v in range(0, 7)) + P(f'M50 {ky(.5)}H430', L, 1.5) + km(.1735, V) + km(.1270, A) + T(430, 88, 'Operation plus drug', A, 'end', 600) + T(200, 226, 'Operation alone', V, 'middle', 600) + T(240, 280, 'Years', a='middle') + T(4, 306, 'At risk', M) + T(50, 306, ''), 'x')
b = X['km']['s']
X['km'] = dict(s=b.replace('aria-label="x"', 'aria-label="Survival curves. At five years about 53 percent are alive with operation plus drug and 42 percent with operation alone. Few patients remain at risk at six years: 21 and 17."').replace(T(4, 306, 'At risk', M) + T(50, 306, ''), T(4, 302, 'Number at risk') + ''.join(T(kx(t), 320, n, A, 'middle', z=14) + T(kx(t), 337, m, V, 'middle', z=14) for t, n, m in ((0, 300, 300), (1, 262, 250), (2, 226, 204), (3, 190, 164), (4, 138, 112), (5, 66, 50), (6, 21, 17)))), c='Made-up data. Hazard ratio 0.74 (95% CI 0.58 to 0.95).')
dx, dy = lambda h: 50 + h * 7.8, lambda q: 220 - q * .55
lk = [(dx(h), dy(300 * math.exp(-h / 9) + 12 + 9 * math.sin(h * 1.9) * math.exp(-h / 20))) for h in range(0, 49)]
put('drain', 288, P('M50 30V220H430', M, 1.5) + ''.join(T(44, dy(v) + 5, v, a='end') for v in (0, 100, 200, 300)) + ''.join(T(dx(v), 242, v, a='middle') for v in (0, 12, 24, 36, 48)) + line(lk, V, 3) + T(50, 18, 'Air leak, ml/min', I, w=600) + T(240, 264, 'Hours since surgery', a='middle') + T(430, 120, 'Fluid, last 24 h: 240 ml', I, 'end'),
    'Digital drain trace. Air leak falls from about 300 ml a minute after surgery to under 20 by 36 hours and stays there. Fluid in the last 24 hours 240 ml.', 'Made-up trace.')
grid = ''.join(P(f'M{x} 20V170', L, 1) for x in range(20, 430, 20)) + ''.join(P(f'M20 {y}H420', L, 1) for y in range(30, 171, 20))
e = lambda t: -6 * bump(t, .16, .03) + 52 * bump(t, .27, .055) - 30 * bump(t, .4, .05) + 62 * bump(t, .6, .05)
put('ecg-k', 190, grid + line([(20 + 100 * (k + i / 50), 110 - e(i / 50)) for k in range(4) for i in range(50)], I, 2.6), 'ECG strip. No P waves, wide QRS complexes and tall narrow pointed T waves.')
def pq(x, cap):
    s = P(f'M{x} 62V118', A, 3)
    if cap: return s, [(x + i, 110 - (58 * bump(i, 14, 6) - 26 * bump(i, 27, 6) - 14 * bump(i, 45, 7))) for i in range(0, 61)]
    return s, [(x + i, 110.) for i in range(0, 61)]
b, pts = grid, [(20., 110.)]
for k, ok in enumerate((1, 1, 0, 1, 0)):
    x = 44 + 76 * k; p = [(x - 14 + i, 110 - 9 * bump(i, 7, 3.5)) for i in range(0, 14)]; b += P(f'M{x - 15} 84V118', V, 3); s, q = pq(x, ok); b += s; pts += p + q
put('pacing', 214, b + line(pts, I, 2.4) + T(20, 204, 'Blue: atrial spike', V, w=600) + T(200, 204, 'Red: ventricular spike', A, w=600), 'ECG strip with pacing spikes in pairs. Each first spike is followed by a P wave. The second spike is followed by a wide QRS in beats one, two and four, but by a flat line in beats three and five.')
tb = [('', 'Result', '% predicted'), ('FEV1', '1.52 l', '58%'), ('FVC', '2.90 l', '86%'), ('FEV1/FVC', '0.52', ''), ('Residual volume', '3.9 l', '165%'), ('TLCO', '3.4', '41%')]
put('pfts', 232, ''.join((P(f'M8 {16 + i * 36}H432', L, 1.5) if i else '') + T(8, 40 + i * 36, r[0], I, w=600) + T(270, 40 + i * 36, r[1], M if not i else I, 'end') + T(430, 40 + i * 36, r[2], M if not i else I, 'end') for i, r in enumerate(tb)),
    'Lung function: FEV1 1.52 litres, 58 percent predicted. FVC 2.90 litres, 86 percent. Ratio 0.52. Residual volume 165 percent. TLCO 41 percent.', 'Made-up results. TLCO in mmol/min/kPa.')

# ---- instruments: plain outlines that show the features an examiner asks about
steel = 'var(--soft)'; lab = 'Our outline drawing, not to scale.'
def ring(x, y, r=20): return C(x, y, r, I, 7) + C(x, y, r, steel, 2.5)
def tube(d, w=14, c=steel): return P(d, I, w + 4) + P(d, c, w)
put('inst-satinsky', 250, tube('M390 62L214 124', 9) + tube('M390 190L214 126', 9) + ring(404, 52) + ring(404, 200) + C(222, 125, 5, I, 2.5, steel)
    + tube('M222 125L150 120L112 70L52 74L30 108', 9) + tube('M222 127L146 136L104 88L58 90L36 114', 7) + P('M118 82L146 120M62 82H106M38 104L56 82', I, 1.6, e='stroke-dasharray="1.500 4"') + P('M352 76V176', I, 3) + P('M346 120h12M346 128h12M346 136h12', I, 2), 'Long ring-handled clamp. The jaws bend three times to make an open cup shape, with fine teeth.', lab)
put('inst-castro', 200, P('M70 96C130 52 230 44 330 78C356 88 356 112 330 122C230 156 130 148 70 104', I, 12) + P('M70 96C130 52 230 44 330 78C356 88 356 112 330 122C230 156 130 148 70 104', steel, 7) + P('M70 100L22 97M70 102L22 105', I, 7) + P('M70 100L22 97M70 102L22 105', steel, 3) + P('M196 62V92M186 108h20M196 138V108', I, 4) + P('M150 60L160 70M170 56L180 66M150 140L160 130M170 144L180 134', M, 2) + P('M10 86a16 16 0 0 1 12 15', A, 3), 'Short instrument with two bowed spring arms joined at the back, a small catch between them, and fine narrow tips holding a curved needle.', lab)
holes = lambda x, y, n, d=13: ''.join(f'<ellipse cx="{x + i * d}" cy="{y}" rx="4" ry="3" fill="{I}"/>' for i in range(n))
put('inst-venous', 262, tube('M424 60H30', 18) + holes(36, 60, 5) + holes(188, 60, 5) + P('M250 50V70', A, 3) + T(20, 28, 'One pipe, two sets of holes', I, w=600) + tube('M424 150H110L72 184', 13) + holes(112, 150, 4, 11) + tube('M424 218H110L72 252', 13) + holes(112, 218, 4, 11) + T(20, 122, 'Two pipes with bent tips', I, w=600), 'Top: one wide straight cannula with a group of holes at the tip and a second group further back. Below: two narrower cannulas with bent tips.', lab)
put('inst-bileaflet', 268, C(130, 132, 96, M, 22) + C(130, 132, 96, steel, 16) + C(130, 132, 78, I, 7) + P('M108 62V202M152 62V202', I, 6) + P('M108 62a76 76 0 0 0 0 140M152 62a76 76 0 0 1 0 140', I, 2, steel) + T(130, 262, 'From above, open', I, 'middle', 600)
    + P('M282 120H412V150H282Z', I, 3, steel) + P('M276 126h-10v18h10M418 126h10v18h-10', M, 6) + P('M332 138L314 74M362 138L380 74', I, 7) + C(332, 138, 4, A, 3) + C(362, 138, 4, A, 3) + T(347, 262, 'From the side, open', I, 'middle', 600), 'Round valve with a cloth cuff. Two half-moon plates stand open inside the ring, leaving a narrow slot in the middle and a wide opening at each side.', lab)
put('inst-duval', 240, tube('M396 58L204 116', 9) + tube('M396 180L204 120', 9) + ring(408, 48) + ring(408, 190) + C(212, 118, 5, I, 2.5, steel) + P('M212 116L124 92L50 50L30 76L40 160L62 176L124 142L212 120', I, 9) + P('M212 116L124 92L50 50L30 76L40 160L62 176L124 142L212 120', steel, 4) + P('M118 104L60 72L48 86L56 148L66 156L118 132Z', I, 2.5) + P('M36 84l8 2M37 96l8 1M38 108l8 1M39 120l8 1M40 132l8 1M41 144l8 0', I, 2) + P('M352 72V168', I, 3), 'Ring-handled forceps with wide, flat, open triangular tips and fine teeth at the front edge.', lab)
put('inst-finochietto', 270, R(40, 30, 360, 20, I, 3, steel) + ''.join(P(f'M{x} 50v6', I, 2) for x in range(60, 390, 10)) + tube('M84 44V180', 16) + tube('M300 44V180', 16) + P('M50 180H118V246C96 256 70 256 50 246Z', I, 3, steel) + P('M266 180H334V246C314 256 288 256 266 246Z', I, 3, steel) + R(278, 18, 44, 44, I, 3, steel) + P('M300 40L352 78', I, 9) + P('M300 40L352 78', steel, 4) + C(300, 40, 6, I, 3, steel) + C(354, 80, 7, I, 3, steel), 'Metal frame with a toothed bar, two arms that end in broad curved blades, and a turning handle on one arm.', lab)
put('inst-rigid', 190, tube('M420 84H46', 22) + P('M34 72L12 92V98H40', I, 2.5, steel) + ''.join(f'<ellipse cx="{x}" cy="84" rx="6" ry="4" fill="{I}"/>' for x in (70, 92, 114, 136)) + tube('M352 84L372 142', 12) + R(398, 64, 30, 40, I, 3, steel) + C(413, 84, 11, I, 3) + P('M330 84L312 40', I, 8) + P('M330 84L312 40', steel, 4) + T(70, 132, 'Side holes', a='start') + T(300, 172, 'Side port', a='start'), 'Long straight metal tube with a slanted tip, four side holes near the tip, a side port and an open end to look through.', lab)
put('inst-dlt', 270, tube('M330 46C240 40 190 60 176 130L172 176L128 226', 13) + tube('M330 78C270 72 222 80 206 134L202 176', 13) + P('M330 46H402M330 78H402', I, 13) + P('M330 46H402M330 78H402', steel, 8) + f'<ellipse cx="190" cy="138" rx="36" ry="20" stroke="{I}" stroke-width="2.5" fill="{steel}" fill-opacity=".7"/>' + f'<ellipse cx="146" cy="206" rx="19" ry="12" transform="rotate(-48 146 206)" stroke="{V}" stroke-width="3" fill="{V}" fill-opacity=".45"/>' + P('M196 180l12 2', I, 4) + P('M250 50C236 120 300 150 318 196M262 86C290 130 350 140 372 176', M, 2) + f'<ellipse cx="320" cy="206" rx="9" ry="13" fill="{V}" stroke="{I}" stroke-width="2"/><ellipse cx="376" cy="188" rx="9" ry="13" fill="{steel}" stroke="{I}" stroke-width="2"/>', 'Tube made of two channels joined side by side. One ends early; the other goes on with a bent tip. A large clear cuff sits above and a small blue cuff near the bent tip. Two small balloons hang on thin lines.', lab)
put('inst-stapler', 210, P('M18 84L150 76V92L22 96Z', I, 3, steel) + P('M20 112L150 98V116L26 124Z', I, 3, steel) + ''.join(P(f'M{x} {110 - (x - 30) * .07:.1f}v-5', A, 2.5) for x in range(36, 146, 9)) + tube('M152 96H300', 12) + R(150, 84, 14, 24, I, 2.5, steel) + P('M300 76H372C398 76 404 92 398 108L414 184H378L364 122H300Z', I, 3, steel) + P('M352 124C344 148 350 166 362 180', I, 8) + P('M352 124C344 148 350 166 362 180', steel, 4) + C(320, 98, 12, I, 3) + T(20, 60, 'Jaws open', I, w=600) + T(20, 160, 'Rows of staples with a track for the blade', M), 'Long narrow device with a pistol handle. The jaw at the tip is open. The lower jaw carries rows of staples; the upper jaw is thin and smooth.', lab)
if __name__ == '__main__':
    css = ':root{--ink:#1b1517;--art:#b01e2b;--vein:#2a5d9c;--mute:#655a5d;--line:#e6dfe0;--soft:#f7f3f3}body{font-family:sans-serif;display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:10px}'
    open('/tmp/ex.html', 'w').write(f'<style>{css}</style>' + ''.join(f'<div><b>{k}</b>{v["s"]}</div>' for k, v in X.items()))
