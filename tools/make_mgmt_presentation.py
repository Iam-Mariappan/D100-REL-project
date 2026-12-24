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
TOTAL = 11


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
tb(s, 0.6, 3.3, 12, 1.0, "Design change impact review: summary for management, updated with first-level lab results", size=22, color=RGBColor(0xCF, 0xDD, 0xEE))
tb(s, 0.6, 6.3, 12, 0.8,
   "Based on: D10 schematic 51222157D02 G01, Functional Description 51222157D04 F, L1 choke datasheet, motor specification 903360D02, Mean Well LRS-150 datasheet, and the first-level lab exercise (52 V regenerative peak, V21 disconnected). Findings are from document review and one lab measurement.",
   size=13, color=RGBColor(0xCF, 0xDD, 0xEE))

# 2 Executive summary
s = base("Summary and decisions requested", 2)
bullets(s, 0.5, 1.3, 7.5, 5.6, [
    "What changes:: the transformer is replaced by a 48 V SMPS (DC link about 35 V to about 47 V), and the motor and encoder cables grow from a short lead to 3 m.",
    "Lab result:: functions work. With 3 m cables and V21 disconnected, the regenerative peak was 52 V. The capacitor absorbed about 1.2 J against about 0.2 J of headroom.",
    "Verdict:: feasible, not ready for release. Thirteen findings, nine rated High.",
    "Main issue:: the protection levels are not coordinated. The 63 V capacitor and 60 V choke sit below the point where the selected TVS (SMCJ58A) conducts (about 64 V), and it clamps near 94 V next to 100 V MOSFETs.",
    "Also open:: the SMPS output pot gives 55 V at its end-stop (above ratings with margin), SMPS hiccup at door peaks, the untested choke L1, and encoder noise on the 3 m cable.",
], size=15, gap=9)
rect(s, 8.3, 1.4, 4.5, 5.4, LIGHT)
tb(s, 8.5, 1.5, 4.1, 0.5, "Decisions requested", size=20, bold=True, color=NAVY)
bullets(s, 8.5, 2.1, 4.1, 4.6, [
    "Select V21 and the DC-link capacitor rating together.",
    "Choose how to handle braking energy: lower SMPS set-point, more capacitance, or both.",
    "Control the SMPS output setting; consider the 36 V SMPS option; decide SMPS size and fuse role.",
    "Request written 48 V and 52 V confirmation from the motor supplier.",
    "Approve the validation plan and gates (slide 10).",
], size=14, gap=8)

# 3 Changes at a glance
s = base("The changes at a glance", 3)
table(s, 0.5, 1.35, 12.3, [
    ["Parameter", "Existing design", "New design"],
    ["DC link source", "Transformer, rectified on board", "LRS-150-48 SMPS through the same rectifier"],
    ["DC link voltage", "About 35 V (28-42 V)", "About 47 V; 55 V with the SMPS pot at maximum"],
    ["Regenerative peak at DC link", "Not reported", "52 V measured (3 m cables, V21 disconnected)"],
    ["DC-link capacitor C12", "4700 uF, 63 V", "4700 uF, 63 V: 83 % of rating at 52 V"],
    ["V21 protection diode", "48 V class, breakdown from 53.3 V", "SMCJ58A: conducts above about 64 V, clamps about 94 V"],
    ["Supply limit and fuse", "Transformer; 5 A fuse", "SMPS hiccup from 174 W; 5 A fuse unchanged"],
    ["Motor cable / encoder cable", "Short lead / short lead", "3 m / 3 m"],
], [3.6, 4.0, 4.7], size=14, row_h=0.6)
tb(s, 0.5, 6.35, 12.3, 0.6,
   "The old design reached 42-45 V only at high mains. The new design runs at 47 V all the time, and the energy room before the 48 V braking limit is about 0.2 J instead of about 2.5 J.",
   size=13, color=NAVY)

# 4 Voltage ladder
s = base("Protection levels are not coordinated", 4, "Voltage ladder: normal operation up to the MOSFET rating")
table(s, 0.5, 1.7, 12.3, [
    ["Level", "What it is", "Comment"],
    ["47.8 V", "Highest normal DC link", "Capacitor at 76 % of 63 V"],
    ["48 V", "Braking threshold (Functional Description)", "Lab firmware value to be confirmed"],
    ["52 V", "Measured regenerative peak (V21 disconnected)", "Capacitor at 83 %; above the 45 V motor specification"],
    ["55 V", "DC link measured with the SMPS pot at maximum", "Capacitor 87 %, L1 92 %, V21 95 % of working voltage"],
    ["55.2-64.8 V", "SMPS overvoltage trip", "Tested unit stays on at 55.4-55.8 V; others may trip. Fault can reach 64.8 V"],
    ["60 V", "Choke L1 rated voltage; also 55 V plus a 5 V regenerative rise", "Working or absolute limit not known"],
    ["63 V", "DC-link capacitor rating", "Normal derating guidance is about 80 %"],
    ["About 64 V", "V21 SMCJ58A starts to conduct (typical)", "Above the capacitor and L1 ratings"],
    ["About 94 V", "V21 clamp at full current", "Above choke and capacitor; protection transistor Q4 (80 V) at risk if on the link"],
    ["100 V", "Power MOSFETs", "About 6 V margin to the clamp, before cable ringing"],
], [1.9, 5.0, 5.4], size=13, row_h=0.42)

# 5 Findings 1/2
s = base("Findings that must be closed (1 of 2)", 5)
table(s, 0.5, 1.4, 12.3, [
    ["#", "Finding", "Why it matters", "Action"],
    ["F1", "Braking peak and energy", "52 V measured against a 48 V threshold; 1.2 J absorbed against 0.2 J of headroom", "Lower SMPS set-point (about 45 V) and braking threshold (about 46 V), and/or add capacitance; re-measure with V21 fitted"],
    ["F2", "Protection levels not coordinated", "Capacitor 63 V and L1 60 V are below the V21 breakdown (about 64 V); clamp 94 V next to 100 V MOSFETs", "Choose V21 and capacitor together; bench overvoltage test"],
    ["F3", "DC-link capacitor 63 V", "52 V peak is 83 % and the pot maximum (55 V) 87 % of the rating; faults reach about 64 V", "Supplier lifetime data; evaluate 80 V"],
    ["F4", "Capacitance too small", "About 8200 uF needed to hold 1.2 J from 47 V to 50 V; spare footprints C66-C68 to be checked", "Select together with F1; check SMPS start-up"],
], [0.6, 2.8, 5.0, 3.9], size=13, row_h=0.85)
tb(s, 0.5, 5.95, 12.3, 0.5, "Estimated from one lab measurement and the part ratings; the test scenario and firmware threshold are still to be confirmed.", size=12, color=GREY)

# 6 Findings 2/2
s = base("Findings that must be closed (2 of 2)", 6)
table(s, 0.5, 1.4, 12.3, [
    ["#", "Finding", "Why it matters", "Action"],
    ["F5", "SMPS hiccup and fuse", "Hiccup from 174 W; door peaks estimated at 150-200 W; the 5 A fuse cannot protect the SMPS-fed path", "Measure SMPS output at worst-case peaks; decide SMPS size, current limit, fuse role"],
    ["F6", "Choke L1 undersized for the duty", "Rated 3 A (6 A for 1 s); duty 4.6-6.9 A; braking by phase shorting now more frequent", "Thermal and peak-current tests; alternative ready"],
    ["F7", "MOSFET voltage margin", "100 V parts with 52 V peak, ringing from the 3 m cable and a 94 V clamp", "Measure V_DS (limit 80 V); output damping if needed"],
    ["F8", "Encoder inputs", "Weak pull-ups and no ESD clamp; 3 m cable beside the motor cable", "Count test, noise measurement, protection test"],
    ["F9", "SMPS output setting (pot)", "Pot at maximum gives 55 V on the link: capacitor 87 %, L1 92 %; other units may trip at the end-stop", "Set, seal and verify in production; define design maximum; consider 36 V SMPS"],
], [0.6, 2.8, 5.0, 3.9], size=12, row_h=0.74)
tb(s, 0.5, 6.0, 12.3, 0.9,
   "Medium: flyback stress and EMI at 47-55 V (F10), motor and X4 specified to 45 V (F11), firmware constants (F12). Low: documents still describe the transformer design (F13). Closed: V21 idle leakage (58 V working voltage, well above 47.8 V).",
   size=13, color=GREY)

# 7 Change 1
s = base("Change 1: the 47 V DC link and braking energy", 7, "A lab measurement confirms the estimate")
callout(s, 0.5, 1.65, 3.9, 1.8, "0.2 J vs 1.2 J", "Braking headroom of C12 up to 48 V, against the energy absorbed in the lab test (47 V to 52 V).", RED)
callout(s, 4.7, 1.65, 3.9, 1.8, "52 V", "Measured regenerative peak with 3 m cables and V21 disconnected. Motor and X4 are specified to 45 V.", AMBER)
callout(s, 8.9, 1.65, 3.9, 1.8, "63 V vs 64 V", "Capacitor rating against the V21 SMCJ58A breakdown (typical). The TVS conducts above the capacitor rating.", RED)
tb(s, 0.5, 3.55, 12.3, 0.4, "Options to restore braking headroom (to be evaluated)", size=16, bold=True, color=NAVY)
table(s, 0.5, 3.98, 12.3, [
    ["Option", "Effect (estimate)", "Trade-off"],
    ["SMPS to about 45 V, braking threshold to about 46 V", "Peak about 50 V (estimate)", "Speed and force check; no hardware"],
    ["36 V SMPS (LRS-150-36)", "Link 35-39 V; same 1.2 J peaks at 42-45 V", "Different SMPS; hiccup risk unchanged"],
    ["C12 to about 8200 uF or more", "Holds 1.2 J from 47 V to 50 V", "Cost, space, SMPS start-up"],
    ["Slower deceleration in firmware", "Less energy returned", "Door timing changes"],
    ["Brake resistor and switch", "Removes the limit", "Hardware change"],
], [4.6, 4.3, 3.4], size=12, row_h=0.46)

# 8 cable
s = base("Change 2: the 3 m motor and encoder cables", 8, "First-level exercise done; only the 52 V result has been reported so far")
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

# 9 affected circuits
s = base("Where the changes hit the schematic", 9, "Impact by schematic sheet (51222157D02)")
table(s, 0.5, 1.8, 12.3, [
    ["Sheet", "Affected circuits and components", "48 V", "3 m cable"],
    ["3 Power supply", "C12 (63 V), V21 (SMCJ58A), fuse SI1, DN1, flyback (U15, T1, Q6, V22), R17, U_DC / U_LINE dividers", "High", "None"],
    ["5 Powerstage", "MOSFETs Q27-Q32, gate drive U2-U4, current sense, short-circuit protection, L1, X4, braking", "High", "High"],
    ["2 I/O", "Encoder connector X10: SNS0, SNS1, TEMP and 5 V inputs", "None", "High"],
    ["4 Processor", "ADC scaling and thresholds (firmware only)", "Medium", "Low"],
    ["1, 6 Interfaces", "LCE and KCE interfaces, 24 V rails, LDOs", "None", "Low"],
    ["Off board", "Motor (specified 18-45 V), SMPS (output pot, hiccup, overvoltage latch, earth path)", "High", "Medium"],
], [2.2, 6.9, 1.5, 1.7], size=13, row_h=0.62)
tb(s, 0.5, 6.3, 12.3, 0.6, "Connections were inferred from component positions and must be confirmed against the netlist.", size=13, color=GREY)

# 10 validation plan
s = base("Validation plan and go/no-go gates", 10)
bullets(s, 0.5, 1.3, 6.3, 5.6, [
    "Cable test plan:: voltage and dv/dt at both ends, common-mode current, overcurrent and short-circuit, L1 thermal and peak current, braking, encoder integrity, EMC, endurance.",
    "Repeat the 52 V test:: with V21 fitted at -20, +25 and +50 C, and with short leads as reference.",
    "48 V checks:: bench overvoltage test, SMPS pot setting and production check, capacitor supplier data, SMPS output at door peaks, flyback stress, firmware constants, motor supplier confirmation.",
    "Method:: same as the KDM40 filter report (10 repeats, both directions, both cable ends).",
], size=15, gap=10)
rect(s, 7.1, 1.4, 5.7, 5.3, LIGHT)
tb(s, 7.3, 1.5, 5.3, 0.5, "Gates", size=20, bold=True, color=NAVY)
bullets(s, 7.3, 2.1, 5.3, 4.5, [
    "Gate 1:: capacitor rating, V21, braking threshold and SMPS output setting agreed and measured (F1-F4, F9) before the cable tests continue.",
    "Cable decision:: shielded or unshielded, chosen after the encoder tests.",
    "Gate 2:: L1 passes thermal and peak-current tests, or an alternative is selected.",
    "Release:: V_DS within 80 V, no false trips, no encoder errors, no SMPS hiccup in door peaks, emissions at least 6 dB below limits.",
], size=14, gap=10)

# 11 needs and next steps
s = base("Information needed and next steps", 11)
tb(s, 0.5, 1.25, 6.0, 0.5, "Information needed", size=20, bold=True, color=NAVY)
bullets(s, 0.5, 1.8, 6.1, 5.1, [
    "First-level results beyond 52 V: waveforms, encoder errors, shielded or not.",
    "Test scenario, pot position and braking threshold in the firmware.",
    "Reason for choosing 48 V over the 36 V SMPS.",
    "Capacitor supplier data: repetitive peak, lifetime, 80 V and 100 V options.",
    "Position of fuse SI1; values of footprints C66-C68.",
    "Netlist for encoder input; turns ratios of T1.",
    "L1 supplier data at 40 MHz and at this duty.",
    "Motor supplier confirmation for 48 V and a 52 V peak.",
], size=14, gap=7)
tb(s, 7.0, 1.25, 5.8, 0.5, "Next steps", size=20, bold=True, color=NAVY)
bullets(s, 7.0, 1.8, 5.8, 5.1, [
    "Agree a coherent protection set (F1-F4, F9): capacitor, V21, SMPS setting and seal, threshold.",
    "Repeat the braking test with V21 fitted; bench overvoltage test.",
    "Measure SMPS output at worst-case door peaks.",
    "Run the cable test plan; report against the gates.",
    "Update the Functional Description and schematic for the 48 V design.",
    "Return to management with results and any hardware change proposal.",
], size=14, gap=7)

prs.save(sys.argv[1])
