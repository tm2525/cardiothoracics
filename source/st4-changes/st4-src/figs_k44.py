"""Drawing for the page k44, Syllabus gaps: basic science (1 January 2027)."""
from figs import svg, T, box, arrow, line


def k44_cord():
    """Spinal cord supply: one front artery, segmental feeders, and a network fed from both ends."""
    b = ''
    b += '<rect x="330" y="30" width="60" height="420" rx="26" class="f-b0"/>'
    b += '<line x1="360" y1="40" x2="360" y2="440" style="stroke:#c0392b;stroke-width:5"/>'
    b += T(360, 22, 'Spinal cord, front view', 'f-n')
    b += '<rect x="596" y="30" width="34" height="420" rx="14" style="fill:#c0392b;opacity:.25"/>'
    b += T(613, 22, 'Aorta', 'f-n')
    for i, y in enumerate((130, 180, 230, 340, 400)):
        b += f'<path d="M596 {y} C 530 {y - 6}, 470 {y - 14}, 392 {y - 18}" style="fill:none;stroke:#c0392b;stroke-width:2;opacity:.7"/>'
    b += '<path d="M596 292 C 530 286, 440 270, 412 250 C 400 238, 372 234, 362 262" style="fill:none;stroke:#c0392b;stroke-width:6"/>'
    b += box(424, 296, 166, 42, ['Adamkiewicz artery', 'T8 to L1, mostly left'], 'warn')
    b += box(434, 62, 150, 40, ['Segmental arteries', 'at many levels'], 'b1')
    b += box(10, 30, 210, 50, ['From above:', 'subclavian arteries'], 'ok', 'f-n')
    b += box(10, 400, 210, 50, ['From below:', 'internal iliac arteries'], 'ok', 'f-n')
    b += box(10, 170, 210, 130, ['Network in the canal', 'and the back muscles', '', 'In pigs: wider at 24 hours,', 'rebuilt over 5 days'], 'b1')
    b += arrow(115, 80, 115, 168) + arrow(115, 400, 115, 302)
    b += arrow(220, 210, 328, 210) + arrow(220, 260, 328, 260)
    b += T(274, 120, ['Anterior spinal', 'artery'], 'f-n') + arrow(300, 128, 354, 110)
    return svg(470, b)
