"""Pictures for the imaging pages k31 to k35 (1 January 2027).
CT slices: cut from the two 3D Slicer sample scans already in the app (hilum/data/x_rct.json and x_rcl.json), windowed, cropped and labelled.
The licence is in ctimg/LICENSE-3DSlicer-sample-scan.txt. ctimg/imgs.py makes the slices. Everything else here is an original drawing."""
import base64, os
from html import escape as E
from figs import svg, T, box, arrow, line

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ctimg')
Y = '#ffd75e'


def _im(n, x=0, y=0, s=600):
    b = base64.b64encode(open(os.path.join(D, n + '.webp'), 'rb').read()).decode()
    return f'<image x="{x}" y="{y}" width="{s}" height="{s}" href="data:image/webp;base64,{b}"/>'


def _lb(x, y, t, fs=18, anchor='middle', col=Y):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" style="font:700 {fs}px var(--sans);fill:{col};stroke:#000;stroke-width:4px;'
            f'paint-order:stroke;stroke-linejoin:round">{E(t)}</text>')


def _ct(n, labs, marks='', fs=18, k=1, x=0, y=0):
    """labs: (text, x, y) on the spot, or (text, x, y, tx, ty) with a line to the target. Positions in 600 px image space."""
    s = _im(n, x, y, 600 * k)
    for l in labs:
        lx, ly = x + l[1] * k, y + l[2] * k
        if len(l) > 3:
            s += f'<line x1="{lx:g}" y1="{ly - 6:g}" x2="{x + l[3] * k:g}" y2="{y + l[4] * k:g}" style="stroke:{Y};stroke-width:2"/><circle cx="{x + l[3] * k:g}" cy="{y + l[4] * k:g}" r="3.5" style="fill:{Y}"/>'
        s += _lb(lx, ly, l[0], fs)
    return s + marks


def _one(n, labs, marks='', fs=18):
    return lambda: svg(600, _ct(n, labs, marks, fs), 600)


def _dash(d, col=Y, w=2.5):
    return f'<path d="{d}" style="fill:none;stroke:{col};stroke-width:{w};stroke-dasharray:7 5"/>'


def _probe(x=300, t='probe'):
    return f'<path d="M{x - 16} 0 L{x + 16} 0 L{x} 20 Z" style="fill:{Y}"/>'


# ---------------------------------------------------------------- k31: echo planes cut through a real heart
im_plax = _one('plax', [('RV outflow', 190, 60, 300, 140), ('Septum', 150, 232), ('LV', 190, 318), ('Aortic root', 480, 100, 420, 170), ('LA', 470, 262),
                        ('Mitral valve', 340, 450, 368, 275), ('Descending aorta', 470, 470, 488, 375), ('Inferolateral wall', 180, 440, 220, 385), ('Apex', 40, 400, 55, 345)], _probe())
im_psav = _one('psav', [('RA appendage', 165, 215), ('RA', 115, 335), ('Aortic valve', 310, 300), ('RV outflow, PA', 385, 200), ('LA', 300, 445), ('Left main', 500, 300, 420, 350), ('Atrial septum', 110, 520, 205, 388), ('Descending aorta', 480, 590, 378, 560)], _probe())
im_pspm = _one('pspm', [('RV', 110, 250), ('LV', 275, 240), ('Anteroseptal', 190, 150, 235, 150), ('Anterior', 400, 80, 345, 120), ('Anterolateral', 530, 230, 440, 230), ('Inferolateral', 500, 420, 405, 350),
                        ('Inferior', 330, 460, 300, 365), ('Inferoseptal', 90, 420, 190, 310), ('Papillary muscles', 480, 530, 345, 285)], _probe())
im_a4c = _one('a4c', [('RV', 150, 250), ('LV', 330, 300), ('RA', 150, 460), ('LA', 290, 460), ('Septum', 265, 190), ('Lateral wall', 530, 210, 455, 230), ('Tricuspid', 60, 330, 130, 372),
                      ('Mitral', 480, 360, 380, 395), ('Left lower vein', 500, 420, 450, 450), ('Descending aorta', 490, 560, 405, 525), ('Apex', 440, 40, 385, 35)], _probe(370))
im_a5c = _one('a5c', [('RV', 190, 345), ('LV', 355, 260), ('Septum', 292, 190), ('RA', 205, 470), ('Ascending aorta', 130, 570, 300, 540), ('Aortic root', 480, 530, 340, 460), ('Appendage', 540, 350, 435, 425), ('Papillary muscle', 510, 130, 430, 230)], _probe(345))
im_a3c = _one('a3c', [('LV', 265, 250), ('LA', 325, 490), ('Aorta', 470, 480), ('RV', 440, 330), ('Anteroseptal', 480, 120, 345, 150), ('Inferolateral', 70, 270, 170, 270), ('Mitral', 120, 400, 275, 380),
                      ('Aortic valve', 490, 400, 385, 385), ('Descending aorta', 90, 560, 195, 500)], _probe(240))
im_a2c = _one('a2c', [('LV', 300, 320), ('LA', 300, 435), ('Inferior wall', 110, 200, 230, 210), ('Anterior wall', 520, 200, 440, 190), ('Appendage', 530, 400, 430, 420), ('Mitral', 130, 400, 265, 385), ('Left upper vein', 500, 560, 455, 495), ('Liver', 120, 290)], _probe())
im_ssn = _one('ssn', [('Ascending', 190, 260), ('Arch', 300, 90), ('Descending', 425, 260), ('Right PA', 272, 165), ('LA', 290, 320), ('SVC and RA', 140, 400), ('Left main bronchus', 480, 190, 350, 190),
                      ('Brachiocephalic', 130, 40, 235, 30), ('Left subclavian', 440, 40, 315, 15)], _probe())

# ---------------------------------------------------------------- k32: TOE planes, probe at the top
im_me4c = _one('me4c', [('LA', 280, 90), ('RA', 150, 130), ('LV', 330, 300), ('RV', 150, 290), ('Septum', 265, 380), ('Anterolateral wall', 520, 330, 460, 290), ('Oesophagus', 460, 30, 335, 42),
                        ('Mitral', 500, 210, 385, 195), ('Tricuspid', 60, 245, 135, 210), ('Apex', 440, 570, 380, 535)], _probe(330))
im_me2c = _one('me2c', [('LA', 320, 120), ('LV', 310, 330), ('Appendage', 530, 250, 445, 165), ('Left upper vein', 500, 30, 455, 75), ('Inferior wall', 110, 400, 225, 350), ('Anterior wall', 530, 380, 455, 330), ('Mitral', 120, 140, 265, 190), ('Apex', 420, 560, 310, 560)], _probe(330))
im_melax = _one('melax', [('LA', 315, 90), ('LV', 265, 370), ('Aorta', 455, 110), ('RV outflow', 440, 275), ('Aortic valve', 520, 180, 385, 215), ('A2', 420, 340, 320, 235), ('P2', 110, 190, 235, 205), ('Inferolateral', 70, 340, 165, 340), ('Anteroseptal', 490, 440, 355, 360), ('Descending aorta', 90, 40, 190, 80)], _probe(300))
im_meav = _one('meav', [('LA', 290, 110), ('RA', 120, 250), ('NCC', 262, 232), ('LCC', 345, 232), ('RCC', 305, 325), ('PA', 440, 340), ('RA appendage', 165, 385), ('Left main', 530, 260, 420, 215), ('Atrial septum', 90, 60, 205, 165), ('Left upper vein', 510, 165, 500, 130)], _probe())
im_mebi = _one('mebi', [('LA', 345, 180), ('RA', 280, 340), ('SVC', 530, 275), ('IVC', 130, 230), ('Right PA', 560, 120, 505, 165), ('Atrial septum', 440, 320, 370, 240), ('RA appendage', 500, 420, 430, 340), ('Liver', 50, 340)], _probe())
im_merv = _one('merv', [('LA', 240, 130), ('RA', 90, 250), ('Aortic valve', 300, 285), ('RV', 180, 430), ('RV outflow', 365, 420), ('PA', 445, 230), ('Tricuspid', 60, 400, 135, 320), ('Pulmonary valve', 510, 420, 430, 350)], _probe())
im_measc = _one('measc', [('Right PA', 260, 245), ('Ascending aorta', 270, 380), ('SVC', 175, 285), ('Main PA', 430, 380), ('Left PA', 520, 165), ('Left main bronchus', 505, 260, 385, 180), ('Descending aorta', 515, 60, 440, 75)], _probe(360), 17)
im_tgsax = _one('tgsax', [('RV', 110, 380), ('LV', 275, 400), ('Inferior', 400, 165, 320, 225), ('Inferolateral', 520, 240, 420, 275), ('Anterolateral', 530, 420, 445, 385), ('Anterior', 440, 530, 335, 475), ('Anteroseptal', 120, 530, 215, 430), ('Inferoseptal', 90, 210, 190, 290), ('Liver', 130, 130)], _probe(185))


def im_flip():
    """The same slice as TTE and TOE show it."""
    b = T(150, 24, 'TTE: apex at the top', 'f-h') + T(460, 24, 'TOE: left atrium at the top', 'f-h')
    for n, x in (('a4c', 5), ('me4c', 315)):
        up = n == 'a4c'
        b += _ct(n, [('RV', 150, 250 if up else 340), ('LV', 335, 290 if up else 300), ('RA', 150, 450 if up else 140), ('LA', 290, 470 if up else 90)], '', 18, .49, x, 36)
    b += T(155, 354, 'Probe on the chest wall', 'f-s') + T(465, 354, 'Probe in the oesophagus', 'f-s')
    return svg(366, b, 620)


# ---------------------------------------------------------------- k34: heart CT, top to bottom
im_hc1 = _one('hc126', [('SVC', 215, 260), ('Arch', 340, 300), ('Trachea', 90, 380, 250, 335), ('Oesophagus', 130, 470, 345, 378), ('Sternum', 285, 145)])
im_hc2 = _one('hc115', [('Ascending', 275, 230), ('SVC', 200, 280), ('Carina', 262, 350), ('Descending', 385, 412), ('AP window', 480, 250, 345, 320), ('Azygos', 90, 440, 185, 380)])
im_hc3 = _one('hc101', [('Ascending', 255, 235), ('Main PA', 375, 220), ('Right PA', 255, 322), ('Left PA', 430, 372), ('SVC', 185, 290), ('Left main bronchus', 510, 480, 345, 365), ('Descending', 360, 445), ('Right main bronchus', 110, 470, 185, 375)])
im_hc4 = _one('hc87', [('Root', 275, 245), ('Main PA', 370, 180), ('Left main', 520, 150, 385, 262), ('Appendage', 530, 290, 440, 290), ('LA', 330, 368), ('RA appendage', 80, 180, 205, 190), ('SVC', 190, 300), ('Right upper vein', 90, 440, 120, 360), ('Descending', 350, 465)])
im_hc5 = _one('hc72', [('RA', 180, 250), ('RV outflow', 340, 150), ('Aortic valve', 90, 130, 305, 255), ('LA', 290, 360), ('LV', 455, 270), ('Right lower vein', 90, 540, 150, 420), ('Left lower vein', 500, 510, 415, 435), ('Descending', 350, 460)])
im_hc6 = _one('hc56', [('RV', 290, 170), ('LV', 380, 280), ('RA', 130, 290), ('Septum', 345, 218), ('Lateral wall', 530, 390, 500, 330), ('Mitral', 480, 470, 345, 365), ('Tricuspid', 80, 130, 180, 260), ('Descending', 325, 475), ('Papillary muscle', 500, 70, 450, 290)])
im_hc7 = _one('hc37', [('RV', 250, 190), ('LV', 405, 220), ('Septum', 325, 250), ('RA and IVC', 155, 350), ('Coronary sinus', 420, 500, 280, 355), ('Inferior wall', 510, 460, 400, 350), ('Descending', 310, 455), ('Liver', 32, 320)])
im_rcor = _one('rcor', [('Ascending aorta', 240, 120), ('STJ', 90, 190, 222, 255), ('Sinuses', 290, 290), ('Annulus', 490, 290, 400, 318), ('LV outflow', 405, 385), ('RA', 140, 360), ('PA', 370, 180), ('LV', 480, 440), ('Septum', 320, 530)],
               _dash('M222 255 L318 178') + _dash('M268 372 L400 318'))
im_rsin = _one('rsin', [('NCC', 255, 290), ('LCC', 365, 270), ('RCC', 300, 410), ('LA', 290, 90), ('RA', 80, 250), ('PA', 480, 390), ('Left main', 520, 180, 430, 225), ('RCA origin', 150, 540, 292, 450)])

# ---------------------------------------------------------------- k35: chest CT
def im_windows():
    b = ''
    for i, (n, t, s) in enumerate([('cw_m', 'Soft tissue window', 'Vessels, nodes, pleura, wall'), ('cw_l', 'Lung window', 'Nodules, fissures, airways, air leaks'), ('cw_b', 'Bone window', 'Ribs, sternum, spine, calcium')]):
        y = i * 322
        b += f'<rect x="0" y="{y}" width="330" height="310" fill="#000"/>' + _im(n, 10, y, 310)
        b += T(345, y + 130, t, 'f-h', 'start') + T(345, y + 152, s, 'f-s', 'start')
    b += T(345, 176, 'Level 35, width 330', 'f-s', 'start') + T(345, 498, 'Level -500, width 1,500', 'f-s', 'start') + T(345, 820, 'Level 500, width 1,600', 'f-s', 'start')
    return svg(958, b, 560)


im_cm1 = _one('cm92', [('Trachea', 90, 300, 300, 240), ('Oesophagus', 130, 410, 320, 300), ('Brachiocephalic', 120, 120, 265, 185), ('Left carotid', 480, 190, 328, 200), ('Left subclavian', 500, 290, 352, 245), ('Left brachiocephalic vein', 420, 90, 315, 165), ('Right vein', 90, 200, 230, 180)])
im_cm2 = _one('cm82', [('SVC', 90, 200, 240, 195), ('Arch', 345, 300), ('Trachea', 110, 290, 290, 280), ('Oesophagus', 130, 420, 300, 345), ('Station 3a', 420, 90, 310, 130), ('Station 4R', 90, 110, 266, 235), ('Calcium', 510, 250, 390, 260)])
im_cm3 = _one('cm75', [('Ascending', 290, 190), ('SVC', 90, 170, 230, 210), ('Azygos arch', 90, 350, 232, 280), ('Carina', 292, 310), ('Station 5', 510, 250, 360, 285), ('Station 4L', 500, 380, 332, 285), ('Descending', 350, 400), ('Oesophagus', 130, 460, 305, 360)])
im_cm4 = _one('cm66', [('Ascending', 272, 180), ('Main PA', 352, 240), ('Right PA', 255, 265), ('Left PA', 410, 335), ('SVC', 80, 190, 215, 225), ('Station 7', 130, 440, 283, 322), ('Left main bronchus', 510, 420, 330, 330), ('Right main bronchus', 110, 380, 235, 320), ('Descending', 352, 420)])
im_cm5 = _one('cm60', [('Ascending', 275, 180), ('Main PA', 365, 180), ('Right PA', 220, 275), ('Station 7', 130, 460, 315, 320), ('Station 10L', 490, 210, 370, 312), ('Azygos', 130, 520, 305, 425), ('Oesophagus', 480, 510, 328, 375), ('Bronchus intermedius', 100, 400, 215, 330), ('Left lower artery', 510, 420, 445, 350)], '', 17)
im_cm6 = _one('cm50', [('LA', 300, 290), ('RA', 225, 190), ('Aortic root', 325, 190), ('RV outflow', 385, 120), ('Calcium', 110, 90, 270, 165), ('Descending', 358, 425), ('Left lower vein', 490, 250, 395, 340), ('Right effusion', 90, 450, 170, 560)])
im_cm7 = _one('cm38', [('RV', 350, 90), ('LV', 420, 190), ('RA', 220, 190), ('Oesophagus', 120, 360, 328, 345), ('Azygos', 120, 440, 303, 425), ('Descending', 350, 410), ('Station 8', 480, 330, 355, 345), ('Station 9', 500, 400, 390, 370), ('Right effusion', 90, 500, 150, 570)])
_R, _G, _B = '#ff9f7a', '#8be08b', '#7ac7ff'


def _lobes(n, labs, marks=''):
    return lambda: svg(600, _ct(n, [l for l in labs if len(l) != 4], ''.join(_lb(l[1], l[2], l[0], 20, 'middle', l[3]) for l in labs if len(l) == 4) + marks), 600)


im_cl1 = _lobes('cl82', [('Right upper', 170, 330, _R), ('Left upper', 430, 260, _R), ('Left lower', 430, 420, _B), ('S3', 200, 170), ('S1', 150, 270), ('S2', 150, 385), ('S3', 440, 170), ('S1+2', 450, 335)], _dash('M345 370 Q430 405 520 385', '#fff'))
im_cl2 = _lobes('cl66', [('Right upper', 150, 240, _R), ('Right lower', 150, 400, _B), ('Left upper', 440, 240, _R), ('Left lower', 450, 430, _B), ('S3', 190, 165), ('S6', 200, 375), ('S3', 430, 165), ('S6', 430, 385)], _dash('M75 345 Q150 365 225 322', '#fff') + _dash('M400 325 Q460 360 545 365', '#fff'))
im_cl3 = _lobes('cl50', [('Right middle', 130, 200, _G), ('Right lower', 130, 420, _B), ('Lingula', 480, 210, _R), ('Left lower', 470, 440, _B), ('S5', 190, 155), ('S4', 100, 245), ('S6', 200, 390), ('S4', 450, 270), ('S6', 430, 395)], _dash('M62 315 Q140 290 205 312', '#fff') + _dash('M425 320 Q490 315 560 330', '#fff'))
im_cl4 = _lobes('cl32', [('Right middle', 130, 190, _G), ('Right lower', 110, 340, _B), ('Lingula', 490, 185, _R), ('Left lower', 480, 340, _B), ('S5', 200, 150), ('S7', 300, 345), ('S8', 65, 290), ('S9', 90, 410), ('S10', 235, 430), ('S7+8', 385, 290), ('S9', 530, 400), ('S10', 430, 430)], _dash('M45 240 Q130 215 225 215', '#fff') + _dash('M450 250 Q500 200 540 180', '#fff'))
im_csr = _lobes('csr', [('Right upper', 300, 130, _R), ('Middle', 430, 380, _G), ('Right lower', 230, 440, _B), ('Front', 560, 590), ('Back', 30, 590), ('Diaphragm', 330, 550)])
im_csl = _lobes('csl', [('Left upper', 380, 230, _R), ('Left lower', 190, 400, _B), ('Lingula', 450, 360, _R), ('Front', 560, 590), ('Back', 30, 590), ('Diaphragm', 270, 575), ('Heart and fat', 490, 420, 430, 460)])
im_ccor = _one('ccor', [('Trachea', 130, 140, 302, 210), ('Carina', 130, 330, 312, 245), ('Arch', 350, 175), ('Left PA', 375, 255), ('Azygos', 130, 220, 270, 210), ('Station 7', 300, 290), ('LA', 290, 350), ('Right lower lobe bronchus', 150, 440, 225, 330), ('Right dome', 120, 520), ('Left dome', 470, 545)])


def im_base():
    b = T(150, 22, 'Lung window', 'f-h') + T(465, 22, 'Soft tissue window', 'f-h')
    b += _ct('base', [('Patch at the back', 200, 330, 320, 430)], '', 17, .5, 2, 34) + _ct('basem', [('Fluid', 200, 410, 330, 520), ('Rib', 90, 440, 140, 490), ('Spine', 515, 500)], '', 17, .5, 314, 34)
    return svg(340, b, 616)


def im_nod1():
    b = T(150, 22, 'Axial', 'f-h') + T(465, 22, 'Coronal', 'f-h')
    b += _ct('nod1', [('15 mm', 300, 400, 300, 335)], '', 18, .5, 2, 34) + _ct('nodc', [('Sits on the dome', 250, 340, 325, 465), ('Liver', 300, 570)], '', 18, .5, 314, 34)
    return svg(340, b, 616)


im_nod2 = _one('nod2', [('Nodule, about 8 x 11 mm', 330, 380, 405, 285), ('Vessel', 130, 430, 120, 360), ('Chest wall', 540, 330)])

im_plaxm = _one('plax', [('1 Annulus', 330, 120, 372, 198), ('2 Sinuses', 520, 130, 450, 190), ('3 LV diameter', 130, 440, 290, 318), ('4 LA', 520, 240, 466, 268)],
                ''.join(f'<path d="M{a} {b} L{c} {d}" style="stroke:#7ef0ff;stroke-width:4;stroke-linecap:round"/>' for a, b, c, d in ((366, 200, 436, 233), (391, 144, 456, 200), (285, 247, 304, 356), (456, 222, 472, 319))), 20)


def _quiz(n, pts, mark=''):
    def f():
        b = _im(n)
        for i, (x, y) in enumerate(pts, 1):
            b += f'<circle cx="{x}" cy="{y}" r="17" style="fill:#000;stroke:{Y};stroke-width:2.5"/><text x="{x}" y="{y + 7}" text-anchor="middle" style="font:700 20px var(--sans);fill:{Y}">{i}</text>'
        return svg(600, b + mark, 600)
    return f


qz_psmv = _quiz('psmv', [(50, 220), (160, 235), (290, 270), (240, 520)], _probe())
qz_toe = _quiz('mebi', [(345, 180), (280, 340), (530, 262), (130, 230), (505, 165)], _probe())
qz_ct = _quiz('hc87', [(190, 300), (275, 240), (370, 180), (440, 290), (330, 362), (110, 360), (350, 458)])
qz_mid = _quiz('cm66', [(215, 225), (283, 322), (330, 330), (352, 410), (410, 325)])
qz_calc = _quiz('cm50', [(270, 165), (150, 572)])
qz_nod = _quiz('nod2', [(405, 285)], '')

# ---------------------------------------------------------------- drawings
TR = 'fill:none;stroke:var(--sec);stroke-width:2.6;stroke-linejoin:round'
TF = 'fill:var(--tint);stroke:var(--sec);stroke-width:2.4;stroke-linejoin:round'
RED = 'fill:none;stroke:var(--warn);stroke-width:2.6'


def _p(d, st=TR):
    return f'<path d="{d}" style="{st}"/>'


def _ecg(x, y, w, n=2):
    """Simple ECG of n beats. R wave at the start of each beat."""
    b, d = w / n, f'M{x} {y}'
    for i in range(n):
        o = x + i * b
        d += f' L{o + 4:g} {y} L{o + 8:g} {y - 20} L{o + 12:g} {y + 6} L{o + 15:g} {y} L{o + b * .32:g} {y} Q{o + b * .4:g} {y - 11} {o + b * .48:g} {y} L{o + b * .84:g} {y} Q{o + b * .89:g} {y - 6} {o + b * .94:g} {y} L{o + b:g} {y}'
    return f'<path d="{d}" class="f-l" style="stroke-width:1.2"/>'


def ix_probe():
    b = T(240, 22, 'Where the probe goes', 'f-h')
    b += '<path d="M110 60 Q150 44 205 50 L205 36 L275 36 L275 50 Q330 44 370 60 Q392 90 384 160 Q376 260 384 360 L96 360 Q104 260 96 160 Q88 90 110 60Z" class="f-b0"/>'
    b += '<path d="M150 74 Q200 84 228 82 M330 74 Q280 84 252 82" class="f-l"/><path d="M228 82 L252 82 L248 216 L240 232 L232 216 Z" class="f-b1"/>'
    for i in range(6):
        y = 100 + i * 24
        b += f'<path d="M230 {y} Q160 {y - 12} 118 {y + 22} M250 {y} Q320 {y - 12} 362 {y + 22}" class="f-dash"/>'
    b += '<path d="M222 140 Q215 120 246 122 Q300 140 326 212 Q300 236 250 222 Q214 210 222 140Z" class="f-warn" style="opacity:.55"/>'
    for n, x, y in ((1, 268, 142), (2, 322, 220), (3, 240, 256), (4, 240, 62)):
        b += f'<circle cx="{x}" cy="{y}" r="13" style="fill:var(--sec)"/><text x="{x}" y="{y + 5}" text-anchor="middle" style="font:700 14px var(--sans);fill:var(--paper)">{n}</text>'
    y = 388
    for n, a, c in ((1, 'Left parasternal', 'Long and short axis. Patient on the left side.'), (2, 'Apical', 'Four, five, two and three chamber. Best line for Doppler.'),
                    (3, 'Subcostal', 'IVC, pericardium, atrial septum. Knees bent, flat.'), (4, 'Suprasternal', 'Arch and descending aorta. Neck extended.')):
        b += T(20, y, f'{n}. {a}', 'f-h', 'start') + T(34, y + 17, c, 'f-s', 'start')
        y += 42
    return svg(554, b, 480)


def ix_fluid():
    b = T(240, 22, 'Which side of the aorta is the fluid on?', 'f-h')
    for i, (t, s) in enumerate((('Pericardial effusion', 'Dark band passes in front of the aorta'), ('Left pleural effusion', 'Dark band lies behind the aorta'))):
        o = 34 + i * 206
        b += f'<rect x="20" y="{o}" width="440" height="190" rx="10" class="f-b0"/>'
        b += T(36, o + 22, t, 'f-h', 'start') + T(36, o + 180, s, 'f-s', 'start')
        if i == 0:
            b += f'<path d="M70 {o + 104} Q150 {o + 168} 300 {o + 128} L322 {o + 106} L300 {o + 100} L90 {o + 84} Z" style="fill:#2f7fb8"/>'
        else:
            b += f'<path d="M110 {o + 150} Q230 {o + 158} 318 {o + 142} Q352 {o + 168} 392 {o + 122} L420 {o + 150} L400 {o + 168} L130 {o + 168} Z" style="fill:#2f7fb8"/>'
        b += f'<path d="M60 {o + 92} Q120 {o + 50} 250 {o + 54} L330 {o + 50} Q380 {o + 62} 372 {o + 96} Q350 {o + 112} 300 {o + 108} Q160 {o + 150} 60 {o + 92}Z" class="f-warn"/>'
        b += f'<path d="M84 {o + 92} Q140 {o + 66} 246 {o + 74} L262 {o + 102} Q160 {o + 128} 84 {o + 92}Z" class="f-lumen"/><path d="M270 {o + 74} L340 {o + 66} Q362 {o + 78} 350 {o + 92} L276 {o + 100}Z" class="f-lumen"/>'
        b += T(165, o + 101, 'LV') + T(314, o + 88, 'LA')
        b += f'<circle cx="352" cy="{o + 128}" r="17" class="f-b1" style="stroke-width:2.5"/>' + T(352, o + 133, 'Ao', 'f-n')
    return svg(446, b, 480)


def ix_dshape():
    b = T(160, 22, 'End of diastole', 'f-h') + T(330, 22, 'End of systole', 'f-h')

    def heart(cx, cy, r, flat, rv):
        s = f'<path d="M{cx - r * .55:g} {cy - r - 6:g} Q{cx - r - rv:g} {cy - r:g} {cx - r - rv:g} {cy + 4:g} Q{cx - r - rv * .7:g} {cy + r:g} {cx - r * .5:g} {cy + r + 4:g} Z" class="f-b1"/>'
        if not flat:
            return s + f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:var(--bg);stroke:var(--warn);stroke-width:8"/>' + T(cx, cy + 5, 'LV', 'f-n')
        x = cx - r * (1 - flat)
        s += f'<path d="M{cx:g} {cy - r} A{r} {r} 0 0 1 {cx:g} {cy + r} C{x - r * .25 * (1 - flat):g} {cy + r:g} {x:g} {cy + r * .6:g} {x:g} {cy} C{x:g} {cy - r * .6:g} {x - r * .25 * (1 - flat):g} {cy - r:g} {cx:g} {cy - r}Z" style="fill:var(--bg);stroke:var(--warn);stroke-width:8"/>'
        return s + T(cx + 8, cy + 5, 'LV', 'f-n')
    rows = [('Normal', 'Round in both', 0, 0, 22, 18), ('Volume overload', ['Flat in diastole,', 'round in systole'], .8, 0, 46, 32), ('Pressure overload', ['Flat in both,', 'worst in systole'], .6, .85, 44, 40)]
    y = 84
    for t, s, d, sy, r1, r2 in rows:
        b += heart(170, y, 38, d, r1) + heart(336, y, 30, sy, r2)
        b += T(392, y - 10, t.split(' ') if ' ' in t else t, 'f-h', 'start')
        y += 116
    y = 84
    for t, s, *_ in rows:
        b += T(20, y, s if isinstance(s, str) else s, 'f-s', 'start') if t == 'Normal' else ''
        y += 116
    b += T(20, 182, ['Flat in', 'diastole', 'only'], 'f-s', 'start') + T(20, 298, ['Flat in both,', 'worst in', 'systole'], 'f-s', 'start')
    b = b.replace('Round in both', 'Round')
    return svg(372, b, 480)


def ix_cw():
    """Continuous wave shapes."""
    P = []
    W2, H2 = 228, 176

    def pan(i, t, s, sh, above=False, vel=''):
        x, y = 8 + (i % 2) * (W2 + 8), 8 + (i // 2) * (H2 + 8)
        o = f'<rect x="{x}" y="{y}" width="{W2}" height="{H2}" rx="10" class="f-b0"/>' + T(x + 10, y + 19, t, 'f-h', 'start') + _ecg(x + 14, y + 48, 200, 2)
        base = y + (138 if above else 62)
        o += line(x + 10, base, x + W2 - 10, base)
        for k in (0, 1):
            o += sh(x + 14 + k * 100, base)
        return o + T(x + 10, y + 168, s, 'f-s', 'start') + (T(x + W2 - 10, y + 19, vel, 'f-s', 'end') if vel else '')
    P.append(pan(0, 'Mild stenosis', 'Early peak, triangular', lambda x, b: _p(f'M{x + 14} {b} Q{x + 20} {b + 44} {x + 24} {b + 46} Q{x + 32} {b + 40} {x + 46} {b}', TF), vel='aortic'))
    P.append(pan(1, 'Severe stenosis', 'Late peak, rounded, 4 m/s or more', lambda x, b: _p(f'M{x + 14} {b} C{x + 17} {b + 60} {x + 24} {b + 86} {x + 32} {b + 86} C{x + 40} {b + 86} {x + 44} {b + 50} {x + 47} {b}', TF), vel='aortic'))
    P.append(pan(2, 'Outflow obstruction', 'Dagger: hollow start, late spike', lambda x, b: _p(f'M{x + 14} {b} Q{x + 30} {b + 12} {x + 37} {b + 82} Q{x + 41} {b + 82} {x + 46} {b}', TF)))
    P.append(pan(3, 'Mitral regurgitation', 'Starts at once, ends after the T wave', lambda x, b: _p(f'M{x + 9} {b} C{x + 11} {b + 70} {x + 18} {b + 86} {x + 30} {b + 86} C{x + 44} {b + 86} {x + 50} {b + 60} {x + 55} {b}', TF)))
    P.append(pan(4, 'Aortic regurgitation', 'Diastole. Steeper slope is worse', lambda x, b: _p(f'M{x + 47} {b} L{x + 52} {b - 76} L{x + 102} {b - 50} L{x + 106} {b}', TF) + f'<path d="M{x + 52} {b - 76} L{x + 102} {b - 14}" style="{RED};stroke-dasharray:5 4"/>', True))
    P.append(pan(5, 'Tricuspid regurgitation', 'Red: torrential, early peak', lambda x, b: _p(f'M{x + 9} {b} C{x + 12} {b + 60} {x + 22} {b + 74} {x + 32} {b + 74} C{x + 44} {b + 74} {x + 50} {b + 50} {x + 54} {b}', TF) + _p(f'M{x + 9} {b} L{x + 22} {b + 42} L{x + 54} {b}', RED)))
    return svg(560, ''.join(P), 480)


def ix_mitral():
    b = ''
    D = [('Normal', 62, 44, 34, 30, 'E above A, brisk e′', 1), ('Grade 1, slow relaxation', 34, 60, 29, 14, 'E/A 0.8 or less, low e′', .8), ('Grade 2, pressure raised', 62, 46, 34, 14, 'Looks normal until you see e′', 1), ('Grade 3, restrictive', 66, 18, 18, 11, 'E/A 2 or more, short fall', 1)]
    for i, (t, e, a, dt, ep, s, _) in enumerate(D):
        x, y = 8 + (i % 2) * 236, 8 + (i // 2) * 214
        b += f'<rect x="{x}" y="{y}" width="228" height="206" rx="10" class="f-b0"/>' + T(x + 10, y + 19, t, 'f-h', 'start')
        m = y + 116
        b += line(x + 10, m, x + 218, m) + T(x + 12, m - 62, 'Inflow', 'f-s', 'start')
        for k in (0, 1):
            o = x + 54 + k * 84
            b += _p(f'M{o} {m} L{o + 12} {m - e} L{o + 12 + dt} {m - 4} L{o + 46} {m - 4} L{o + 54} {m - a} L{o + 64} {m} Z', TF)
            if k == 0:
                b += T(o + 12, m - e - 5, 'E', 'f-n') + T(o + 54, m - a - 5, 'A', 'f-n')
        n = y + 142
        b += line(x + 10, n, x + 218, n, 'f-dash') + T(x + 12, n + 20, 'Ring', 'f-s', 'start')
        aa = {0: 20, 1: 24, 2: 18, 3: 10}[i]
        for k in (0, 1):
            o = x + 54 + k * 84
            b += _p(f'M{o} {n} L{o + 12} {n + ep} L{o + 26} {n} L{o + 44} {n} L{o + 54} {n + aa} L{o + 64} {n}', RED)
            if k == 0:
                b += T(o + 24, n + ep + 4, 'e′', 'f-n', 'start')
        b += T(x + 10, y + 198, s, 'f-s', 'start')
    return svg(432, b, 480)


def ix_lap():
    b = T(240, 20, 'Is left atrial pressure raised? (ASE 2025)', 'f-h')
    b += box(20, 34, 440, 92, ['Three checks', 'e′ reduced: septal 6 or less, lateral 7 or less, mean 6.5 or less', 'E/e′ raised: septal 15, lateral 13 or mean 14 and above', 'TR 2.8 m/s or more, or systolic PA pressure 35 or more'], 'b1')
    b += arrow(90, 126, 90, 156) + arrow(240, 126, 240, 156) + arrow(390, 126, 390, 156)
    b += box(20, 158, 140, 62, ['None abnormal', 'Normal'], 'ok') + box(170, 158, 140, 62, ['All three', 'abnormal'], 'warn') + box(320, 158, 140, 62, ['Anything', 'in between'], 'b0')
    b += arrow(240, 220, 240, 250) + box(150, 252, 180, 78, ['Pressure raised', 'E/A under 2: grade 2', 'E/A 2 or more: grade 3'], 'warn')
    b += arrow(400, 220, 400, 352)
    b += box(20, 354, 440, 112, ['Look for one more sign of high pressure', 'Pulmonary vein S/D 0.67 or less', 'Left atrial reservoir strain 18% or less', 'Left atrial volume index over 34 mL/m²', 'Isovolumic relaxation time 70 ms or less'], 'b0')
    b += arrow(130, 466, 130, 496) + arrow(350, 466, 350, 496)
    b += box(20, 498, 210, 62, ['No sign', 'E/A 0.8 or less: grade 1'], 'ok') + box(250, 498, 210, 62, ['Any sign', 'Pressure raised: grade by E/A'], 'warn')
    b += T(240, 584, 'Not for: AF, mitral stenosis, severe primary MR, heavy annular', 'f-s') + T(240, 600, 'calcium, mitral repair or replacement, constriction, LVAD, transplant', 'f-s')
    return svg(614, b, 480)


def ix_veins():
    b = ''
    rows = [('Pulmonary vein: normal', 'S a little taller than D', (40, 32, -10), 0), ('Pulmonary vein: high atrial pressure', 'S small, D tall', (16, 46, -18), 0),
            ('Pulmonary vein: severe mitral regurgitation', 'S turns over', (-26, 46, -10), 1), ('Hepatic vein: normal', 'Away from the probe, S deeper than D', (-38, -26, 9), 0), ('Hepatic vein: severe tricuspid regurgitation', 'S turns over', (26, -40, 10), 1)]
    for i, (t, s, (S, Dd, A), r) in enumerate(rows):
        y = 8 + i * 146
        b += f'<rect x="8" y="{y}" width="464" height="138" rx="10" class="f-b0"/>' + T(20, y + 19, t, 'f-h', 'start') + T(460, y + 19, s, 'f-s', 'end')
        m = y + 84
        b += line(20, m, 460, m)
        for k in range(3):
            o = 60 + k * 134
            b += _p(f'M{o} {m} Q{o + 20} {m - 2 * S} {o + 44} {m}', TF if not r else TF.replace('--tint', '--warnbg').replace('--sec', '--warn')) + _p(f'M{o + 46} {m} Q{o + 64} {m - 2 * Dd} {o + 86} {m}', TF) + _p(f'M{o + 92} {m} Q{o + 102} {m - 2 * A} {o + 112} {m}', TF)
            if k == 0:
                for q, v in ((o + 20, S), (o + 65, Dd), (o + 102, A)):
                    b += T(q, m - v * 1.0 + (-4 if v > 0 else 15), {o + 20: 'S', o + 65: 'D', o + 102: 'A'}[q], 'f-n')
    return svg(738, b, 480)


def ix_cont():
    b = T(240, 20, 'What goes in must come out', 'f-h')
    b += '<path d="M20 60 L180 60 L230 92 L250 92 Q290 60 460 56 L460 190 Q290 186 250 156 L230 156 L180 188 L20 188 Z" class="f-b1"/>'
    b += arrow(40, 124, 150, 124) + arrow(244, 124, 420, 124)
    b += line(170, 60, 170, 188, 'f-cut') + line(240, 92, 240, 156, 'f-cut')
    b += T(88, 86, 'LV outflow', 'f-n') + T(88, 104, 'slow, pulsed wave', 'f-s') + T(370, 86, 'Aortic valve', 'f-n') + T(370, 104, 'fast, continuous wave', 'f-s')
    b += T(160, 206, 'diameter 2.0 cm', 'f-s') + T(250, 206, 'area?', 'f-s')
    b += box(20, 222, 440, 156, ['Outflow area = 0.785 × 2.0 × 2.0 = 3.14 cm²', 'Outflow VTI 18 cm, so stroke volume = 57 mL', 'Valve VTI 90 cm, so valve area = 57 / 90 = 0.63 cm²', 'Dimensionless index = 18 / 90 = 0.20', 'Severe: area under 1.0 cm² and index under 0.25', 'Diameter 1.8 cm instead: area 0.51 cm², 19% lower'], 'b0')
    return svg(390, b, 480)


def ix_slope():
    b = ''
    for i, (t, ls, s) in enumerate((('Aortic regurgitation', (('Mild: 500 ms or more', 40, TR), ('Severe: under 200 ms', 118, RED)), 'Gap between aorta and LV closes fast when the leak is severe'),
                                    ('Mitral stenosis', (('Mild: 90 ms, about 2.4 cm²', 100, TR), ('Severe: 220 ms, 1.0 cm²', 44, RED)), 'Gap stays open longer when the valve is tight. Area = 220 / time'))):
        y = 8 + i * 224
        b += f'<rect x="8" y="{y}" width="464" height="216" rx="10" class="f-b0"/>' + T(20, y + 20, t, 'f-h', 'start') + line(24, y + 186, 456, y + 186) + T(20, y + 206, s, 'f-s', 'start')
        for j, (l, dr, st) in enumerate(ls):
            b += _p(f'M60 {y + 186} L70 {y + 46} L280 {y + 46 + dr} L288 {y + 186}', st)
            b += T(300, y + 54 + dr, l, 'f-s', 'start')
    return svg(456, b, 480)


def ix_phase():
    b = T(240, 20, 'When in the beat is the heart still?', 'f-h') + _ecg(20, 74, 440, 2)
    for k in (0, 1):
        o = 20 + k * 220
        b += f'<rect x="{o + 66}" y="40" width="22" height="92" rx="4" class="f-warn" style="opacity:.6"/><rect x="{o + 154}" y="40" width="22" height="92" rx="4" class="f-ok" style="opacity:.6"/>'
        b += T(o + 77, 148, '30 to 40%', 'f-s') + T(o + 165, 148, '70 to 75%', 'f-s')
    b += box(20, 164, 210, 88, ['End of systole', 'Fast heart rates', 'Annulus size for TAVI', 'Valve open, annulus largest'], 'warn') + box(250, 164, 210, 88, ['Mid diastole', 'Slow, steady rates', 'Coronary arteries', 'Valve closed, cusps seen'], 'ok')
    b += T(240, 274, 'Percent = how far from one R wave to the next', 'f-s')
    return svg(288, b, 480)


def ix_cadrads():
    b = T(240, 20, 'CAD-RADS 2.0: worst narrowing decides the number', 'f-h')
    rows = [('0', '0%', 0, 'No narrowing', 'ok'), ('1', '1 to 24%', .18, 'Minimal', 'ok'), ('2', '25 to 49%', .4, 'Mild', 'ok'), ('3', '50 to 69%', .6, 'Moderate: functional test', 'b1'), ('4A', '70 to 99%', .84, 'Severe, one or two vessels', 'warn'),
            ('4B', 'see right', .84, 'Left main 50%+, or three at 70%+', 'warn'), ('5', '100%', 1, 'Blocked', 'warn')]
    for i, (n, p, f, t, c) in enumerate(rows):
        y = 36 + i * 46
        b += f'<rect x="12" y="{y}" width="44" height="36" rx="8" class="f-{c}"/>' + T(34, y + 23, n, 'f-h')
        h = 26 * f / 2
        b += f'<rect x="68" y="{y + 5}" width="120" height="26" class="f-lumen" style="fill:var(--warn);fill-opacity:.35"/>'
        if f:
            b += f'<path d="M100 {y + 5} Q128 {y + 5 + 2 * h:g} 156 {y + 5}Z M100 {y + 31} Q128 {y + 31 - 2 * h:g} 156 {y + 31}Z" style="fill:#d9a514;stroke:var(--ink);stroke-width:1"/>'
        if f == 1:
            b += f'<rect x="112" y="{y + 5}" width="32" height="26" style="fill:#d9a514"/>'
        b += T(200, y + 23, p, 'f-n', 'start') + T(278, y + 23, t, 'f-s', 'start')
    return svg(364, b, 480)


def ix_artef():
    b = ''
    D = [('Movement', 'Double edge. Mimics a flap'), ('Step', 'Slices do not line up'), ('Blooming', 'Calcium looks too big'), ('Streaks', 'Metal: dark and bright rays')]
    for i, (t, s) in enumerate(D):
        x, y = 8 + (i % 2) * 236, 8 + (i // 2) * 186
        b += f'<rect x="{x}" y="{y}" width="228" height="178" rx="10" class="f-b0"/>' + T(x + 12, y + 20, t, 'f-h', 'start') + T(x + 12, y + 168, s, 'f-s', 'start')
        cx, cy = x + 114, y + 90
        if i == 0:
            b += f'<circle cx="{cx}" cy="{cy}" r="44" class="f-b1"/><circle cx="{cx + 11}" cy="{cy - 7}" r="44" class="f-l" style="opacity:.6"/>'
        elif i == 1:
            for k, d in enumerate((0, 16, -10)):
                b += f'<path d="M{cx - 24 + d} {y + 34 + k * 38} h48 v36 h-48 Z" class="f-b1"/>'
        elif i == 2:
            b += f'<rect x="{x + 24}" y="{cy - 20}" width="180" height="40" class="f-b1"/><ellipse cx="{cx}" cy="{cy - 8}" rx="38" ry="25" style="fill:var(--ink);opacity:.25"/><ellipse cx="{cx}" cy="{cy - 14}" rx="18" ry="6" style="fill:var(--ink)"/>' + T(cx, cy + 52, 'dark: real size. pale: on screen', 'f-s')
        else:
            for a in range(8):
                import math
                q = a * math.pi / 8 + .2
                b += f'<line x1="{cx - 56 * math.cos(q):.0f}" y1="{cy - 56 * math.sin(q):.0f}" x2="{cx + 56 * math.cos(q):.0f}" y2="{cy + 56 * math.sin(q):.0f}" style="stroke:var(--{"ink" if a % 2 else "mute"});stroke-width:{2.5 if a % 2 else 7};opacity:.5"/>'
            b += f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:var(--ink)"/>'
    return svg(380, b, 480)


def ix_laa():
    b = ''
    for i, (t, f) in enumerate((('Slow flow', 0), ('Clot', 1))):
        y = 30 + i * 150
        b += T(12, y + 62, t, 'f-h', 'start')
        for j in (0, 1):
            x = 110 + j * 185
            b += f'<path d="M{x} {y + 20} Q{x + 10} {y} {x + 70} {y + 10} Q{x + 130} {y + 4} {x + 160} {y + 50} Q{x + 150} {y + 76} {x + 120} {y + 70} Q{x + 70} {y + 90} {x + 20} {y + 84} Q{x - 6} {y + 60} {x} {y + 20}Z" class="f-b1" style="stroke-width:2"/>'
            if j == 0 or f:
                b += f'<path d="M{x + 92} {y + 20} Q{x + 140} {y + 12} {x + 156} {y + 50} Q{x + 148} {y + 72} {x + 122} {y + 66} Q{x + 94} {y + 50} {x + 92} {y + 20}Z" style="fill:var(--ink);opacity:.75"/>'
            b += T(x + 72, y + 112, ('Dark tip' if j == 0 else ('Still dark' if f else 'Fills in')), 'f-n' if j else '')
    b = T(190, 20, 'Early scan', 'f-h') + T(375, 20, 'Scan again at 1 to 6 min', 'f-h') + b
    return svg(300, b, 480)


def ix_hu():
    b = T(240, 20, 'Hounsfield ruler', 'f-h')
    rows = [('Air', -1000, 'outside the body, pneumothorax'), ('Lung', -850, 'mostly air'), ('Fat', -100, 'mediastinal fat, hamartoma'), ('Water', 0, 'simple fluid, 0 to 15'), ('Soft tissue', 40, 'muscle, node, unclotted blood 30 to 45'), ('Clot', 70, '50 to 90'), ('Enhanced vessel', 300, 'with contrast, white on this window'), ('Bone, calcium', 800, '130 and up counts as coronary calcium')]
    for i, (n, v, s) in enumerate(rows):
        y = 34 + i * 40
        g = max(0, min(255, int((v + 160) / 400 * 255)))
        b += f'<rect x="12" y="{y}" width="96" height="34" rx="6" style="fill:rgb({g},{g},{g});stroke:var(--line)"/><text x="60" y="{y + 22}" text-anchor="middle" style="font:700 14px var(--sans);fill:{"#fff" if g < 130 else "#000"}">{v:g}</text>'.replace('-', '-')
        b += T(120, y + 15, n, 'f-h', 'start') + T(120, y + 31, s, 'f-s', 'start')
    b += T(240, 374, 'Greys as they look on a soft tissue window (level 40, width 400)', 'f-s')
    return svg(388, b, 480)


def ix_patterns():
    import math
    import random
    R = random.Random(3)
    b = ''
    names = [('Ground glass', 'Hazy, vessels still seen'), ('Consolidation', 'White, vessels hidden'), ('Crazy paving', 'Haze plus fine lines'), ('Smooth septa', 'Thin lines: oedema'), ('Nodular septa', 'Beaded: lymphatic'), ('Tree in bud', 'Small airways'),
             ('Honeycomb', 'Stacked cysts, pleura'), ('Mosaic', 'Patchwork: air or vessels'), ('Emphysema', 'Black holes, no wall'), ('Halo', 'Haze round a nodule'), ('Reversed halo', 'Ring round haze'), ('Part solid', 'Measure the solid core')]
    for i, (t, s) in enumerate(names):
        x, y = 8 + (i % 2) * 236, 8 + (i // 2) * 118
        cid = f'pt{i}'
        b += f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="92" height="110" rx="8"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="92" height="110" style="fill:#1d2225"/>'
        cx, cy = x + 46, y + 55

        def ves(o=1):
            return f'<path d="M{x - 2} {y + 20} Q{x + 40} {y + 40} {x + 94} {y + 34} M{x + 30} {y + 34} Q{x + 44} {y + 70} {x + 90} {y + 92} M{x + 10} {y + 112} Q{x + 30} {y + 76} {x + 50} {y + 62}" style="fill:none;stroke:#cfd6d9;stroke-width:3;opacity:{o}"/>'

        def hexes(col, w, bead=0):
            o = ''
            for r_ in range(-1, 5):
                for c_ in range(-1, 5):
                    hx, hy = x + c_ * 30 + (15 if r_ % 2 else 0), y + r_ * 26
                    pts = [(hx + 17 * math.sin(k * math.pi / 3), hy + 17 * math.cos(k * math.pi / 3)) for k in range(6)]
                    o += '<polygon points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in pts) + f'" style="fill:none;stroke:{col};stroke-width:{w}"/>'
                    if bead:
                        o += ''.join(f'<circle cx="{a:.1f}" cy="{c:.1f}" r="3" style="fill:{col}"/>' for a, c in pts[:3])
            return o
        gg = f'<rect x="{x}" y="{y + 26}" width="92" height="90" style="fill:#aab3b7;opacity:.45"/>'
        if i == 0:
            b += gg + ves()
        elif i == 1:
            b += ves() + f'<rect x="{x}" y="{y + 44}" width="92" height="70" style="fill:#e4e9eb"/><path d="M{x} {y + 86} L{x + 40} {y + 74} L{x + 92} {y + 62} M{x + 40} {y + 74} L{x + 70} {y + 96}" style="stroke:#1d2225;stroke-width:5;fill:none"/>'
        elif i == 2:
            b += gg + hexes('#e4e9eb', 1.4)
        elif i == 3:
            b += hexes('#e4e9eb', 1.6)
        elif i == 4:
            b += hexes('#e4e9eb', 1.6, 1)
        elif i == 5:
            b += f'<path d="M{x} {y + 60} L{x + 30} {y + 56} L{x + 54} {y + 34} M{x + 30} {y + 56} L{x + 60} {y + 62} L{x + 76} {y + 50} M{x + 60} {y + 62} L{x + 74} {y + 78} M{x + 30} {y + 56} L{x + 46} {y + 84}" style="stroke:#e4e9eb;stroke-width:3;fill:none"/>' + ''.join(f'<circle cx="{x + a}" cy="{y + c}" r="5" style="fill:#e4e9eb"/>' for a, c in ((55, 33), (77, 49), (75, 79), (46, 86), (62, 24), (84, 62)))
        elif i == 6:
            b += ''.join(f'<circle cx="{x + 8 + c * 15 + (7 if r_ % 2 else 0)}" cy="{y + 68 + r_ * 14}" r="7" style="fill:#0a0c0d;stroke:#e4e9eb;stroke-width:2.6"/>' for r_ in range(4) for c in range(6)) + ves(.6)
        elif i == 7:
            b += f'<path d="M{x} {y} L{x + 50} {y} L{x + 40} {y + 50} L{x + 92} {y + 60} L{x + 92} {y + 110} L{x + 40} {y + 110} L{x + 30} {y + 70} L{x} {y + 60}Z" style="fill:#8d979c;opacity:.7"/>' + ves(.8)
        elif i == 8:
            b += f'<rect x="{x}" y="{y}" width="92" height="110" style="fill:#4a5357"/>' + ves(.7) + ''.join(f'<circle cx="{x + R.randint(6, 86)}" cy="{y + R.randint(6, 104)}" r="{R.randint(5, 11)}" style="fill:#07090a"/>' for _ in range(13))
        elif i == 9:
            b += ves(.6) + f'<circle cx="{cx}" cy="{cy}" r="34" style="fill:#aab3b7;opacity:.5"/><circle cx="{cx}" cy="{cy}" r="17" style="fill:#e9edee"/>'
        elif i == 10:
            b += ves(.6) + f'<circle cx="{cx}" cy="{cy}" r="28" style="fill:#aab3b7;fill-opacity:.45;stroke:#e9edee;stroke-width:8"/>'
        else:
            b += ves(.6) + f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="30" style="fill:#aab3b7;opacity:.55"/><ellipse cx="{cx + 6}" cy="{cy + 2}" rx="12" ry="10" style="fill:#e9edee"/>'
        b += '</g>' + T(x + 100, y + 48, t, 'f-h', 'start') + T(x + 100, y + 66, s if len(s) < 21 else [s[:s.rfind(' ', 0, 21)], s[s.rfind(' ', 0, 21) + 1:]], 'f-s', 'start')
    return svg(716, b, 480)


def ix_pe():
    b = ''
    D = [('Acute: polo mint', 'Clot in the middle, contrast round it', 'c'), ('Acute: railway track', 'Same thing seen lengthways', 'l'), ('Acute: full block', 'Vessel swells and stops dead', 'b'), ('Chronic: wall clot', 'Flat against one side', 'e'), ('Chronic: web', 'Thin band across', 'w'), ('Chronic: tapered', 'Small, narrowed, pouched', 't')]
    con, clot = 'fill:#dfe7ea;stroke:var(--ink);stroke-width:2', 'fill:#59646a'
    for i, (t, s, k) in enumerate(D):
        x, y = 8 + (i % 2) * 236, 8 + (i // 2) * 144
        b += f'<rect x="{x}" y="{y}" width="228" height="136" rx="10" class="f-{"b0" if i < 3 else "b1"}"/>' + T(x + 10, y + 19, t, 'f-h', 'start') + T(x + 10, y + 126, s, 'f-s', 'start')
        cx, cy = x + 114, y + 68
        if k == 'c':
            b += f'<circle cx="{cx}" cy="{cy}" r="34" style="{con}"/><circle cx="{cx}" cy="{cy}" r="20" style="{clot}"/>'
        elif k == 'l':
            b += f'<rect x="{x + 24}" y="{cy - 24}" width="180" height="48" style="{con}"/><rect x="{x + 50}" y="{cy - 12}" width="124" height="24" rx="12" style="{clot}"/>'
        elif k == 'b':
            b += f'<path d="M{x + 24} {cy - 18} L{cx - 10} {cy - 18} Q{cx + 20} {cy - 28} {cx + 60} {cy - 24} L{cx + 60} {cy + 24} Q{cx + 20} {cy + 28} {cx - 10} {cy + 18} L{x + 24} {cy + 18}Z" style="{con}"/><path d="M{cx - 6} {cy - 18} Q{cx + 20} {cy - 27} {cx + 59} {cy - 23} L{cx + 59} {cy + 23} Q{cx + 20} {cy + 27} {cx - 6} {cy + 18} Q{cx + 6} {cy} {cx - 6} {cy - 18}Z" style="{clot}"/>'
        elif k == 'e':
            b += f'<circle cx="{cx}" cy="{cy}" r="34" style="{con}"/><path d="M{cx - 31} {cy + 13} Q{cx} {cy + 2} {cx + 31} {cy + 13} A34 34 0 0 1 {cx - 31} {cy + 13}Z" style="{clot}"/>'
        elif k == 'w':
            b += f'<rect x="{x + 24}" y="{cy - 24}" width="180" height="48" style="{con}"/><path d="M{x + 70} {cy - 24} Q{cx} {cy + 4} {x + 158} {cy + 24}" style="fill:none;stroke:#59646a;stroke-width:5"/>'
        else:
            b += f'<path d="M{x + 24} {cy - 26} L{cx - 20} {cy - 26} Q{cx} {cy - 24} {cx + 6} {cy - 8} L{cx + 88} {cy - 6} L{cx + 88} {cy + 6} L{cx + 6} {cy + 8} Q{cx} {cy + 24} {cx - 20} {cy + 26} L{x + 24} {cy + 26}Z" style="{con}"/>'
    return svg(440, b, 480)


def ix_pleura():
    b = ''
    D = [('Free fluid', ['Crescent at the back.', 'Moves with gravity.']), ('Empyema', ['Lens shape, blunt angle to the wall.', 'Both pleural layers enhance and split.', 'Pushes lung and vessels aside.']), ('Lung abscess', ['Round, sharp angle to the wall.', 'Thick ragged wall.', 'Vessels run into it.']), ('Air, patient flat', ['Air rises to the front and base.', 'Lung edge line, nothing beyond it.'])]
    for i, (t, ss) in enumerate(D):
        y = 8 + i * 136
        b += f'<rect x="8" y="{y}" width="464" height="128" rx="10" class="f-b0"/>'
        x = 24
        b += f'<path d="M{x} {y + 64} Q{x} {y + 10} {x + 90} {y + 10} Q{x + 150} {y + 16} {x + 150} {y + 64} Q{x + 150} {y + 116} {x + 80} {y + 118} Q{x} {y + 116} {x} {y + 64}Z" style="fill:#1d2225;stroke:#c9b28a;stroke-width:6"/>'
        ves = f'<path d="M{x + 140} {y + 60} Q{x + 90} {y + 50} {x + 50} {y + 34} M{x + 110} {y + 54} Q{x + 80} {y + 70} {x + 56} {y + 72}" style="fill:none;stroke:#cfd6d9;stroke-width:3"/>'
        if i == 0:
            b += ves + f'<path d="M{x + 5} {y + 78} Q{x + 50} {y + 106} {x + 143} {y + 88} Q{x + 130} {y + 114} {x + 80} {y + 114} Q{x + 14} {y + 112} {x + 5} {y + 78}Z" style="fill:#7f8b91"/>'
        elif i == 1:
            b += f'<path d="M{x + 140} {y + 50} Q{x + 100} {y + 34} {x + 60} {y + 26} M{x + 112} {y + 42} Q{x + 92} {y + 54} {x + 84} {y + 76}" style="fill:none;stroke:#cfd6d9;stroke-width:3"/><path d="M{x + 4} {y + 48} Q{x + 70} {y + 62} {x + 66} {y + 114} Q{x + 6} {y + 112} {x + 4} {y + 48}Z" style="fill:#7f8b91;stroke:#ff9f7a;stroke-width:4"/>'
        elif i == 2:
            b += ves + f'<circle cx="{x + 40}" cy="{y + 76}" r="26" style="fill:#7f8b91;stroke:#e9edee;stroke-width:9"/><path d="M{x + 18} {y + 70} A24 24 0 0 1 {x + 62} {y + 70}Z" style="fill:#0a0c0d"/>'
        else:
            b += f'<path d="M{x + 6} {y + 54} Q{x + 60} {y + 46} {x + 145} {y + 52} Q{x + 144} {y + 112} {x + 80} {y + 114} Q{x + 6} {y + 112} {x + 6} {y + 54}Z" style="fill:#454e52;stroke:#e9edee;stroke-width:2"/><path d="M{x + 142} {y + 78} Q{x + 90} {y + 76} {x + 50} {y + 90}" style="fill:none;stroke:#cfd6d9;stroke-width:3"/>'
        b += T(192, y + 32, t, 'f-h', 'start') + ''.join(T(192, y + 54 + j * 19, q, 'f-s', 'start') for j, q in enumerate(ss))
    return svg(556, b, 480)
