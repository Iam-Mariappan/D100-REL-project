"""Build the management summary presentation for the D10 design change impact analysis.

Usage: python make_mgmt_presentation.py <output.pptx>
Requires python-pptx.
"""
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

NAVY = RGBColor(0x0B, 0x2A, 0x4A)
BLUE = RGBColor(0x1F, 0x5F, 0xA8)
LIGHT = RGBColor(0xEA, 0xF0, 0xF8)
GREY = RGBColor(0x59, 0x59, 0x59)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED = RGBColor(0xC0, 0x39, 0x2B)
AMBER = RGBColor(0xE0, 0x8E, 0x0B)
GREEN = RGBColor(0x2E, 0x8B, 0x57)
FONT = "Calibri"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
TOTAL = 9


def tb(slide, x, y, w, h, text="", size=16, bold=False, color=GREY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    r.font.name = FONT
    return box


def bullets(slide, x, y, w, h, items, size=16, color=GREY, gap=6):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        head, _, rest = item.partition("::")
        if rest:
            r1 = p.add_run()
            r1.text = "\u2022 " + head.strip() + " "
            r1.font.bold = True
            r1.font.size = Pt(size)
            r1.font.color.rgb = NAVY
            r1.font.name = FONT
            r2 = p.add_run()
            r2.text = rest.strip()
            r2.font.size = Pt(size)
            r2.font.color.rgb = color
            r2.font.name = FONT
        else:
            r = p.add_run()
            r.text = "\u2022 " + item
            r.font.size = Pt(size)
            r.font.color.rgb = color
            r.font.name = FONT
    return box


def rect(slide, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
    s.shadow.inherit = False
    return s


def base(title, n, subtitle=None):
    s = prs.slides.add_slide(BLANK)
    rect(s, 0, 0, 13.333, 1.05, NAVY)
    tb(s, 0.5, 0.12, 12.3, 0.85, title, size=28, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 0.5, 7.05, 10.5, 0.35,
       "AMD D10 design change review | figures are estimates from document review, not measurements | KONE Internal",
       size=10, color=GREY)
    tb(s, 11.8, 7.05, 1.1, 0.35, f"{n} / {TOTAL}", size=10, color=GREY, align=PP_ALIGN.RIGHT)
    if subtitle:
        tb(s, 0.5, 1.15, 12.3, 0.5, subtitle, size=16, bold=True, color=BLUE)
    return s


def table(slide, x, y, w, rows, col_w, size=13, row_h=0.5, head_fill=BLUE, rating_col=None):
    shape = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(row_h * len(rows)))
    t = shape.table
    for j, cw in enumerate(col_w):
        t.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        t.rows[i].height = Inches(row_h)
        for j, text in enumerate(row):
            c = t.cell(i, j)
            c.margin_left = c.margin_right = Inches(0.08)
            c.margin_top = c.margin_bottom = Inches(0.04)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = c.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = text
            r.font.size = Pt(size)
            r.font.name = FONT
            c.fill.solid()
            if i == 0:
                c.fill.fore_color.rgb = head_fill
                r.font.bold = True
                r.font.color.rgb = WHITE
            else:
                c.fill.fore_color.rgb = LIGHT if i % 2 else WHITE
                r.font.color.rgb = RGBColor(0x26, 0x26, 0x26)
                if rating_col is not None and j == rating_col:
                    r.font.bold = True
                    r.font.color.rgb = {"High": RED, "Medium": AMBER, "Low": GREEN}.get(text, GREY)
    return t


def callout(slide, x, y, w, h, big, small, color):
    rect(slide, x, y, w, h, WHITE, line=color)
    rect(slide, x, y, 0.12, h, color)
    tb(slide, x + 0.25, y + 0.1, w - 0.35, 0.8, big, size=30, bold=True, color=color)
    tb(slide, x + 0.25, y + 0.95, w - 0.35, h - 1.0, small, size=13, color=GREY)


# 1 Title
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, NAVY)
rect(s, 0.6, 3.05, 1.6, 0.07, AMBER)
tb(s, 0.6, 1.5, 12, 1.5, "AMD D10 drive: 48 V SMPS supply and 3 m motor and encoder cables", size=38, bold=True, color=WHITE)
tb(s, 0.6, 3.3, 12, 0.6, "Design change impact review: summary for management", size=22, color=RGBColor(0xCF, 0xDD, 0xEE))
tb(s, 0.6, 6.3, 12, 0.8,
   "Based on: D10 schematic 51222157D02 G01, Functional Description 51222157D04 F, L1 choke datasheet, motor specification 903360D02, Mean Well LRS-150 datasheet. Document review only; no measurements.",
   size=13, color=RGBColor(0xCF, 0xDD, 0xEE))

# 2 Executive summary
s = base("Summary and decision requested", 2)
bullets(s, 0.5, 1.3, 7.4, 5.5, [
    "What changes:: the transformer is replaced by a 48 V SMPS (DC link about 35 V to about 47 V), and both the motor and encoder cables grow from a short lead to 3 m.",
    "Verdict:: feasible, but not ready for release. Eleven review findings, six rated High, must be closed first.",
    "Why:: several parts were sized for the old 28-45 V range. At 47 V they have almost no margin. A 3 m cable adds ringing, noise and stress on a choke (L1) that has never been tested.",
    "Lab status:: software and functions work with the SMPS. That check does not show component stress, so the High items remain open.",
    "Effort:: mostly measurements and parts verification. Possible hardware changes are a higher-rated V21 or C12, an output damping network, or a different choke.",
], size=16, gap=10)
rect(s, 8.3, 1.4, 4.5, 5.4, LIGHT)
tb(s, 8.5, 1.5, 4.1, 0.5, "Decisions requested", size=20, bold=True, color=NAVY)
bullets(s, 8.5, 2.1, 4.1, 4.6, [
    "Approve the validation plan (cable tests plus the 48 V checks).",
    "Request written 48 V confirmation from the motor supplier.",
    "Agree on the go/no-go gates (slide 8).",
    "Provide the missing data (slide 9).",
    "Accept that hardware changes may follow the test results.",
], size=15, gap=8)

# 3 Changes at a glance
s = base("The two changes at a glance", 3)
table(s, 0.5, 1.4, 12.3, [
    ["Parameter", "Existing design", "New design"],
    ["DC link source", "Transformer, rectified on board", "LRS-150-48 SMPS through the same rectifier"],
    ["DC link voltage", "About 35 V (28-42 V; about 45 V at connector rating)", "About 47 V, fixed (46.6-47.8 V)"],
    ["Braking limit (phases shorted)", "48 V, about 6 V above the 42 V maximum", "48 V is only 1 V above normal; value in lab firmware to be confirmed"],
    ["Energy C12 can absorb before the limit", "About 2.5 J", "About 0.2 J"],
    ["Motor cable / encoder cable", "Short lead / short lead", "3 m / 3 m"],
    ["Battery input (20-30 V)", "Retained", "Retained, not charged by the SMPS"],
], [3.6, 4.2, 4.5], size=14, row_h=0.62)
tb(s, 0.5, 5.95, 12.3, 0.9,
   "The old design reached about 42-45 V only at high mains. The new design runs at 47 V all the time, and the 3 m cables make the switching effects about 1.34 times larger than they would be at 35 V.",
   size=14, color=NAVY)

# 4 Findings
s = base("Review findings that must be closed (High)", 4)
table(s, 0.5, 1.35, 12.3, [
    ["#", "Finding", "Why it matters", "Action"],
    ["F1", "Braking window too narrow", "Phases would be shorted almost every stop; extra current through L1 and motor", "Set threshold between SMPS maximum and 53.3 V; measure worst-case braking"],
    ["F2", "V21 protection diode at its working voltage", "Leakage and heating at 48 V; clamps near 77 V, above L1 rating", "Measure leakage; evaluate higher-rated part"],
    ["F3", "C12 voltage rating unknown", "A 50 V part would have no margin at 48.5 V", "Confirm in BOM; use 63 V or higher"],
    ["F4", "L1 rated 3 A (6 A for 1 s)", "Motor duty needs 4.6-6.9 A; 6 A during balancing", "Thermal and peak-current tests; alternative ready"],
    ["F5", "MOSFET margin with cable ringing", "100 V parts at 47 V, plus up to 2x reflection at the motor", "Measure V_DS (limit 80 V); output damping if needed"],
    ["F6", "Encoder inputs: noise and no ESD clamp", "Weak pull-ups; 3 m cable beside motor cable", "Count test, noise measurement, add protection"],
], [0.6, 3.1, 4.9, 3.7], size=12, row_h=0.7)
tb(s, 0.5, 6.35, 12.3, 0.65,
   "Medium findings: flyback stress and EMI at 47 V (F7), motor and connector specified to 45 V (F8), firmware constants (F9), SMPS overload and overvoltage latch (F10). Low: documents still describe the transformer design (F11).",
   size=13, color=GREY)

# 5 48 V numbers
s = base("Change 1: the 47 V DC link", 5, "Margins shrink because the design was built around 35 V")
callout(s, 0.5, 1.9, 3.9, 2.4, "2.5 J to 0.2 J", "Energy the DC link capacitor can absorb in braking before the 48 V limit (about 90 % less).", RED)
callout(s, 4.7, 1.9, 3.9, 2.4, "2.9x to 2.1x", "Rated voltage of the 100 V power MOSFETs against the DC link, before any overshoot.", AMBER)
callout(s, 8.9, 1.9, 3.9, 2.4, "47 V vs 45 V", "Operating voltage against the motor DC-link and X4 connector specification. No supplier confirmation yet.", AMBER)
bullets(s, 0.5, 4.6, 12.3, 2.4, [
    "Flyback supply:: the 100 Hz ripple that spread its switching frequency is gone, so EMI is no longer spread and the frequency shifts. Secondary diode stress rises 34 %.",
    "Measurement and firmware:: U_DC and U_LINE scaling (about 60 V full scale) and the 21 V, 18 V and 48 V thresholds were set for 35 V.",
    "SMPS limits:: output shuts off above 55.2 V until mains is cycled; overload hiccup at 110-140 % of 158 W. Peak door demand is estimated at 120-130 W.",
], size=15, gap=8)

# 6 cable
s = base("Change 2: the 3 m motor and encoder cables", 6, "The motor output has only choke L1 as filtering")
table(s, 0.5, 1.8, 12.3, [
    ["Effect", "Expected size (estimate)", "Part affected", "Rating"],
    ["Ringing and overshoot", "Resonance about 2.4-3.4 MHz; up to about 2x DC link at the motor end", "Power MOSFETs, L1", "High"],
    ["Choke stress", "Choke 3 A (6 A for 1 s); duty 4.6-6.9 A, balancing 6 A", "L1", "High"],
    ["Encoder noise", "Pulse of about 0.3-3 V at the input against 1.9 V / 2.8 V thresholds", "X10 inputs SNS0, SNS1", "High"],
    ["Current spikes", "0.4-1.5 A per switching edge; margin to the 13.5 A trip about 2x", "Current sensing, overcurrent", "Medium"],
    ["Voltage drop", "About 1.3 V at 8.6 A; matters on 20 V battery", "Door speed in battery mode", "Medium"],
    ["Emissions", "3 m cable acts as antenna for the 20 kHz edges", "Whole operator", "Medium"],
], [2.5, 5.4, 3.1, 1.3], size=13, row_h=0.62, rating_col=3)
tb(s, 0.5, 6.3, 12.3, 0.6,
   "Recommendation: shielded motor cable and shielded encoder cable. An unshielded cable is tested as a comparison.",
   size=15, bold=True, color=NAVY)

# 7 affected circuits
s = base("Where the changes hit the schematic", 7, "Impact by schematic sheet (51222157D02)")
table(s, 0.5, 1.8, 12.3, [
    ["Sheet", "Affected circuits and components", "48 V", "3 m cable"],
    ["3 Power supply", "C12, V21, DN1 rectifier, X3, flyback (U15, T1, Q6, V22), R17, U_DC / U_LINE dividers", "High", "None"],
    ["5 Powerstage", "MOSFETs Q27-Q32, gate drive U2-U4, current sense and short-circuit protection, L1, X4", "Medium", "High"],
    ["2 I/O", "Encoder connector X10: SNS0, SNS1, TEMP and 5 V inputs", "None", "High"],
    ["4 Processor", "ADC scaling and thresholds (firmware only)", "Medium", "Low"],
    ["1, 6 Interfaces", "LCE and KCE interfaces, 24 V rails, LDOs", "None", "Low"],
    ["Off board", "Motor (specified 18-45 V), SMPS (overload, overvoltage latch, earth path)", "Medium", "Medium"],
], [2.2, 6.9, 1.5, 1.7], size=13, row_h=0.62)
tb(s, 0.5, 6.3, 12.3, 0.6, "Connections were inferred from component positions and must be confirmed against the netlist.", size=13, color=GREY)

# 8 validation plan
s = base("Validation plan and go/no-go gates", 8)
bullets(s, 0.5, 1.3, 6.3, 5.6, [
    "Cable test plan:: voltage and dv/dt at both ends, common-mode current, overcurrent and short-circuit, L1 thermal and peak current, braking, encoder integrity, EMC, endurance.",
    "Configurations:: short leads as reference; 3 m shielded; 3 m unshielded; L1 bypassed; 1 m and 2 m; alternative choke.",
    "Separate 48 V checks:: component ratings and temperature, flyback stress and frequency, firmware constants, SMPS peak load, motor supplier confirmation.",
    "Method:: same as the KDM40 filter report (10 repeats, both directions, both cable ends).",
], size=15, gap=10)
rect(s, 7.1, 1.4, 5.7, 5.3, LIGHT)
tb(s, 7.3, 1.5, 5.3, 0.5, "Gates", size=20, bold=True, color=NAVY)
bullets(s, 7.3, 2.1, 5.3, 4.5, [
    "Gate 1:: component ratings and braking threshold confirmed (F1-F3) before cable tests.",
    "Cable decision:: shielded or unshielded, chosen after the encoder tests.",
    "Gate 2:: L1 passes thermal and peak-current tests, or an alternative is selected.",
    "Release:: V_DS within 80 V, no false trips, no encoder errors, emissions at least 6 dB below limits.",
], size=15, gap=10)

# 9 needs and next steps
s = base("Information needed and next steps", 9)
tb(s, 0.5, 1.25, 6.0, 0.5, "Information needed", size=20, bold=True, color=NAVY)
bullets(s, 0.5, 1.8, 6.1, 5.0, [
    "BOM ratings of C12, V21 and the DC-link capacitors.",
    "Netlist for the encoder input and U_LINE circuit.",
    "Turns ratios of transformer T1.",
    "Firmware braking threshold, U_DC scaling, current limit.",
    "L1 value at 40 MHz and supplier current rating.",
    "Motor supplier confirmation for 48 V.",
    "Cable and encoder cable datasheets.",
], size=15, gap=8)
tb(s, 7.0, 1.25, 5.8, 0.5, "Next steps", size=20, bold=True, color=NAVY)
bullets(s, 7.0, 1.8, 5.8, 5.0, [
    "Close the High findings F1-F3 with data from the BOM and the lab firmware.",
    "Order cable samples and prepare the test rig on the SMPS supply.",
    "Run the cable test plan; report against the gates.",
    "Update the Functional Description and schematic for the 48 V design.",
    "Return to management with results and any hardware change proposal.",
], size=15, gap=8)

prs.save(sys.argv[1])
