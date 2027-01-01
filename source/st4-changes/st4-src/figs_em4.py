"""Drawings for the page em4, Theatre and ward emergencies (1 January 2027)."""
from figs import svg, T, box, arrow, line


def em4_groove():
    """Three rupture sites behind the mitral valve, before and after the inside patch."""
    b = ''
    for x0, head, fixed in [(0, 'Where it tears', False), (365, 'Repair from inside', True)]:
        b += T(x0 + 12, 22, head, 'f-h', 'start')
        # atrial wall, then the posterior ventricular wall (arrangement schematic)
        b += f'<path d="M{x0 + 60} 40 L{x0 + 60} 118 L{x0 + 74} 118 L{x0 + 74} 40 Z" class="f-b1"/>'
        b += f'<path d="M{x0 + 50} 140 Q{x0 + 40} 250 {x0 + 120} 330 L{x0 + 142} 308 Q{x0 + 76} 240 {x0 + 80} 140 Z" class="f-warn"/>'
        b += f'<circle cx="{x0 + 42}" cy="128" r="9" class="f-b0"/>'
        b += T(x0 + 92, 56, 'Left atrium', 'f-s', 'start') + T(x0 + 170, 336, 'Left ventricle, back wall', 'f-s', 'start')
        if not fixed:
            b += f'<rect x="{x0 + 84}" y="112" width="120" height="16" rx="5" class="f-b0"/>' + T(x0 + 212, 125, 'Valve', 'f-s', 'start')
            for y, x1, n, t in [(129, 48, '1', 'Groove: the commonest'), (192, 46, '3', 'Between the two'), (256, 62, '2', 'Papillary muscle base')]:
                b += line(x0 + x1, y, x0 + x1 + 36, y + 8, 'f-cut')
                b += f'<circle cx="{x0 + 140}" cy="{y + 34 if n == "1" else y}" r="12" class="f-b1"/>' + T(x0 + 140, (y + 34 if n == '1' else y) + 5, n, 'f-n')
                b += T(x0 + 158, (y + 34 if n == '1' else y) + 5, t, 'f-s', 'start')
            b += T(x0 + 12, 104, 'Cx', 'f-s', 'start')
        else:
            b += f'<path d="M{x0 + 76} 84 L{x0 + 86} 84 L{x0 + 96} 206 L{x0 + 84} 206 Z" class="f-ok"/>'
            b += line(x0 + 48, 129, x0 + 76, 137, 'f-cut')
            b += f'<rect x="{x0 + 100}" y="118" width="84" height="12" rx="5" class="f-b0"/>' + T(x0 + 192, 129, 'Smaller, lower valve', 'f-s', 'start')
            b += T(x0 + 108, 170, ['Pericardial patch from atrium', 'to ventricle, larger than', 'the hole'], 'f-s', 'start')
            b += T(x0 + 108, 238, ['Circumflex caught?', 'Graft an obtuse marginal'], 'f-s', 'start')
    b += box(10, 356, 700, 44, ['Back on bypass first, heart still and empty. Never lift the heart with the valve in place.'], 'warn', 'f-s')
    return svg(412, b)


def em4_ward():
    """Ward arrest after heart surgery: order of actions, and survival after reopening by place (bars from zero)."""
    b = T(12, 22, 'Arrest on the ward after heart surgery', 'f-h', 'start')
    b += box(10, 36, 700, 40, ['Call the arrest team AND the cardiac surgeon with the ICU team and reopening set'], 'warn', 'f-s')
    for x, l, c in [(10, ['VF or pulseless VT', 'Up to 3 shocks in a row'], 'b1'), (250, ['Asystole, wires in', 'Pace at maximum output'], 'b1'), (490, ['Anything else', 'Compress, oxygen, airway'], 'b1')]:
        b += arrow(x + 110, 76, x + 110, 94) + box(x, 96, 220, 52, l, c, 'f-s') + arrow(x + 110, 148, x + 110, 166)
    b += box(10, 168, 700, 40, ['No output: compress and MOVE to the ICU or theatre to open the chest. Adrenaline 50 to 100 micrograms only'], 'warn', 'f-s')
    b += T(12, 240, 'Survived to leave hospital after the chest was reopened (Mackay 2002)', 'f-h', 'start')
    y = 256
    for n, v, t, c in [('Arrest on the ICU', 33, '19 of 58', 'ok'), ('Ward, moved to the ICU', 11, '1 of 9', 'b1'), ('Opened on the ward', 0, '0 of 12', 'warn')]:
        b += T(210, y + 15, n, 'f-s', 'end') + f'<rect x="220" y="{y}" width="380" height="20" rx="4" class="f-track"/>'
        if v:
            b += f'<rect x="220" y="{y}" width="{3.8 * v:.0f}" height="20" rx="4" class="f-{c}"/>'
        b += T(610, y + 15, t, 'f-s', 'start')
        y += 27
    return svg(y + 8, b)
