"""Forest charts for the landmark trial pages k41 to k43 (drawn for these notes, 1 January 2027).
Every number is from the abstract of the paper named on the page. Log scale, line at 1."""
from math import log

from figs import svg, T, line


def _forest(rows, lo, hi, ticks, left, right, title):
    """rows: ('head', text) or (label, estimate, low, high, text). Narrow, with the bar under its label, so it reads on a phone."""
    w, x0, x1, h = 440, 20, 420, 44
    X = lambda v: x0 + (x1 - x0) * (log(v) - log(lo)) / (log(hi) - log(lo))
    out, y = T(12, 22, title, 'f-h', 'start'), 64
    out += T(X(1) - 10, 50, '\u2190 ' + left, 'f-s', 'end') + T(X(1) + 10, 50, right + ' \u2192', 'f-s', 'start')
    body = ''
    for r in rows:
        if r[0] == 'head':
            body += T(12, y + 20, r[1], 'f-h', 'start')
            y += 32
            continue
        lab, est, a, b, txt = r
        yc = y + 30
        body += T(12, y + 15, lab, '', 'start') + T(w - 12, y + 15, txt, '', 'end')
        body += f'<line x1="{X(1):.1f}" y1="{y + 20}" x2="{X(1):.1f}" y2="{y + 41}" class="f-dash"/>'
        body += f'<line x1="{X(a):.1f}" y1="{yc}" x2="{X(b):.1f}" y2="{yc}" class="f-l" style="stroke-width:2.5"/>'
        body += f'<rect x="{X(est) - 6:.1f}" y="{yc - 6}" width="12" height="12" rx="2" class="f-b1"/>'
        y += h
    out += body + line(x0, y + 4, x1, y + 4, 'f-grid')
    for t in ticks:
        out += line(X(t), y + 4, X(t), y + 9, 'f-grid') + T(X(t), y + 25, f'{t:g}', 'f-s')
    return svg(y + 36, out, w).replace('<svg ', '<svg style="max-width:520px;display:block;margin:auto" ', 1)


def _r(lab, e, a, b, pre=''):
    return (lab, float(e), float(a), float(b), f'{pre}{e} ({a} to {b})')


def tr41_forest():
    """Death after PCI against CABG: SYNTAXES, NOBLE, FAME 3 and the pooled left main analysis."""
    return _forest([
        ('head', 'SYNTAX at ten years'),
        _r('Everyone', '1.19', '0.99', '1.43'),
        _r('Three-vessel disease', '1.42', '1.11', '1.81'),
        _r('Left main disease', '0.92', '0.69', '1.22'),
        ('head', 'Five years'),
        _r('FAME 3, three-vessel', '0.99', '0.67', '1.46'),
        _r('NOBLE, left main', '1.08', '0.74', '1.59'),
        _r('Four left main trials pooled', '1.10', '0.91', '1.32'),
    ], 0.6, 2, (0.6, 0.8, 1, 1.25, 1.5, 2), 'stents better', 'surgery better', 'Death: hazard ratio (95% interval)')


def tr42_forest():
    """Death in the shock, assist device, transfusion, steroid and antifibrinolytic trials."""
    return _forest([
        ('head', 'Shock and heart failure'),
        _r('Assist device (REMATCH)', '0.52', '0.34', '0.78'),
        _r('Impella CP (DanGer)', '0.74', '0.55', '0.99'),
        _r('VA-ECMO (ECLS-SHOCK)', '0.98', '0.80', '1.19'),
        _r('Balloon pump (IABP-SHOCK II)', '0.96', '0.79', '1.17'),
        ('head', 'Around bypass'),
        _r('Waiting to transfuse (TITRe2)', '1.64', '1.00', '2.67'),
        _r('Waiting to transfuse (TRICS III)', '0.85', '0.62', '1.16'),
        _r('Aprotinin (BART)', '1.53', '1.06', '2.22'),
        _r('Methylprednisolone (SIRS)', '0.87', '0.70', '1.07'),
    ], 0.33, 3, (0.33, 0.5, 1, 2, 3), 'fewer deaths', 'more deaths', 'Death: relative effect (95% interval)')


def tr43_forest():
    """Death in the lung, mesothelioma, metastasis and oesophageal trials."""
    return _forest([
        ('head', 'How much lung to remove'),
        _r('Segment (JCOG0802)', '0.66', '0.47', '0.93'),
        _r('Sublobar (CALGB 140503)', '0.95', '0.72', '1.26'),
        ('head', 'Drugs or surgery added'),
        _r('Nivolumab (CheckMate 816)', '0.72', '0.52', '0.998'),
        _r('Pembrolizumab (KEYNOTE-671)', '0.72', '0.56', '0.93'),
        _r('Osimertinib (ADAURA)', '0.49', '0.34', '0.70'),
        _r('Surgery for N2 (INT 0139)', '0.87', '0.70', '1.10'),
        _r('Metastasectomy (PulMiCC)', '0.93', '0.56', '1.56'),
        _r('Pleuropneumonectomy (MARS)', '1.90', '0.92', '3.93'),
        ('head', 'Oesophagus'),
        _r('Chemoradiotherapy (CROSS)', '0.66', '0.50', '0.87'),
        _r('FLOT, not CROSS (ESOPEC)', '0.70', '0.53', '0.92'),
    ], 0.3, 4, (0.3, 0.5, 1, 2, 4), 'fewer deaths', 'more deaths', 'Death: hazard ratio (95% interval)')
