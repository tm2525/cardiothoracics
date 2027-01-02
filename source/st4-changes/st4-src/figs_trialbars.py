"""One result chart for each landmark trial on pages k41 to k43 (drawn for these notes, 2 January 2027).
Every number is the one in the trial's own "Result" list on the page, where its paper is linked.
To add a trial: one entry in TB, then '!fig tb_name | caption' above its Weaknesses. Narrow, so it reads on a phone."""
from math import log

from figs import svg, T, line

L = 'start'
CMP = 'fill:var(--line);stroke:var(--mute)'  # comparator bars: grey that still shows in dark mode
CS = f' style="{CMP}"'


def narrow(h, b, w=440):
    return svg(h, b, w).replace('<svg ', '<svg style="max-width:520px;display:block;margin:auto" ', 1)


def _num(v, u):
    s = f'{v:g}'
    return s + u if u in ('%', '') else f'{s} {u}'


def bars2(title, a, b, rows, foot='', vmax=None):
    """a, b: arm names. rows: (label, value a, value b, verdict[, unit]). Bars start at zero; one scale per unit."""
    out = T(12, 22, title, 'f-h', L)
    out += f'<rect x="12" y="35" width="14" height="12" rx="3" class="f-b1"/>' + T(32, 46, a, 'f-s', L)
    out += f'<rect x="222" y="35" width="14" height="12" rx="3" class="f-b0" style="{CMP}"/>' + T(242, 46, b, 'f-s', L)
    mx = {}
    for r in rows:
        u = r[4] if len(r) > 4 else '%'
        mx[u] = max(mx.get(u, 0), r[1], r[2])
    y, x0, span = 62, 12, 330
    for r in rows:
        u = r[4] if len(r) > 4 else '%'
        m = vmax or mx[u]
        out += T(12, y + 13, r[0], '', L) + (T(428, y + 13, r[3], 'f-s', 'end') if r[3] else '')
        for k, (v, c) in enumerate(((r[1], 'b1'), (r[2], 'b0'))):
            yy, w = y + 20 + k * 19, max(2, span * v / m)
            out += f'<rect x="{x0}" y="{yy}" width="{w:.1f}" height="15" rx="3" class="f-{c}"{CS if k else ''}/>' + T(round(x0 + w + 8, 1), yy + 12, _num(v, u), 'f-n' if k == 0 else '', L)
        y += 70
    y += 4 if foot else -8
    if foot:
        for s in ([foot] if isinstance(foot, str) else foot):
            out += T(12, y + 8, s, 'f-s', L)
            y += 17
    return narrow(y + 2, out)


def forest1(title, left, right, rows, lo, hi, ticks, foot=''):
    """rows: (label, estimate, low, high) or (label, estimate) when the page gives no interval."""
    x0, x1 = 20, 420
    X = lambda v: round(x0 + (x1 - x0) * (log(v) - log(lo)) / (log(hi) - log(lo)), 1)
    out = T(12, 22, title, 'f-h', L) + T(X(1) - 10, 44, '\u2190 ' + left, 'f-s', 'end') + T(X(1) + 10, 44, right + ' \u2192', 'f-s', L)
    y = 54
    for r in rows:
        txt = f'{r[1]:g}' + (f' ({r[2]:g} to {r[3]:g})' if len(r) > 2 else '')
        out += T(12, y + 15, r[0], '', L) + T(428, y + 15, txt, '', 'end')
        out += f'<line x1="{X(1)}" y1="{y + 20}" x2="{X(1)}" y2="{y + 41}" class="f-dash"/>'
        if len(r) > 2:
            out += f'<line x1="{X(r[2])}" y1="{y + 30}" x2="{X(r[3])}" y2="{y + 30}" class="f-l" style="stroke-width:2.5"/>'
        out += f'<rect x="{X(r[1]) - 6:.1f}" y="{y + 24}" width="12" height="12" rx="2" class="f-b1"/>'
        y += 44
    out += line(x0, y + 4, x1, y + 4, 'f-grid')
    for t in ticks:
        out += line(X(t), y + 4, X(t), y + 9, 'f-grid') + T(X(t), y + 25, f'{t:g}', 'f-s')
    y += 34
    for s in ([foot] if isinstance(foot, str) and foot else foot):
        out += T(12, y + 10, s, 'f-s', L)
        y += 17
    return narrow(y + 2, out)


NS = 'no clear difference'
NI = 'non-inferior'
TB = {
 # k41
 'syntax': ('SYNTAX', 'Surgery', 'Stents', [('Five years, everyone: death, stroke, MI or repeat', 26.9, 37.3, ''), ('Middle SYNTAX score', 25.8, 36.0, ''), ('High SYNTAX score', 26.8, 44.0, ''), ('Death at ten years', 24, 28, NS)], 'Low score: no significant difference. The gap grows with complexity.'),
 'freedom': ('FREEDOM: diabetes, five years', 'Surgery', 'Stents', [('Death, infarction or stroke', 18.7, 26.6, 'P = 0.005'), ('Stroke', 5.2, 2.4, 'the price of surgery')]),
 'excel': ('Left main disease, five years', 'Surgery', 'Stents', [('EXCEL: death, stroke or MI', 19.2, 22.0, 'P = 0.13'), ('EXCEL: death', 9.9, 13.0, ''), ('NOBLE: main outcome', 19, 28, 'surgery superior'), ('NOBLE: death', 9, 9, 'the same'), ('Four trials pooled: death', 10.2, 11.2, NS), ('Pooled: later infarction', 2.6, 6.2, 'more with stents')]),
 'fame3': ('FAME 3: three-vessel disease', 'Surgery', 'Stents (wire guided)', [('One year: death, MI, stroke or repeat', 6.9, 10.6, 'stents failed'), ('Five years: death, stroke or MI', 14, 16, NS), ('Five years: infarction', 5, 8, ''), ('Five years: repeat procedure', 8, 16, '')]),
 'ischemia': ('ISCHEMIA: stable disease', 'Angiogram first', 'Tablets first', [('Six months: main outcome', 5.3, 3.4, 'early harm'), ('Five years: main outcome', 16.4, 18.2, NS), ('Eleven years: death', 25.8, 26.9, NS)]),
 'stich': ('STICH: ejection fraction 35% or less', 'Surgery', 'Tablets alone', [('Death at median 56 months', 36, 41, 'P = 0.12'), ('Death at ten years', 58.9, 66.1, 'hazard ratio 0.84')], 'The gain took ten years to show.'),
 'revived': ('REVIVED: ejection fraction 35% or less', 'Stents', 'Tablets alone', [('Death or heart failure admission', 37.2, 38.0, NS)], 'Hazard ratio 0.99 (0.78 to 1.27). Compare with STICH.'),
 'art': ('ART: one mammary or two', 'Two mammaries', 'One mammary', [('Death at ten years', 20.3, 21.2, NS), ('Death at fifteen years', 37.8, 37.6, NS)]),
 'offpump': ('Off-pump or on-pump', 'Off-pump', 'On-pump', [('ROOBY, one year: main outcome', 9.9, 7.4, 'worse off-pump'), ('ROOBY, five years: death', 15.2, 11.9, 'worse off-pump'), ('CORONARY, five years: main outcome', 23.1, 23.6, NS), ('GOPCABE, one year: main outcome', 13.1, 14.0, NS)], 'ROOBY grafts open at one year: 82.6% off-pump, 87.8% on-pump.'),
 'partner3': ('PARTNER 3: low surgical risk', 'TAVI', 'Surgery', [('One year: death, stroke or readmission', 8.5, 15.1, 'TAVI better'), ('Five years: same outcome', 22.8, 27.2, 'no longer significant'), ('Five years: death', 10.0, 8.2, ''), ('Seven years: valve failure', 6.9, 7.5, ''), ('Seven years: valve thrombosis', 5.2, 0.9, 'more with TAVI')]),
 'evolut': ('Evolut Low Risk: the lines move', 'TAVI', 'Surgery', [('Two years: death or disabling stroke', 5.3, 6.7, NI), ('Five years: same outcome', 15.5, 16.4, ''), ('Six years: same outcome', 23.3, 20.4, NS), ('Seven years: repeat procedure', 9.8, 6.0, 'P = 0.02'), ('New pacemaker at 30 days', 17.4, 6.1, '')]),
 'notion': ('NOTION and NOTION-2', 'TAVI', 'Surgery', [('Ten years: death, stroke or MI', 65.5, 65.5, 'the same'), ('Ten years: severe deterioration', 1.5, 10.0, ''), ('Ten years: valve failure', 9.7, 13.8, NS), ('Bicuspid, one year: main outcome', 14.3, 3.9, 'interval 0.8 to 18.5')], 'Bicuspid: only 100 patients, so this is a warning and not proof.'),
 'dedicate': ('DEDICATE and UK TAVI, one year', 'TAVI', 'Surgery', [('DEDICATE: death or stroke', 5.4, 10.0, ''), ('UK TAVI: death', 4.6, 6.6, NI), ('UK TAVI: pacemaker', 14.2, 7.3, 'price of TAVI'), ('UK TAVI: vascular injury', 10.3, 2.4, 'price of TAVI'), ('UK TAVI: bleeding', 7.2, 20.2, 'price of surgery')]),
 'earlyas': ('Severe stenosis without symptoms', 'Early valve', 'Watch', [('RECOVERY, ten years: operative or cardiac death', 1, 19, ''), ('RECOVERY: death from any cause', 15, 32, ''), ('EARLY TAVR: death, stroke or admission', 26.8, 45.3, ''), ('EARLY TAVR: death', 8.4, 9.2, '')], 'In EARLY TAVR the gain is in admissions, not in deaths.'),
 'realign': ('RE-ALIGN: stopped for harm', 'Dabigatran', 'Warfarin', [('Stroke', 5, 0, ''), ('Major bleeding', 4, 2, 'all pericardial')]),
 'ctsnsev': ('Severe ischaemic mitral leak, two years', 'Repair', 'Replacement', [('Death', 19.0, 23.2, NS), ('Leak back', 58.8, 3.8, 'repair fails often')]),
 'ctsnmod': ('Moderate ischaemic mitral leak, two years', 'CABG and repair', 'CABG alone', [('Death', 10.0, 10.6, NS), ('Leak left behind', 11.2, 32.3, '')], 'Repair also brought more neurological events and atrial arrhythmia.'),
 'coapt': ('Same clip, opposite results', 'Clip', 'Tablets alone', [('COAPT, two years: death', 29.1, 46.1, 'clip better'), ('COAPT, five years: death', 57.3, 67.2, ''), ('MITRA-FR, one year: death or admission', 54.6, 51.3, 'no benefit')]),
 'matterhorn': ('MATTERHORN: secondary mitral leak', 'Clip', 'Surgery', [('One year: main outcome', 16.7, 22.5, NI), ('30 days: major events', 14.9, 54.8, '')]),
 'ukmini': ('UK Mini Mitral', 'Small incision', 'Sternotomy', [('One year: death, redo or admission', 5.4, 6.1, '')], ['Physical function at 12 weeks: 0.68 points apart (\u22121.89 to 3.26).', 'No difference. Repair rate about 96% in both.'], 20),
 'ctsntr': ('Tricuspid ring at mitral surgery, two years', 'Ring added', 'Mitral alone', [('Reoperation, progression or death', 3.9, 10.2, ''), ('Leak got worse', 0.6, 6.1, ''), ('Pacemaker', 14.1, 2.5, 'the price')]),
 'trihf': ('TRIC-I-HF: tricuspid clip, three years', 'Clip', 'Tablets alone', [('Alive with no heart failure admission', 52.4, 21.0, '')], ['Win ratio: 2.42 here, 1.48 in TRILUMINATE, where all the gain', 'was in quality of life.'], 100),
 # k42
 'ease': ('EASE: surgery within 48 hours', 'Early surgery', 'Usual timing', [('In-hospital death or embolism', 3, 23, ''), ('Death at six months', 3, 5, 'no different')], 'The gain is in emboli. 76 patients.'),
 'poet': ('POET and POET II', 'Tablets / stop early', 'Full IV course', [('POET: main outcome', 9.0, 12.1, NI), ('POET II: main outcome', 8.2, 10.7, NI), ('POET II: relapse', 5.1, 1.6, 'higher if stopped early')]),
 'laaos': ('LAAOS III, 3.8 years', 'Appendage closed', 'Left open', [('Stroke or embolism', 4.8, 7.0, 'hazard ratio 0.67')], 'About 45 closures to prevent one stroke or embolus (100 \u00f7 2.2).', 10),
 'ctsnaf': ('CTSN ablation at mitral surgery', 'Ablation', 'No ablation', [('Free of AF at 6 and 12 months', 63.2, 29.4, ''), ('Pacemakers per 100 patient-years', 21.5, 8.1, 'the price', '')]),
 'raterhythm': ('New AF after surgery: 523 randomised', 'Rate control', 'Rhythm control', [('Days in hospital', 5.1, 5.0, NS, 'days')], 'By 60 days over 90% in both groups had a stable rhythm.', 10),
 'palacs': ('PALACS: cut behind the heart', 'Pericardium opened', 'Left closed', [('Atrial fibrillation', 17, 32, ''), ('Pericardial effusion', 12, 21, '')]),
 'instead': ('INSTEAD-XL: quiet type B dissection', 'Stent and tablets', 'Tablets', [('Dead at two years', 11, 4, 'no benefit'), ('Aortic death at five years', 6.9, 19.3, ''), ('Any death at five years', 11.1, 19.3, NS)], 'Two-year figures are 100 minus survival (89% and 96%).'),
 'titre2': ('When to transfuse', 'Wait (restrictive)', 'Early (liberal)', [('TITRe2: infection or ischaemia', 35.1, 33.0, NS), ('TITRe2: death', 4.2, 2.6, 'P = 0.045'), ('TRICS III: main outcome', 11.4, 12.5, NI), ('TRICS III: death', 3.0, 3.6, '')], 'The TITRe2 death signal was not seen in the larger trial.'),
 'sirs': ('Steroids on bypass', 'Steroid', 'Placebo', [('SIRS: death', 4, 5, NS), ('SIRS: death or major morbidity', 24, 24, 'the same'), ('DECS: main outcome', 7.0, 8.5, 'P = 0.07')]),
 'atacas': ('Tranexamic acid', 'Tranexamic acid', 'Placebo', [('ATACAS: death or clots', 16.7, 18.1, 'no extra clots'), ('Reoperation for bleeding', 1.4, 2.8, 'halved'), ('Seizures', 0.7, 0.1, 'the price')], 'OPTIMAL: seizures 1.0% on high dose, 0.4% on low dose.'),
 'iabpshock': ('IABP-SHOCK II, 30 days', 'Balloon pump', 'No balloon', [('Death', 39.7, 41.3, NS)], 'No difference in lactate, kidneys, bleeding or limb ischaemia.', 60),
 'danger': ('DanGer Shock, 180 days', 'Impella CP', 'Usual care', [('Death', 45.8, 58.5, 'hazard ratio 0.74'), ('Serious harm', 24.0, 6.2, 'the price'), ('Dialysis', 41.9, 26.7, 'the price')]),
 'ecls': ('ECLS-SHOCK, 30 days', 'Early VA-ECMO', 'Usual care', [('Death', 47.8, 49.0, NS), ('Bleeding', 23.4, 9.6, 'more'), ('Limb vessel trouble', 11.0, 3.8, 'more')]),
 'lvad': ('Two generations of pump', 'Newer option', 'Older option', [('REMATCH, one year: alive', 52, 25, 'pump v tablets'), ('REMATCH, two years: alive', 23, 8, 'pump v tablets'), ('MOMENTUM 3, two years: no event', 76.9, 64.8, 'HM3 v HMII'), ('MOMENTUM 3, five years: alive', 58.4, 43.7, 'HM3 v HMII')], ['Event: disabling stroke, or surgery to replace or remove the pump.', 'HM3 and HMII: HeartMate 3 and HeartMate II.'], 100),
 'dcd': ('DCD heart transplant, six months', 'After circulatory death', 'After brain death', [('Alive', 94, 90, NI)], '', 100),
 'svr': ('Norwood: which shunt', 'RV to PA conduit', 'BT shunt', [('One year: alive, no transplant', 74, 64, 'conduit better'), ('Twelve years', 59, 54, 'no longer significant')], '', 100),
 'bcas': ('Boston trial: arterial switch', 'Circulatory arrest', 'Low-flow bypass', [('Motor score 80 or less at one year', 27, 12, 'worse after arrest')], 'The longer the arrest, the worse the result.', 40),
 # k43
 'jcog': ('JCOG0802: 2 cm or less', 'Segmentectomy', 'Lobectomy', [('Alive at five years', 94.3, 91.1, 'hazard ratio 0.663'), ('Local relapse', 10.5, 5.4, 'worse after segment')], 'The paradox: twice the local relapse, yet fewer deaths.', 100),
 'calgb': ('CALGB 140503: 2 cm or less, five years', 'Sublobar', 'Lobar', [('Alive and free of disease', 63.6, 64.1, NI), ('Alive', 80.3, 78.9, '')], '', 100),
 'z0030': ('ACOSOG Z0030', 'Full dissection', 'Sampling', [('Median survival', 8.5, 8.1, NS, 'years'), ('Disease-free at five years', 68, 69, NS)], 'Only if thorough sampling in theatre was clear.'),
 'violet': ('VIOLET: lobectomy', 'Keyhole (VATS)', 'Open', [('Hospital stay', 4, 5, '', 'days')], ['Physical function at 5 weeks 4.65 points better with VATS.', 'Complications in hospital: relative risk 0.74.']),
 'aster': ('Staging the mediastinum', 'Endosonography first', 'Mediastinoscopy', [('ASTER: sensitivity', 94, 79, 'both in turn v surgery'), ('ASTER: needless thoracotomy', 7, 18, '')], ['MEDIASTrial: after negative endosonography, unexpected N2 was', '8.8% without mediastinoscopy and 7.7% with it. Non-inferior.'], 100),
 'cm816': ('CheckMate 816', 'Nivolumab and chemo', 'Chemo', [('No cancer left in the specimen', 24.0, 2.2, ''), ('Reached surgery', 83.2, 75.4, ''), ('Alive at five years', 65.4, 55.0, 'P = 0.048')], 'Event-free survival: 31.6 against 20.8 months.', 100),
 'kn671': ('Immunotherapy before and after', 'Immunotherapy added', 'Chemo and placebo', [('KEYNOTE-671, two years: event-free', 62.4, 40.6, ''), ('KEYNOTE-671, three years: alive', 71, 64, 'hazard ratio 0.72'), ('CheckMate 77T, 18 months: event-free', 70.2, 50.0, '')], '', 100),
 'adaura': ('ADAURA: EGFR-mutated, resected', 'Osimertinib', 'Placebo', [('Disease-free at two years', 89, 52, ''), ('Alive at five years', 88, 78, 'hazard ratio 0.49')], '', 100),
 'lungart': ('Lung ART: resected N2', 'Radiotherapy', 'None', [('Disease-free at three years', 47, 44, NS), ('Severe late heart or lung harm', 11, 5, 'the price')]),
 'int0139': ('Intergroup 0139: N2 disease', 'Surgery added', 'Chemoradiotherapy', [('Median survival', 23.6, 22.2, NS, 'months'), ('Time without progression', 12.8, 10.5, '', 'months')], '14 of 16 treatment deaths with surgery followed pneumonectomy.'),
 'pacific': ('PACIFIC: unresectable stage III, five years', 'Durvalumab', 'Placebo', [('Alive', 42.9, 33.4, ''), ('No progression', 33.1, 19.0, '')]),
 'stars': ('SABR against surgery, three years', 'SABR', 'Surgery', [('Two small trials pooled: alive', 95, 79, 'only 58 patients'), ('Revised STARS, matched: alive', 91, 91, 'the same')], 'One death against six in the pooled trials. Not enough to decide.', 100),
 'pulmicc': ('PulMiCC: bowel cancer in the lung', 'Metastasectomy', 'Monitoring', [('Median survival', 3.5, 3.8, NS, 'years')], '93 patients. About 30% were alive at five years without surgery.'),
 'mars': ('MARS: mesothelioma', 'Pleuropneumonectomy', 'No surgery', [('Median survival', 14.4, 19.5, '', 'months')], 'Three of the surgical group died in hospital.'),
 'mars2': ('MARS 2: mesothelioma', 'Decortication added', 'Chemotherapy', [('Median survival', 19.3, 24.8, '', 'months')], 'Serious events 3.6 times as frequent with surgery.'),
 'mist': ('Clot-busters for empyema', 'Drug', 'Placebo or standard care', [('MIST1 streptokinase: death or surgery', 31, 27, 'does not work'), ('MIST2 tPA with DNase: sent to surgery', 4, 16, 'works')], 'DNase alone sent more to surgery: 39%. Use both or neither.'),
 'time2': ('TIME2: malignant effusion', 'Indwelling catheter', 'Talc slurry', [('Further procedure', 6, 22, ''), ('Adverse event (21 of 52, 7 of 54)', 40, 13, 'more with catheter'), ('First hospital stay', 0, 4, '', 'days')], 'Breathlessness over six weeks: no difference.'),
 'ptxwatch': ('Primary pneumothorax: watch or drain', 'Watch', 'Drain', [('Lung up by eight weeks', 94.4, 98.5, NI)], '85% of the watched group never needed a procedure.', 100),
 'cross': ('CROSS', 'Chemoradiotherapy first', 'Surgery alone', [('Clear margins', 92, 69, ''), ('Alive at ten years', 38, 25, '')], 'Median survival: 49.4 against 24.0 months.', 100),
 'esopec': ('ESOPEC: adenocarcinoma', 'FLOT', 'CROSS', [('Alive at three years', 57.4, 50.7, 'hazard ratio 0.70'), ('Death by 90 days after surgery', 3.1, 5.6, '')]),
 'mio': ('Smaller cuts for oesophagectomy', 'Minimally invasive', 'Open', [('TIME: lung infection, two weeks', 9, 29, ''), ('MIRO: major complication', 36, 64, ''), ('MIRO: major lung complication', 18, 30, ''), ('MIRO: alive at three years', 67, 55, 'intervals overlap')]),
 'sano': ('SANO, two years', 'Watch', 'Surgery', [('Alive', 74, 71, NI)], 'Only after no cancer was found on checks following treatment.', 100),
 'mgtx': ('MGTX, three years', 'Thymectomy', 'Prednisone alone', [('Weakness score (lower is better)', 6.15, 8.99, '', ''), ('Prednisone, alternate days', 44, 60, '', 'mg'), ('Admitted for a flare-up', 9, 37, '')]),
}

FO = {
 'radial': ('RADIAL: radial artery against vein', 'radial better', 'vein better', [('Five years: events', .67), ('Five years: blocked graft', .44), ('Ten years: death, MI or repeat', .73, .61, .88), ('Ten years: death or MI', .77, .63, .94)], .33, 1.5, (.4, .6, .8, 1, 1.25), 'Hazard ratios. Six trials, 1,036 patients.'),
 'bart': ('BART: death at 30 days', 'aprotinin better', 'aprotinin worse', [('Aprotinin against both others', 1.53, 1.06, 2.22)], .5, 3, (.5, 1, 2, 3), ['Deaths 6.0%, 3.9% and 4.0%. Massive bleeding 9.5% against 12.1%.', 'Less bleeding, but more deaths.']),
 'stress': ('STRESS: steroid in the prime, infants', 'steroid better', 'steroid worse', [('Chance of a worse outcome', .86, .71, 1.05)], .5, 1.5, (.6, .8, 1, 1.25), ['Odds ratio. The interval crosses 1, so not proven.', 'Insulin for high glucose: 19.0% against 6.7%.']),
 'screening': ('CT screening: deaths from lung cancer', 'fewer deaths', 'more deaths', [('NLST, everyone', .80, .733, .932), ('NELSON, men, ten years', .76, .61, .94)], .5, 1.25, (.5, .6, .8, 1, 1.2), ['NLST: a 20% fall (6.8 to 26.7), shown here as a ratio.', 'NELSON women: 0.67, not significant at ten years.']),
 'nettrr': ('NETT: risk of death after surgery', 'surgery better', 'surgery worse', [('Upper lobe, low exercise', .47), ('Everyone, five years', .86), ('Not upper lobe, high exercise', 2.06)], .33, 3, (.4, .6, 1, 1.5, 2.5), 'Risk ratios. Who you choose decides the result.'),
}


def tb_gotice():
    """GOT ICE: three temperature bands for the arch."""
    X = lambda t: 30 + (t - 16) / 14 * 380
    b = T(12, 22, 'GOT ICE: how cold for the arch', 'f-h', L)
    for a, c, n, k in ((16, 20, 'Deep', 'b1'), (20.1, 24, 'Low-moderate', 'ok'), (24.1, 28, 'High-moderate', 'b0')):
        b += f'<rect x="{X(a):.1f}" y="40" width="{X(c) - X(a) - 3:.1f}" height="44" rx="6" class="f-{k}"/>' + T((X(a) + X(c)) / 2, 67, n, 'f-n')
    for t in (20, 24, 28):
        b += line(X(t), 84, X(t), 92, 'f-grid') + T(X(t), 108, f'{t} °C', 'f-s')
    b += T(12, 136, ['Thinking at 4 weeks: low-moderate was non-inferior to deep.', 'Verbal memory: better kept with deep than with high-moderate.', 'All three groups had brain perfusion. All lost some grey matter.'], 'f-s', L)
    return narrow(180, b)


for _k, _v in TB.items():
    globals()['tb_' + _k] = (lambda v: lambda: bars2(*v))(_v)
for _k, _v in FO.items():
    globals()['tb_' + _k] = (lambda v: lambda: forest1(*v))(_v)
del _k, _v

# heading fragment -> figure, used once by a one-off script wrote the !fig lines
WHERE = {'SYNTAX:': 'syntax', 'FREEDOM': 'freedom', 'EXCEL': 'excel', 'FAME 3': 'fame3', 'ISCHEMIA': 'ischemia', 'STICH': 'stich', 'REVIVED': 'revived', 'ART:': 'art', 'RADIAL': 'radial', 'ROOBY': 'offpump',
 'PARTNER 3': 'partner3', 'Evolut': 'evolut', 'NOTION': 'notion', 'DEDICATE': 'dedicate', 'RECOVERY': 'earlyas', 'RE-ALIGN': 'realign', 'CTSN severe': 'ctsnsev', 'CTSN moderate': 'ctsnmod', 'COAPT': 'coapt', 'MATTERHORN': 'matterhorn',
 'UK Mini': 'ukmini', 'CTSN tricuspid': 'ctsntr', 'TRILUMINATE': 'trihf', 'EASE': 'ease', 'POET': 'poet', 'LAAOS': 'laaos', 'CTSN ablation': 'ctsnaf', 'Rate or rhythm': 'raterhythm', 'PALACS': 'palacs', 'INSTEAD': 'instead', 'GOT ICE': 'gotice',
 'TITRe2': 'titre2', 'SIRS': 'sirs', 'BART': 'bart', 'ATACAS': 'atacas', 'IABP-SHOCK': 'iabpshock', 'DanGer': 'danger', 'ECLS': 'ecls', 'REMATCH': 'lvad', 'DCD heart': 'dcd', 'Single Ventricle': 'svr', 'Boston': 'bcas', 'STRESS': 'stress',
 'JCOG0802': 'jcog', 'CALGB': 'calgb', 'ACOSOG': 'z0030', 'NLST': 'screening', 'VIOLET': 'violet', 'ASTER': 'aster', 'CheckMate 816': 'cm816', 'KEYNOTE-671': 'kn671', 'ADAURA': 'adaura', 'Lung ART': 'lungart', 'Intergroup': 'int0139', 'PACIFIC': 'pacific',
 'STARS': 'stars', 'PulMiCC': 'pulmicc', 'MARS:': 'mars', 'MARS 2': 'mars2', 'MIST1': 'mist', 'TIME2': 'time2', 'Leave the pneumothorax': 'ptxwatch', 'NETT': 'nettrr', 'CROSS:': 'cross', 'ESOPEC': 'esopec', 'TIME and MIRO': 'mio', 'SANO': 'sano', 'MGTX': 'mgtx'}
