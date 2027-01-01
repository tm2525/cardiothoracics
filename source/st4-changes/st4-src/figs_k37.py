"""Cannula, clamp, vent and cardioplegia maps for the page k37 (1 January 2027).

Every map uses the same drawing of the heart and the same letters, so operations can be compared:
  A arterial return   V venous drainage   X clamp   C cardioplegia into the root   O into the coronary openings
  R retrograde cardioplegia   L vent   B brain perfusion   S caval snares   D duct or lung artery control
MAPS holds one entry per operation: (height of the drawing, parts to draw, key lines).
To add one: pick parts from PARTS, write its key lines, and place it with '!fig cn_<name> | caption'."""
from figs import svg, E

W = 480
COL = {'A': '#c62828', 'V': '#1f5fbf', 'X': '#222b36', 'C': '#1b7f3b', 'O': '#1b7f3b', 'R': '#6a3fa0',
       'L': '#00798c', 'B': '#b36b00', 'S': '#a04a13', 'D': '#8a3b6b'}
NAME = {'A': 'Arterial', 'V': 'Venous', 'X': 'Clamp', 'C': 'Cardioplegia, root', 'O': 'Cardioplegia, ostia',
        'R': 'Cardioplegia, retrograde', 'L': 'Vent', 'B': 'Brain', 'S': 'Snares', 'D': 'Control'}
ART, VEN, PUL, MUS, ATR, INK = '#f0a79d', '#a9c1ea', '#c3cfee', '#f5d9d0', '#c9d6f0', '#6b5a57'


def _tube(d, w, c, o=1):
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 3}" stroke-linejoin="round" opacity="{o}"/>'
            f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" opacity="{o}"/>')


def _shape(d, c):
    return f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'


def _say(x, y, s, size=15, bold=False, anchor='start', col=None):
    st = f'font-size:{size}px' + (';font-weight:700' if bold else '') + (f';fill:{col}' if col else '')
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="f-t" style="{st}">{E(s)}</text>'


def _badge(k, x, y, r=13):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{COL[k]}" stroke="#fff" stroke-width="2"/>'
            f'<text x="{x}" y="{y + 5.5}" text-anchor="middle" style="font:700 15px sans-serif;fill:#fff">{k}</text>')


def _can(k, d, badge, w=7):
    """A cannula or line: coloured tube with a pale core, and its letter."""
    return (f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w + 3}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{COL[k]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
            + _badge(k, *badge))


def _tip(k, x, y):
    return f'<circle cx="{x}" cy="{y}" r="6" fill="{COL[k]}" stroke="#fff" stroke-width="2"/>'


def _bar(x1, y1, x2, y2, c='X', w=8):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-width="{w + 4}" stroke-linecap="round"/>'
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{COL[c]}" stroke-width="{w}" stroke-linecap="round"/>')


ASC = 'M226 262 C212 236 200 206 200 172 C200 128 232 108 264 112 C302 117 318 146 318 190'


def _base(h, duct=False, lsvc=False):
    groin = h > 430
    b = ''
    # behind the heart: descending aorta, IVC, groin vessels
    if groin:
        b += _tube('M168 320 L168 462 C168 488 182 500 184 580', 20, VEN) + _tube('M168 462 C190 500 318 490 322 580', 15, VEN)
        b += _tube('M318 186 L318 340 C318 400 262 400 258 456 C250 500 150 490 144 580', 15, ART)
        b += _tube('M258 452 C262 500 360 490 364 580', 15, ART) + _tube('M318 186 L318 340 C318 400 262 400 258 456', 24, ART)
        b += f'<path d="M70 528 C120 508 150 540 172 560" class="f-dash"/><path d="M436 528 C390 508 360 540 336 560" class="f-dash"/>'
        b += _say(62, 520, 'Right groin', 13, anchor='middle') + _say(432, 520, 'Left groin', 13, anchor='middle')
    else:
        b += _tube(f'M168 320 L168 {h}', 20, VEN) + _tube(f'M318 186 L318 {h}', 24, ART)
    # lung arteries, veins and left atrium behind
    b += _tube('M282 212 L128 212', 18, PUL) + _tube('M280 208 L392 190', 18, PUL)
    b += _tube('M140 246 L92 240', 13, ART) + _tube('M330 262 L398 250', 13, ART) + _tube('M330 292 L398 296', 13, ART)
    if lsvc:
        b += _tube('M352 96 L352 250 C352 300 300 340 230 338', 13, VEN)
    if duct:
        b += _tube('M296 204 C312 198 318 196 322 200', 13, '#d9b3c8')
    # arch branches
    b += _tube('M218 128 L196 82 C186 62 150 82 64 96', 14, ART) + _tube('M197 84 L190 18', 12, ART)
    b += _tube('M252 112 L250 18', 12, ART) + _tube('M288 122 L304 84 C312 66 340 82 420 96', 13, ART)
    b += _tube('M134 62 L134 250', 24, VEN)
    b += _shape('M332 234 C356 226 366 244 352 262 C342 272 326 262 324 250 Z', MUS)
    b += _tube(ASC, 32, ART)
    # heart
    b += _shape('M196 262 C232 240 300 236 334 268 C364 304 374 360 346 386 C300 402 222 388 176 350 C160 326 172 280 196 262 Z', MUS)
    b += f'<ellipse cx="262" cy="298" rx="15.5" ry="8" fill="{PUL}" stroke="{INK}" stroke-width="1.6"/>' + _tube('M262 299 C258 262 264 236 282 212', 28, PUL)
    b += _shape('M132 222 C160 214 190 226 204 246 C212 262 200 272 196 284 C192 318 186 346 168 352 C130 352 110 318 110 284 C110 256 116 232 132 222 Z', ATR)
    b += '<path d="M218 262 C204 288 200 330 214 372" fill="none" stroke="#b3382c" stroke-width="3"/>'
    b += '<path d="M292 250 C306 280 322 320 340 376" fill="none" stroke="#b3382c" stroke-width="3"/>'
    return b


def _side_graft(x, y):
    return f'<rect x="{x - 9}" y="{y - 2}" width="18" height="30" rx="3" fill="#fff" stroke="{INK}" stroke-width="2"/>'


def _replace(d, w=32):
    return (f'<path d="{d}" fill="none" stroke="#f7f7f2" stroke-width="{w}"/>'
            f'<path d="{d}" fill="none" stroke="#7f8a94" stroke-width="{w}" stroke-dasharray="2 5"/>')


PARTS = {
    # replaced by graft (drawn first)
    'g_asc': lambda: _replace('M208 226 C202 206 200 190 200 172 C200 158 204 146 211 136'),
    'g_ascc': lambda: _replace('M208 226 C203 210 200 198 200 180'),  # stops below the clamp
    'g_root': lambda: _replace('M222 256 C209 230 201 212 200 192'),
    'g_hemi': lambda: _replace('M208 226 C202 206 200 190 200 172 C200 142 222 122 246 116'),
    'g_arch': lambda: _replace('M208 226 C202 206 200 190 200 172 C200 128 232 108 264 112 C302 117 318 146 318 190'),
    # arterial
    'A_asc': lambda: _can('A', 'M274 148 L214 141', (286, 149)) + _tip('A', 211, 140),
    'A_arch': lambda: _can('A', 'M282 158 L256 120', (286, 166)) + _tip('A', 254, 117),
    'A_ax': lambda: _side_graft(104, 92) + _can('A', 'M104 118 L104 146 L64 156', (52, 160)),
    'A_inn': lambda: _side_graft(186, 60) + _can('A', 'M170 74 L96 44', (84, 40)),
    'A_true': lambda: _can('A', 'M262 168 C236 176 214 176 202 168 L204 148', (274, 166)) + _tip('A', 205, 146),
    'A_fem': lambda: _can('A', 'M88 566 L143 560 L144 520', (76, 566)) + _tip('A', 145, 516),
    'A_femL': lambda: _can('A', 'M418 566 L364 560 L362 520', (430, 566)) + _tip('A', 361, 516),
    'A_duct': lambda: _can('A', 'M414 216 L296 206', (426, 218)) + _tip('A', 294, 206),
    'A_root_graft': lambda: _can('A', 'M262 166 L208 178', (272, 166)) + _tip('A', 206, 179),
    # venous
    'V_two': lambda: _can('V', 'M62 262 L150 250 C166 262 168 300 168 392', (52, 264), 9) + ''.join(
        f'<circle cx="{x}" cy="{y}" r="2.6" fill="#fff"/>' for x, y in ((163, 276), (166, 292), (168, 308), (168, 372), (168, 386))),
    'V_ra': lambda: _can('V', 'M62 262 L154 286', (52, 264), 9) + _tip('V', 156, 287),
    'V_svc': lambda: _can('V', 'M62 196 L134 168 L134 120', (52, 200), 8) + _tip('V', 134, 117),
    'V_svc_high': lambda: _can('V', 'M62 128 L128 84', (52, 134), 8) + _tip('V', 132, 82),
    'V_ivc': lambda: _can('V', 'M62 330 L150 326 L168 384', (52, 332), 8) + _tip('V', 168, 388),
    'V_fem': lambda: _can('V', 'M224 566 L184 560 C180 500 168 480 168 440 L164 300 C160 250 140 220 134 150', (238, 566), 8) + _tip('V', 134, 147),
    'V_femRA': lambda: _can('V', 'M224 566 L184 560 C180 500 168 480 168 440 L164 290', (238, 566), 8) + _tip('V', 164, 287),
    'V_femL': lambda: _can('V', 'M276 566 L320 560 C316 500 180 500 168 440 L164 300 C160 250 140 220 134 150', (262, 566), 8) + _tip('V', 134, 147),
    'V_jug': lambda: _can('V', 'M62 30 L134 36 L134 110', (50, 30), 8) + _tip('V', 134, 113),
    # clamps
    'X_asc': lambda: _bar(176, 184, 228, 172) + _badge('X', 246, 177),
    'X_bev': lambda: _bar(174, 172, 234, 142) + _badge('X', 246, 156),
    'X_open': lambda: (f'<line x1="184" y1="183" x2="232" y2="172" stroke="{COL["X"]}" stroke-width="5" stroke-dasharray="6 5"/>'
                       + _badge('X', 246, 177)),
    'X_graft': lambda: _bar(176, 184, 228, 172) + _badge('X', 246, 177),
    # cardioplegia
    'C': lambda: _can('C', 'M176 206 L212 227', (166, 201), 5) + _tip('C', 213, 229),
    'O': lambda: _can('O', 'M176 204 L214 240 M194 220 L232 243', (166, 198), 4) + _tip('O', 214, 243) + _tip('O', 234, 246),
    'R': lambda: _can('R', 'M62 298 L128 296 C160 300 176 318 184 326', (52, 298), 5)
        + f'<path d="M184 326 C220 348 280 346 318 312" fill="none" stroke="{COL["R"]}" stroke-width="4" stroke-dasharray="3 5"/>',
    # vents
    'L_rspv': lambda: _can('L', 'M62 230 L104 241', (52, 228), 5)
        + f'<path d="M104 241 C170 250 240 262 312 348" fill="none" stroke="{COL["L"]}" stroke-width="4" stroke-dasharray="3 5"/>' + _tip('L', 314, 350),
    'L_root': lambda: _can('L', 'M176 212 L208 218', (166, 210), 5) + _tip('L', 210, 219),
    'L_pa': lambda: _can('L', 'M414 228 L282 232', (426, 228), 5) + _tip('L', 279, 232),
    'L_apex': lambda: _can('L', 'M414 388 L350 372 L326 336', (426, 392), 5) + _tip('L', 325, 334),
    'L_laa': lambda: _can('L', 'M414 228 L350 246', (426, 226), 5) + _tip('L', 347, 247),
    'L_asd': lambda: _can('L', 'M62 230 L140 262', (52, 228), 5) + _tip('L', 142, 263),
    # brain
    'B_inn': lambda: _bar(200, 110, 222, 98, 'B', 7) + _badge('B', 226, 84),
    'B_lcca': lambda: _can('B', 'M322 40 L254 60', (334, 38), 5) + _tip('B', 251, 61),
    'B_lsa': lambda: _can('B', 'M376 52 L330 78', (388, 48), 5) + _tip('B', 327, 79),
    'B_rcp': lambda: _can('B', 'M62 128 L134 128 L134 96', (52, 128), 6) + _tip('B', 134, 93),
    # snares and control
    'S_both': lambda: _bar(118, 200, 150, 200, 'S', 5) + _bar(152, 356, 184, 356, 'S', 5) + _badge('S', 100, 212, 11) + _badge('S', 202, 366, 11),
    'S_ivc': lambda: _bar(152, 356, 184, 356, 'S', 5) + _badge('S', 202, 366, 11),
    'D_pas': lambda: _bar(178, 200, 178, 224, 'D', 5) + _bar(352, 186, 354, 206, 'D', 5) + _badge('D', 372, 172),
    'D_duct': lambda: _bar(304, 190, 308, 214, 'D', 5) + _badge('D', 340, 218),
    'D_graft': lambda: '<path d="M304 84 C284 150 300 210 312 296" fill="none" stroke="#b3382c" stroke-width="5"/>' + _bar(284, 176, 304, 172, 'D', 6) + _badge('D', 350, 172),
    'veins': lambda: ''.join(f'<path d="{d}" fill="none" stroke="#3a66b0" stroke-width="6"/><path d="{d}" fill="none" stroke="{COL["C"]}" stroke-width="2.5" stroke-dasharray="4 4"/>'
                             for d in ('M212 206 C176 250 196 330 214 372', 'M206 196 C246 236 330 262 362 322')),
}


def _wrap(s, n):
    out, cur = [], ''
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return out + [cur]


def _key(y, rows):
    """Key under the drawing. A row is (letter, text) or (letter, text, heading)."""
    b = ''
    for row in rows:
        k, s = row[:2]
        head = (row[2] if len(row) > 2 else NAME[k]) + ':'
        b += _badge(k, 26, y + 9, 12)
        if len(head) * 1.15 + len(s) < 44:
            ls = [s]
        else:
            ls = [''] + _wrap(s, 49)
        b += (f'<text x="48" y="{y + 15}" class="f-t" style="font-size:18px"><tspan style="font-weight:700">{E(head)}</tspan> {E(ls[0])}</text>')
        for ln in ls[1:]:
            y += 22
            b += _say(48, y + 15, ln, 18)
        y += 32
    return b, y


def _map(h, parts, rows, **kw):
    b = f'<clipPath id="c{h}"><rect x="0" y="0" width="{W}" height="{h}"/></clipPath><g clip-path="url(#c{h})">' + _base(h, **kw)
    b += ''.join(PARTS[p]() for p in sorted(parts, key=lambda p: p[0] != 'g')) + '</g>'
    k, y = _key(h + 8, rows)
    return svg(y + 4, b + k, W)


S, G = 416, 584
CLR = 'X', 'Distal ascending aorta, between the A and C sites'
TWO = 'V', 'One two-stage cannula, right atrium into the IVC'
BIC = 'V', 'Two cannulas, one in the SVC and one in the IVC'
RSP = 'L', 'Right upper lung vein, through the mitral valve into the LV'
RET = 'R', 'Through the right atrium into the coronary sinus'
SNA = 'S', 'Both cavae, so the right atrium can be opened dry'
ROOT = 'C', 'Needle in the front of the ascending aorta, below the clamp; also the root vent'

MAPS = {
 # aorta
 'ascending': (S, ['g_ascc', 'A_arch', 'V_two', 'X_bev', 'C', 'R', 'L_rspv'], [
     ('A', 'High: proximal arch, or the right axillary artery'), TWO, ('X', 'Angled, just below the innominate artery'),
     ('C', 'Root first if the valve is competent; ostia once open'), RET, RSP]),
 'root': (S, ['g_root', 'A_asc', 'V_two', 'X_asc', 'O', 'R', 'L_rspv'], [
     ('A', 'Distal ascending aorta if healthy; if not, axillary or femoral'), TWO, ('X', 'Distal ascending aorta, above the part replaced'),
     ('O', 'Hand-held into each opening once the aorta is open'), RET, RSP]),
 'hemiarch': (S, ['g_hemi', 'A_ax', 'V_two', 'X_open', 'O', 'R', 'L_rspv', 'B_inn'], [
     ('A', 'Right axillary artery through an 8 mm side graft'), TWO, ('X', 'On while cooling, off for the open distal join'),
     ('O', 'Into each opening once the aorta is open'), RET, RSP,
     ('B', 'Clamp the innominate: the axillary line then feeds the brain')]),
 'arch': (S, ['g_arch', 'A_ax', 'V_svc', 'V_ivc', 'O', 'R', 'L_rspv', 'B_inn', 'B_lcca', 'B_lsa'], [
     ('A', 'Right axillary side graft; then the side arm of the arch graft'), ('V', 'Two cannulas as drawn, or one two-stage'),
     ('O', 'Into each opening once the aorta is open'), RET, RSP,
     ('B', 'Innominate clamped, plus a catheter in the left carotid; left subclavian too in some')]),
 'typea': (G, ['g_hemi', 'A_ax', 'A_fem', 'V_two', 'X_open', 'O', 'R', 'L_rspv', 'B_inn'], [
     ('A', 'First choice right axillary. Femoral if crashing, into the true lumen'), ('V', 'Right atrium; femoral vein if unstable or ruptured'),
     ('X', 'Dashed: some clamp while cooling, some never clamp'), ('O', 'Only into openings that are not dissected'), RET, RSP,
     ('B', 'Clamp the innominate at arrest; add the left carotid if needed')]),
 'truelumen': (S, ['A_true', 'V_two', 'R', 'L_rspv', 'S_dummy'], []),
 'dhca_desc': (G, ['A_femL', 'V_femL', 'L_apex', 'A_ax'], [
     ('A', 'Femoral or axillary, by where the aorta is clean'), ('V', 'Long femoral cannula, tip in the right atrium or SVC'),
     ('L', 'LV apex or left lung vein: the front of the heart is out of reach'),
     ('C', 'Hard to give from this side: a potassium bolus just before arrest may help', 'Cardioplegia')]),
 'porcelain': (S, ['g_asc', 'A_ax', 'V_svc', 'V_ivc', 'R', 'L_rspv', 'B_inn'], [
     ('A', 'Right axillary side graft: nothing touches the aorta'), BIC, RET, ('L', 'Right upper lung vein, in before cooling'),
     ('B', 'Clamp the innominate during the arrest')]),
 'iatrogenic': (S, ['A_ax', 'V_two', 'R', 'L_rspv', 'X_open'], [
     ('A', 'Out of the aorta, into the right axillary artery'), ('V', 'Leave it: use it to give volume if the pump is off'),
     ('X', 'Keep space ready: clamp if the heart distends or fibrillates'), ('R', 'Coronary sinus: the root may be dissected'), RSP]),
 # valves
 'avr': (S, ['A_arch', 'V_two', 'X_bev', 'C', 'R', 'L_rspv'], [
     ('A', 'Distal ascending aorta or proximal arch'), TWO, ('X', 'High, leaving room for the aortotomy'), ROOT, RET, RSP]),
 'avr_ar': (S, ['A_arch', 'V_two', 'X_bev', 'O', 'R', 'L_rspv'], [
     ('A', 'Distal ascending aorta or proximal arch'), TWO, ('X', 'Be ready to clamp before the heart fibrillates'),
     ('O', 'Into each opening after the aorta is opened. Not into the root'), ('R', 'In and checked before the clamp: it arrests the heart'),
     ('L', 'Right upper lung vein, in early: the leak fills the LV')]),
 'mitral': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'R', 'S_both'], [
     ('A', 'Distal ascending aorta'), BIC, CLR, ROOT, RET, ('S', 'Tighten if the right atrium is opened (transseptal, tricuspid)')]),
 'minimitral': (G, ['A_fem', 'V_fem', 'V_jug', 'X_asc', 'C', 'L_rspv'], [
     ('A', 'Femoral artery; see the wire in the descending aorta on TOE'), ('V', 'Femoral vein, tip in the SVC. Add the jugular if drainage is poor'),
     ('X', 'Through a separate stab in the chest wall, or an aortic balloon'), ('C', 'Long root needle, which also vents'), RSP]),
 'miniavr': (G, ['A_asc', 'A_fem', 'V_femRA', 'X_asc', 'C', 'R', 'L_rspv'], [
     ('A', 'Hemisternotomy: aorta. Right anterior thoracotomy: often femoral'), ('V', 'Right atrial appendage, or femoral vein if out of reach (drawn)'),
     CLR, ROOT, ('R', 'Steeper angle: check on TOE, or place by the jugular first'), RSP]),
 'double': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'O', 'R', 'L_rspv', 'S_both'], [
     ('A', 'Distal ascending aorta; peripheral if a redo'), BIC, CLR, ('O', 'Into each opening once the aorta is open'),
     ('R', 'Often placed under vision with the right atrium open'), RSP, SNA]),
 'tricuspid': (S, ['A_asc', 'V_svc', 'V_ivc', 'S_both'], [
     ('A', 'Distal ascending aorta'), ('V', 'SVC and IVC, each well away from the atrial cut'),
     ('S', 'Both cavae tight, so no air enters the venous line'),
     ('X', 'None if beating, once a PFO is ruled out. If arrested: clamp and root needle, as for the mitral valve', 'Clamp and cardioplegia')]),
 'pvr': (S, ['A_asc', 'V_svc', 'V_ivc', 'S_both'], [
     ('A', 'Ascending aorta; groin or axilla first if the conduit is stuck to bone'), BIC, ('S', 'If the right atrium is opened'),
     ('X', 'None if beating. With a hole between the two sides: clamp, root needle and both snares', 'Clamp and cardioplegia')]),
 'ross': (S, ['A_arch', 'V_svc', 'V_ivc', 'X_bev', 'O', 'L_rspv'], [
     ('A', 'High: distal ascending aorta or proximal arch'), BIC, ('X', 'High on the ascending aorta'),
     ('O', 'Into the openings if the valve leaks; root first if not'), RSP]),
 'maze': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'R', 'S_both'], [
     ('A', 'Distal ascending aorta'), ('V', 'Cannulate the cavae clear of the ablation lines'), ('X', 'On before the left atrium is opened'),
     ROOT, RET, SNA]),
 'endocarditis': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'O', 'R', 'S_both'], [
     ('A', 'Distal ascending aorta'), BIC, CLR, ('O', 'Into each opening, because a damaged valve leaks'), RET, SNA]),
 # coronary and its complications
 'cabg': (S, ['veins', 'A_asc', 'V_two', 'X_asc', 'C', 'R'], [
     ('A', 'Distal ascending aorta, near the innominate; scan for calcium'), TWO, ('X', 'Leave room for the vein graft joins'),
     ('C', 'Root needle, then down each finished vein graft (green dashes)'), ('R', 'Add for tight left main or right coronary disease')]),
 'cabgavr': (S, ['veins', 'A_asc', 'V_two', 'X_asc', 'O', 'R', 'L_rspv'], [
     ('A', 'Distal ascending aorta or proximal arch'), TWO, CLR, ('O', 'Root first if no leak; ostia if it leaks; then down the grafts'), RET, RSP]),
 'cabgmv': (S, ['veins', 'A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'R'], [
     ('A', 'Distal ascending aorta'), BIC, CLR, ('C', 'Root needle, which also vents; then down the grafts'), RET]),
 'vsr': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'R', 'L_rspv', 'S_both'], [
     ('A', 'Distal ascending aorta'), BIC, CLR, ROOT, RET, RSP, ('S', 'Both cavae: the right side may need opening')]),
 # other adult
 'myectomy': (S, ['A_asc', 'V_two', 'X_asc', 'C', 'R', 'L_rspv'], [
     ('A', 'Distal ascending aorta'), ('V', 'One two-stage, or two if the mitral valve may need work'), ('X', 'Leave room for a low aortotomy'),
     ROOT, ('R', 'Thick muscle: give both ways'), RSP]),
 'redo': (G, ['A_ax', 'A_fem', 'V_femRA', 'R', 'D_graft'], [
     ('A', 'Axillary if arch work or a dirty aorta; femoral for speed'), ('V', 'Femoral vein, tip in the right atrium'),
     RET, ('D', 'Find it, then clamp it, or leave it open and cool', 'Working LIMA')]),
 'myxoma': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'S_both'], [
     ('A', 'Distal ascending aorta'), ('V', 'Straight into each cava. Do not handle the atrium'), ('X', 'On before the heart is moved'),
     ('C', 'Root needle, then vent through it. Never a lung vein vent'), SNA]),
 'embolectomy': (S, ['A_asc', 'V_svc', 'V_ivc'], [
     ('A', 'Ascending aorta, fast; groin if quicker'), ('V', 'Right atrium if crashing, then both cavae; keep off clot in the atrium'),
     ('X', 'None: the heart keeps beating. Clamp and root needle only to close a PFO', 'Clamp and cardioplegia')]),
 'pea': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'L_rspv'], [
     ('A', 'Ascending aorta'), ('V', 'Both cavae; the SVC is then freed right up to the azygos'), ('X', 'Before the circulatory arrest'),
     ROOT, ('L', 'Two: right upper lung vein, and the root needle')]),
 'cavatumour': (S, ['A_asc', 'V_ra', 'X_asc', 'C', 'D_none'], []),
 'lvad': (S, ['A_asc', 'V_two', 'L_apexpump'], []),
 'transplant': (S, ['A_arch', 'V_svc_high', 'V_ivc', 'X_bev', 'L_rspv', 'S_both'], [
     ('A', 'High on the ascending aorta or arch, beyond the new join'), ('V', 'High SVC and low IVC, leaving a cuff to sew'),
     ('X', 'High on the recipient aorta'), ('L', 'Through the new left atrium, by the right upper lung vein'), ('S', 'Outside the cannulation sites')]),
 'donor': (S, ['C_donor', 'X_bev', 'L_laa', 'D_donor'], []),
 'lungtx': (S, ['A_asc', 'V_ra'], [
     ('A', 'Ascending aorta through a clamshell'), ('V', 'Right atrium; or both lines in the groin'),
     ('X', 'None: the heart keeps beating', 'Clamp and cardioplegia')]),
 # children
 'asd': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'S_both'], [
     ('A', 'Distal ascending aorta'), BIC, CLR, ROOT, SNA]),
 'vsd': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'L_rspv', 'S_both'], [
     ('A', 'Distal ascending aorta; tie a duct as bypass starts'), BIC, CLR, ROOT, RSP, SNA]),
 'warden': (S, ['A_asc', 'V_svc_high', 'V_ivc', 'X_asc', 'C', 'S_both'], [
     ('A', 'Ascending aorta'), ('V', 'Very high SVC or innominate vein, above the odd lung veins; and IVC'), CLR, ROOT, SNA]),
 'fallot': (S, ['A_asc', 'V_svc', 'V_ivc', 'X_asc', 'C', 'L_rspv', 'S_both'], [
     ('A', 'Distal ascending aorta'), BIC, CLR, ROOT, RSP, SNA]),
 'switch': (S, ['A_arch', 'V_svc', 'V_ivc', 'X_bev', 'C', 'L_rspv', 'D_duct'], [
     ('A', 'As far along as possible: both great arteries are cut'), BIC, ('X', 'High, just below the arterial cannula'),
     ('C', 'Root; time a dose just before the coronaries are moved'), ('L', 'Left atrium'), ('D', 'Tie and divide the duct as bypass starts')]),
 'truncus': (S, ['A_arch', 'V_svc', 'V_ivc', 'X_bev', 'C', 'R', 'L_rspv', 'D_pas'], [
     ('A', 'Distal, at the base of the innominate'), BIC, ('X', 'As far along the trunk as possible'), ('C', 'Root, if the trunk valve is competent'),
     ('R', 'If the trunk valve leaks'), RSP, ('D', 'Snare both lung arteries the moment bypass starts')]),
 'tapvd': (S, ['A_asc', 'V_ra', 'X_asc', 'C', 'D_duct'], [
     ('A', 'Ascending aorta'), ('V', 'One in the right atrium, or one in each cava'), CLR, ROOT, ('D', 'Tie the duct as bypass starts')]),
 'iaa': (S, ['A_asc', 'A_duct', 'V_svc', 'V_ivc', 'D_pas', 'X_asc', 'C', 'B_inn'], [
     ('A', 'Two: ascending aorta, and the lung trunk to feed the duct'), ('V', 'Both cavae if a VSD is closed; if not, right atrium'),
     ('D', 'Snare both lung arteries, so flow goes down the duct'), ('X', 'On, with cardioplegia, before the arrest'), ROOT, ('B', 'Through the innominate, or full arrest')]),
 'norwood': (S, ['A_inn', 'V_ra', 'B_none', 'D_duct'], []),
 'glenn': (S, ['A_asc', 'V_svc_high', 'V_ra'], [
     ('A', 'Ascending aorta'), ('V', 'High SVC, above the cut; and the right atrium')]),
 'fontan': (S, ['A_asc', 'V_svc', 'V_ivc', 'S_ivc'], [
     ('A', 'Ascending aorta'), ('V', 'SVC, and low on the IVC; femoral vein if more room is needed'), ('S', 'IVC, below where it is divided')]),
 'alcapa': (S, ['A_arch', 'V_svc', 'V_ivc', 'X_bev', 'C', 'L_rspv', 'D_pas'], [
     ('A', 'High, near the innominate'), BIC, ('X', 'High on the ascending aorta'), ('C', 'Root, and then the left coronary opening'), RSP,
     ('D', 'Snare both lung arteries, or cardioplegia runs off into the lungs')]),
}

# ---- maps with something of their own to draw
PARTS.update({
    'S_dummy': lambda: _bar(178, 176, 224, 168, 'S', 5) + _badge('S', 166, 182),
    'D_none': lambda: '<path d="M168 410 L168 372 C168 350 154 344 156 322" fill="none" stroke="#7a5230" stroke-width="13" stroke-linecap="round"/>' + _say(190, 408, 'tumour', 14),
    'L_apexpump': lambda: ('<path d="M352 378 L366 400 C400 410 420 380 408 330 C396 250 330 150 214 176" fill="none" stroke="#fff" stroke-width="15"/>'
                           '<path d="M352 378 L366 400 C400 410 420 380 408 330 C396 250 330 150 214 176" fill="none" stroke="#7f8a94" stroke-width="11"/>'
                           '<circle cx="356" cy="384" r="17" fill="#dfe4e8" stroke="#4a545e" stroke-width="2.5"/>' + _say(356, 389, 'pump', 12, True, 'middle', '#222b36')),
    'C_donor': PARTS['C'],
    'D_donor': lambda: _can('D', 'M414 262 L266 262', (426, 262), 6) + _tip('D', 264, 263) + _bar(118, 120, 150, 120, 'S', 5) + _badge('S', 100, 128, 11),
    'B_none': lambda: _bar(238, 92, 262, 92, 'B', 6) + _bar(290, 92, 312, 98, 'B', 6) + _badge('B', 334, 62),
})
MAPS['truelumen'] = (S, MAPS['truelumen'][1], [
    ('A', 'Through a cut in the ascending aorta, into the true lumen, under vision'), ('V', 'Right atrium first: drain to about 30 mmHg, head down'),
    ('S', 'Tapes round the aorta, tightened on the cannula'), RET, ('L', 'Right upper lung vein; keep its line clamped until flow is back')])
MAPS['cavatumour'] = (S, MAPS['cavatumour'][1], [
    ('A', 'Ascending aorta'), ('V', 'Right atrium under TOE, clear of the tumour; or jugular and femoral veins'), ('X', 'On before the circulatory arrest'), ROOT])
MAPS['lvad'] = (S, MAPS['lvad'][1], [
    ('A', 'Distal ascending aorta, leaving room for the outflow graft join'), ('V', 'Right atrium; both cavae if the tricuspid valve or a PFO is done'),
    ('X', 'None: the heart keeps beating. Arrest only for aortic valve work or loose clot in the LV', 'Clamp and cardioplegia')])
MAPS['donor'] = (S, MAPS['donor'][1], [
    ('C', 'Root needle: cold flush once the clamp is on'), ('X', 'High on the ascending aorta or arch'), ('L', 'Left atrial appendage (drawn), or the groove on the right; IVC cut to empty the right side'),
    ('D', 'Cannula in the main lung artery if the lungs are taken too', 'Lung flush'), ('S', 'Tie the SVC')])
MAPS['norwood'] = (S, MAPS['norwood'][1], [
    ('A', 'A 3.5 mm graft on the innominate or right subclavian artery'), ('V', 'One cannula in the right atrium'),
    ('B', 'Same graft feeds the brain: snare the neck vessels (bars)'), ('D', 'Tie the duct as soon as bypass starts'),
    ('C', 'Through the arterial line once the arch is isolated (one team)', 'Cardioplegia')])
_KW = {'switch': {'duct': True}, 'tapvd': {'duct': True}, 'iaa': {'duct': True}, 'norwood': {'duct': True}}


def _make(n):
    def f():
        h, parts, rows = MAPS[n]
        return _map(h, parts, rows, **_KW.get(n, {}))
    return f


for _n in MAPS:
    globals()['cn_' + _n] = _make(_n)


# ---- the whole map, the left chest, and the children's left chest
def cn_sites():
    """Every site on one drawing, with names."""
    b = _base(G) + ''.join(PARTS[p]() for p in ('A_arch', 'A_ax', 'A_femL', 'V_svc', 'V_ivc', 'V_femRA', 'X_asc', 'C', 'R', 'L_rspv', 'L_pa', 'L_apex', 'B_lcca'))
    k, y = _key(G + 8, [('A', 'Aorta, right axillary or femoral artery'), ('V', 'Right atrium, SVC and IVC, or femoral vein'),
                        ('X', 'Ascending aorta, below A and above C'), ('C', 'Aortic root; the same needle vents'),
                        ('O', 'By hand into the left and right coronary openings (not drawn here)'), RET,
                        ('L', 'Right upper lung vein, root, lung artery or LV apex'), ('B', 'Axillary line with the innominate clamped; left carotid catheter'),
                        ('S', 'Tape round each cava (not drawn here)')])
    return svg(y + 4, b + k, W)


def _desc(extra, rows, top, h=520):
    """Left chest view: arch, descending and abdominal aorta with its branches, left atrium."""
    b = _tube('M110 190 C104 120 130 72 182 72 C236 74 256 110 256 160 L256 470 C254 492 206 486 200 515', 30, ART)
    b += _tube('M256 462 C262 490 312 486 318 515', 20, ART) + _tube('M150 80 L142 36', 13, ART) + _tube('M184 72 L184 36', 12, ART) + _tube('M222 86 L236 42', 13, ART)
    for y, n in ((330, 'coeliac'), (356, 'superior mesenteric')):
        b += _tube(f'M262 {y} L306 {y + 6}', 9, ART) + _say(232, y + 8, n, 13, anchor='end')
    b += _tube('M250 384 L204 392', 9, ART) + _tube('M262 384 L306 392', 9, ART) + _say(196, 399, 'kidneys', 13, anchor='end')
    b += _shape('M88 190 C130 176 186 190 200 222 C216 262 190 300 150 306 C100 304 74 236 88 190 Z', MUS) + _tube('M190 232 L232 236', 13, ART)
    b += _say(140, 250, 'heart', 14, anchor='middle', col='#4a3a37')
    b += extra
    k, y = _key(h + 8, rows)
    return svg(y + 4, _say(12, 20, top, 13) + b + k, W)


def cn_taaa():
    e = _replace('M256 172 L256 452', 30)
    e += _can('V', 'M62 340 L150 340 L214 236', (50, 340), 8) + _tip('V', 216, 234)
    e += _can('A', 'M414 500 L330 500 L314 496', (428, 500), 8) + _tip('A', 311, 494)
    e += _bar(234, 146, 282, 146) + _badge('X', 304, 142) + _bar(234, 290, 282, 290) + _badge('X', 304, 288)
    e += _can('D', 'M430 322 L300 334 M430 322 L300 360', (440, 322), 4)
    return _desc(e, [('V', 'Left atrium through the left lower lung vein: red blood, usually no oxygenator'),
                     ('A', 'Femoral artery, or the aorta below the repair'),
                     ('X', 'One beyond the left subclavian, one lower; move the lower one down as each join is done'),
                     ('D', 'Branch lines feed the gut; cold fluid goes to the kidneys', 'Organ lines')], 'From the left side. The heart keeps beating: no cardioplegia.')


def cn_coarct():
    b = _tube('M110 220 C104 130 130 82 182 82 C232 84 250 112 252 150', 28, ART) + _tube('M252 190 L252 350', 28, ART) + _tube('M252 146 L252 196', 11, ART)
    b += _tube('M150 90 L140 24', 13, ART) + _tube('M184 82 L184 24', 12, ART) + _tube('M222 96 L250 30', 13, ART)
    b += _tube('M240 196 C214 204 196 216 176 236', 9, '#d9b3c8') + _say(120, 254, 'duct, tied', 14)
    b += _bar(164, 50, 262, 118) + _badge('X', 284, 124) + _bar(230, 232, 276, 232) + _badge('X', 298, 232)
    b += _say(290, 176, 'narrow part, cut out', 14)
    k, y = _key(360, [('X', 'Upper: across the arch, taking the subclavian and part of the left carotid. Lower: descending aorta')])
    return svg(y + 42, b + k + _say(14, y + 10, 'No bypass and no cardioplegia.', 17, True) + _say(14, y + 30, 'Keep the clamp on for under 20 to 30 minutes.', 17, True), W)
