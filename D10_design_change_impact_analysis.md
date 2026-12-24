# AMD D10 drive design change impact analysis: 48 V DC link from SMPS and 3 m motor and encoder cables

Design Review: Impact Analysis (issue A.2, updated with first-level lab results and SMPS output setting)

## TEST DESCRIPTION

| Item | Description |
|---|---|
| Document name | AMD D10 drive design change impact analysis (48 V DC link from SMPS, 3 m motor and encoder cables) |
| Object under review | AMD Drive 10B/10C PCBA 51222157D02, schematic issue G01, sheets 1–6 |
| Change 1 | DC link changes from about 35 V (rectified transformer secondary) to about 47 V (commercial 48 V SMPS Mean Well LRS-150-48 through the existing input rectifier). Battery input (20–30 V) retained. |
| Change 2 | Motor cable and encoder cable both change from a short lead to 3 m. |
| Review type | Document and schematic review, updated with the first-level lab results reported by the project team. |
| First-level lab exercise | SMPS supply, 3 m motor cable and 3 m encoder cable. V21 was disconnected. The regenerative voltage at the DC-link test point was 52 V. Software and functions work as expected. Other measurements (waveforms, encoder errors, common-mode current) are not yet reported. |
| Design decisions reported | V21 selected as SMCJ58A-E3/57T. DC-link electrolytic capacitor 63 V. Fuse 5 A (to be assessed). Capacitor size to be assessed. SMPS output pot (SVR1) at its maximum position gives 55 V, measured at the DC link. |
| References | 51222157D02/en/G.1 AMD Drive 10 schematic; 51222157D04/en/F.1 AMD Drive 10S and Drive 10P Functional Description; EC020635/en/A.1 KM51320452 (PI-101920-00) choke datasheet; 903360D02 AMD Drive 10 motor specification; Mean Well LRS-150 series datasheet; SMCJ58A TVS series datasheets (public); LAB-11.65.964/en/A.1 Trafox make Common mode filter verification in KDM40; 52269767D02/G01 AMD Drive D100 schematic (comparison only) |

## SUMMARY

The review found nothing that makes the design impossible. After the first-level lab exercise, thirteen findings remain, nine of them rated High (Section 6).

**Lab result.** With the SMPS and the 3 m cables, and with V21 disconnected, the regenerative peak at the DC-link test point was 52 V. Raising the link from 47 V to 52 V means the 4700 µF capacitor C12 absorbed about 1.2 J. The headroom up to the 48 V braking limit is only about 0.2 J. The estimate of the braking problem is therefore confirmed by a measurement.

**Main messages**

1. **The protection levels are not coordinated.** The DC-link capacitor is rated 63 V and L1 60 V. The selected TVS V21 (SMCJ58A) starts to conduct only above about 64.4 V and clamps near 94 V at full current, close to the 100 V MOSFET rating. The SMPS overvoltage trip can allow up to 64.8 V. Section 4.1 shows the ladder. The capacitor, V21 and the braking threshold must be chosen together.
2. **Braking energy.** The capacitor was sized for a 35 V link. At 47 V it fills at once, so the phase shorting in braking will run on nearly every deceleration. Options are a lower SMPS set-point with a lower braking threshold, more capacitance, or both.
3. **SMPS output setting.** With the output pot at its maximum position the DC link reaches 55 V (the datasheet adjustment range ends at 52.8 V). The SMPS output is then about 55.4–55.8 V, above the 55.2 V minimum of the overvoltage trip, so another unit could latch off. At 55 V the capacitor is at 87 % of its rating and L1 at 92 %. With a 5 V regenerative rise the link would reach 60 V, the L1 rating. The setting must be controlled.
4. **SMPS capability.** The LRS-150-48 goes into hiccup mode at 110–140 % of 158 W (174–222 W minimum range). Door peaks are estimated at 150–200 W. The 5 A fast fuse cannot protect against a fault supplied from the SMPS. Peak load measurements are needed.
5. **3 m cables.** L1 (rated 3 A, 6 A for 1 s) was never tested against a duty of 4.6–6.9 A. The motor output has no filtering beyond L1. The encoder inputs have weak pull-ups and no visible surge or ESD clamp.
6. **Option.** The LRS-150 datasheet also lists a 36 V model. It would give a DC link close to the old design and reduce most of the findings above (Section 4.4).
7. **Resolved:** idle leakage of V21. The SMCJ58A has a 58 V working voltage, well above 47.8 V.

The lab functional check does not show component stress, so the High items remain open.

## 1 GENERAL

The D10 door drive is being modified in two ways:

1. **DC link supply.** The operator transformer is removed. A commercial 48 V SMPS on 230 VAC feeds connector X3 and passes through the existing input rectifier (DN1) to the DC link capacitor C12. Battery operation through X5 and DN2 (0–30 V) is retained.
2. **Cables.** The motor cable (connector X4) and the encoder cable (connector X10) both become 3 m long.

New design documents have not yet been created. This analysis uses the existing documents of the transformer-supplied design and shows where those documents no longer hold.

## 2 PURPOSE OF THE ANALYSIS

1. Compare the old and new operating conditions with numbers.
2. Identify, sheet by sheet and reference by reference, the circuits and components of the D10 schematic that are affected by each change.
3. Rate each impact and state what must be verified.
4. Consolidate the findings in priority order, including the first-level lab results.
5. Show which items the 3 m cable test plan already covers, and which items need separate verification.

## 3 SCOPE

In scope: schematic 51222157D02 (sheets 1–6), the effect on firmware constants where the schematic fixes them, connectors X3, X4, X5, X10, the motor and L1.

Not in scope: mechanical design, certification EMC, SMPS internal design.

### 3.1 Method and assumptions

- Source of component data: the schematic text, the Functional Description, the L1 datasheet, the motor specification, the SMPS datasheet and the design decisions reported by the project team. Part ratings that are not in these documents come from public datasheets and are marked.
- The schematic was read as text with component positions. Connections were inferred from reference designators and placement. Where a conclusion depends on an inferred connection, the text says "(inferred)". These points must be confirmed against the netlist.
- Cable values are assumptions: 100–200 pF/m (unshielded to shielded), 0.5–1 µH/m, 0.75 mm² for the motor cable and 0.25 mm² for the encoder cable. Edge times of 20–40 ns are assumed. Both are to be measured.
- The 52 V result is one test, with V21 disconnected. The scenario (door mass, speed, direction), the pot setting and the braking threshold in the firmware were not stated.
- The 55 V result was measured at the DC link with the SMPS pot at its maximum position. The SMPS output is estimated at 55.4–55.8 V after the rectifier drop.
- Impact rating:
  - **High:** a limit is reached or exceeded, or a protection function changes. Must be closed before release.
  - **Medium:** margin is reduced and needs measurement or a documented decision.
  - **Low:** change is small and expected to be acceptable. Check during normal testing.

## 4 OPERATING POINT COMPARISON

| Parameter | Existing design | New design | Source |
|---|---|---|---|
| DC link supply | Transformer, centre-tapped 24 VAC, rectified by DN1 | LRS-150-48 SMPS, through the same rectifier (one diode path) | Functional Description 2.7; project team |
| Nominal DC link | About 35 V | About 47 V (48 V ±1 % minus rectifier drop of 0.7–0.9 V) | Functional Description 2.7.3; LRS-150 datasheet |
| DC link range | 28–42 V (35 V ±20 %); about 45 V at the connector rating (32.4 VAC) | 46.6–47.8 V at the 48 V setting. Datasheet adjustment 43.2–52.8 V. 55 V measured at the DC link with the pot at maximum | Functional Description Table 19; LRS-150 datasheet; project team |
| Ripple | 100 Hz ripple and load sag | 200 mVp-p, 65 kHz, regulated | LRS-150 datasheet |
| Braking threshold (phase shorting) | 48 V, 6 V above the 42 V maximum | Value in lab firmware to be confirmed. At 48 V it is 1 V above nominal | Functional Description 2.7 |
| Regenerative peak at the DC link | Not reported | 52 V measured (SMPS, 3 m cables, V21 disconnected) | First-level lab exercise |
| Energy C12 can absorb up to 48 V | About 2.5 J (nominal), 1.3 J (high line) | About 0.2 J. The 47 V to 52 V rise in the lab test needed about 1.2 J | ½·4700 µF·(V_limit² − V_DC²) |
| DC-link capacitor C12 | 4700 µF, 63 V | 4700 µF, 63 V: operating point 76 % of rating, 52 V peak 83 %, 55 V (pot at maximum) 87 % | Project team |
| TVS V21 | "48 V" part, minimum breakdown 53.3 V | SMCJ58A-E3/57T: 58 V working voltage, breakdown from about 64.4 V, clamp 93.6 V at about 16 A | Functional Description; public datasheets |
| Fuse SI1 | 5 A fast | 5 A fast. The SMPS limits itself at about 3.6–4.6 A | Schematic; LRS-150 datasheet |
| Supply overload | Transformer, 6 A secondary rating | 158 W, hiccup at 110–140 % (174–222 W) | LRS-150 datasheet |
| Supply overvoltage | None | 55.2–64.8 V, output shuts down until mains is cycled. The tested unit gives 55.4–55.8 V at the pot end-stop, so its trip is above that; it varies from unit to unit | LRS-150 datasheet; project team |
| Motor cable / encoder cable | Short lead / short lead | 3 m / 3 m | Change request |
| Motor DC-link range | 18–45 V; X4 specified 0–45 V | Same specification; 47 V normal and 52 V peak are above it | Motor specification; Functional Description Table 20 |

### 4.1 Voltage ladder

The levels below are in ascending order. The interaction between 52 V and 64.8 V is the central issue. The regenerative rise of 5 V seen in the lab (47 V to 52 V) is used in the comparison with the pot end-stop.

| Level | What it is | Comment |
|---|---|---|
| 47.8 V | Highest normal DC link with the SMPS at 48 V | Capacitor at 76 % of 63 V |
| 48 V | Braking threshold in the Functional Description | To be confirmed in the lab firmware |
| 52 V | Measured regenerative peak, V21 disconnected | Capacitor at 83 % of 63 V. Above the 45 V motor specification |
| 52.8 V | SMPS maximum adjustment in the datasheet | |
| 55 V | DC link measured with the SMPS pot at maximum | Capacitor 87 % of 63 V, L1 92 % of 60 V, V21 95 % of its working voltage |
| 55.2–64.8 V | SMPS overvoltage trip | Output shuts off. The tested unit stays on at 55.4–55.8 V, so other units may trip at the end-stop. A fault can reach 64.8 V |
| 60 V | L1 rated voltage; also 55 V plus a 5 V regenerative rise | Whether L1 60 V is a working or an absolute limit is not known |
| 63 V | DC-link capacitor rating | Normal derating guidance is about 80 % |
| 64.4–71.2 V | V21 SMCJ58A breakdown (typical, verify) | First conduction. Above the capacitor and L1 ratings |
| 80 V | Q4 BSS64 (Vceo) | Relevant if it sits on the DC link (inferred) |
| About 94 V | V21 clamp at about 16 A | Estimated 77 V at 7 A by interpolation |
| 100 V | IRFH5210 MOSFETs | 6 V below the V21 clamp, before cable ringing |

### 4.2 Capacitance needed to hold the measured energy

The calculation uses 1.2 J (the energy that raised the link from 47 V to 52 V in the lab test) and C = 2E / (V_limit² − V_DC²). The real regenerated energy is at least this value. It is one scenario, so the worst case is higher. Capacitance also falls 20–30 % at −20 °C and with tolerance.

| Link voltage | Limit | Capacitance needed |
|---|---|---|
| 47 V | 50 V | About 8200 µF |
| 47 V | 48 V | About 25 000 µF (impractical) |
| 44 V (SMPS set to about 45 V) | 50 V | About 4400 µF |
| 44 V | 48 V | About 6900 µF |

### 4.3 Pot at its maximum position

The 55 V was measured at the DC link. The estimates add the 5 V regenerative rise seen in the lab test (47 V to 52 V).

| Item | 55 V steady | 60 V (with a 5 V rise) |
|---|---|---|
| SMPS overvoltage trip (55.2 V minimum) | The tested unit output (55.4–55.8 V) is above the minimum. Other units may trip. | Not affected (rectifier DN1 isolates the SMPS) |
| C12 (63 V) | 87 % | 95 % |
| L1 (60 V) | 92 % | 100 % |
| V21 SMCJ58A (58 V working voltage) | 95 % | Above its working voltage; leakage and heating rise |
| Motor and X4 (45 V) | 22 % above | 33 % above |
| U_DC measurement (about 60 V full scale) | 2.99 V of 3.3 V (91 %) | 3.27 V (99 %): no usable range |
| Braking threshold (48 V, to be confirmed) | Already exceeded | Already exceeded |

### 4.4 Option: 36 V SMPS variant

The LRS-150 datasheet in the repository also lists a 36 V model. This is an option for discussion. The reason for choosing 48 V is not known to this review.

| Parameter | LRS-150-36 | Comment |
|---|---|---|
| Output | 36 V, 4.3 A, 154.8 W | Same power as the 48 V model |
| Adjustment range | 32.4–39.6 V | Pot at maximum gives about 39.6 V, less the diode drop |
| Overvoltage trip | 41.4–48.6 V | Set well above the normal link |
| DC link | About 35–39 V | Close to the old design (28–42 V) |
| Regenerative peak for the 1.2 J of the lab test | About 42 V from 35 V, about 45 V from 39 V | Calculated: √(V² + 2E/C) with 4700 µF |
| Braking headroom to a 48 V threshold | About 2.5 J at 35 V | As in the old design |
| Effect on findings | F1, F2, F3, F4, F9, F11 reduce strongly | Capacitor, L1, V21 and motor stay inside their ratings |
| Not changed | SMPS hiccup (F5) | Same power rating. The 5 A fuse fits better with 4.3 A |

## 5 IMPACT ON THE SCHEMATIC

Sheet names: 1 LCE interface, 2 I/O, 3 Power supply, 4 Processor, 5 Powerstage, 6 Serial interfaces.

### 5.1 Change 1: DC link from 35 V to 47 V

**Sheet 3, Power supply**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| A1 | C12 4700 µF, 63 V (DC link capacitor) | High | The operating point is 76 % of the rating. Repetitive peaks of 52 V reach 83 %, and the pot at maximum gives 55 V (87 %), both above the usual 80 % derating. The SMPS overvoltage trip (up to 64.8 V) and the V21 breakdown (about 64.4 V) are above 63 V. | Ask the capacitor supplier for the allowed repetitive peak and the lifetime at 50 °C and the real ripple current. Evaluate 80 V or 100 V. The same check applies to the other capacitors on +DC. |
| A2 | V21 TVS, selected SMCJ58A-E3/57T | High | The 58 V working voltage is well above the 47.8 V normal link and the 52 V braking peak, so idle leakage and braking absorption are not a concern. With the pot at maximum (55 V) it is at 95 % of its working voltage. The part does not conduct until about 64.4 V (verify) and clamps at 93.6 V at about 16 A. That is above L1 (60 V), the 63 V capacitors and Q4 (80 V, inferred), and 6 V below the MOSFETs (100 V) before ringing. | Select V21 together with the capacitor. Candidates to evaluate: SMCJ51A or SMCJ54A (lower clamp; values to verify) with 80 V capacitors, or 100 V capacitors with SMCJ58A. Run a bench overvoltage test and measure V_DS. |
| A3 | DN1 (200 V, 2 × 8 A) input rectifier, connector X3 | Medium | DC from the SMPS passes through one diode of DN1. Drop is about 0.7–0.9 V. At the SMPS limit of 3.3 A dissipation is about 3 W in one half of the package. | Define and mark the X3 pins (plus to pin 2 or 3, minus to pin 1, GND). Measure DN1 temperature at full load. |
| A4 | X5 battery input, DN2 | Low | Battery 20–30 V is below the 47 V link, so DN2 is reverse biased while the SMPS is present. On mains loss the link falls to the battery level, as before. | Confirm the changeover from SMPS to battery without reset. |
| A5 | Fuse SI1 5 A fast, holder H1 | Medium | The SMPS limits itself at about 3.6–4.6 A (hiccup), so the fuse cannot open on a fault supplied from the SMPS. It remains the protection for the battery path (up to 5 A). | Confirm where SI1 sits relative to DN1 and DN2. Decide the rating and the role of the fuse after the peak-current measurement (A20). |
| A6 | Flyback: U15 UCC2801, T1 E16/8/5, Q6 IRF7451, R42 0.39 Ω current shunt | Medium | Q6 is a 150 V, 3.6 A device (public datasheet), so voltage margin is acceptable. Higher input changes the duty cycle, the on-time at light load and the reflected voltage. The 0.39 Ω shunt limits the peak current to about 2.6 A (assuming a 1 V current-sense threshold). | Measure Q6 drain voltage at no load and full load at 48.5 V and at the 52 V peak. Check output regulation of 24 V, 12 V, 6.5 V. |
| A7 | Flyback start-up resistors R148, R83, R210, R81 (3.32 kΩ each, inferred to be in series from +DC to U15 VCC) | Low | Start-up current rises from about 1.7 mA to 2.6 mA. Dissipation per resistor stays below 0.1 W. | Check the dissipation if the string stays connected after start-up. |
| A8 | Flyback diodes V9, V10, V25 (RS1G, 400 V) and V22 (1 A, 60 V); roles inferred | Medium | Reverse voltage on a secondary diode equals the output voltage plus the input voltage times the turns ratio. It rises with the input, also at the 52 V peak. The 60 V diode V22 depends on the turns ratio of T1, which is not in the documents. | Measure the reverse voltage across V22 and the other rectifiers at 52 V. Keep at least 20 % margin. |
| A9 | R17 1 MΩ frequency dither | Medium | The 100 Hz ripple that spread the flyback frequency (about 70 kHz) is gone. The mean current through R17 changes with the DC level (about 35 µA to 47 µA), so the switching frequency shifts. EMI is no longer spread. | Measure the flyback frequency and the conducted emission at the SMPS input. |
| A10 | U_DC and U_LINE dividers (R26/R24 and R49/R38, 82.5 kΩ/4.75 kΩ, 10 nF filters, clamps V16 and V17 BAV99) | Medium | Ratio is about 18.4:1. With a 3.3 V reference, full scale is about 60 V. 47 V gives 2.6 V at the processor (79 % of full scale), the 52 V peak 2.8 V, and 55 V 3.0 V (91 % of full scale). Firmware thresholds (21 V, 18 V, 48 V) were set for 35 V. U_LINE (inferred) was intended for an AC or pulsating input. | Check the firmware constants for U_DC and U_LINE, the measurement accuracy at 47–52 V, and line-loss detection with a DC supply. |
| A11 | C30 10 µF, C81, C38, C29, C32, C9 and other capacitors on +DC (values 10 nF to 10 µF) | Low | Ratings not on the schematic. | Confirm that every capacitor on +DC is rated for at least 63 V, and for the final V21 clamp level (see A2). |

**Sheet 5, Powerstage**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| A12 | Q27–Q32 IRFH5210 (100 V MOSFETs) | High | Ratio of rating to DC link falls from 2.9 to 2.1 before any overshoot. At the 52 V peak, the allowance for ringing is 48 V, and a V21 clamp of 94 V leaves 6 V. | Measure V_DS at the 52 V braking event with the 3 m cable. Proposed limit 80 V. |
| A13 | Gate drive U2–U4 IRS2101, bootstrap diodes V19, V20, V38 (BAW21W), C15, C16, C35 220 nF, gate resistors R50–R63 33.2 Ω | Medium | The switching voltage is 34 % higher, so dv/dt is 34 % higher. The Miller current into the off MOSFET (C_rss × dv/dt) rises in the same proportion and may lift its gate toward the threshold. The bootstrap diode reverse voltage is about 59 V against a 200 V rating. | Measure V_GS of the off MOSFET during the opposite switch edge at 48.5 V. Check dead time (about 400 ns). |
| A14 | Current sense: shunts R1, R6, R7 0.01 Ω, amplifiers U13, filters R8 and R10 100 Ω with C2 and C3 10 nF | Low | Low-side shunts do not see the DC link voltage. Higher dv/dt adds more switching noise. | Check current measurement noise at 47 V. |
| A15 | Short-circuit protection Q1–Q3 BSS63 (100 V), Q4 BSS64 (80 V), D23 and D26 BAV99, zener V5 | Medium | Transistor voltage ratings are sufficient for 47–53 V but not for a V21 clamp event (Q4, if on the DC link). The trip level is set by current, but a short circuit rises faster at 47 V (di/dt = V/L). | Measure the peak current at trip for a phase-to-ground short at 47 V. Trip level 15 A ±10 %. Confirm where Q4 connects. |
| A16 | Braking: motor-phase shorting at the DC link limit | High | The 52 V peak was measured with V21 disconnected, 4 V above a 48 V threshold (if the firmware value is unchanged). The delay in detecting the limit let the link rise. C12 absorbed about 1.2 J against 0.2 J of headroom. The phase-shorting current flows through L1 (see B1). | Record the braking threshold in the lab firmware and the scenario of the test. Repeat with V21 fitted at −20 °C, +25 °C, +50 °C, and with short leads. Evaluate the options in 4.2. |

**Sheet 4, Processor**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| A17 | U5 STM32 ADC inputs U_DC, U_LINE | Medium | Hardware unchanged. Firmware scaling and thresholds depend on the DC level (see A10, A16). | Review the firmware constants. The lab check reports normal function. |

**Connectors, motor and supply**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| A18 | X4 phase connector (specified 0–45 V) and the D10 motor (DC link 18–45 V) | Medium | The operating voltage is 47 V, the braking peak 52 V and the pot maximum 55 V, 2–10 V above both specifications. Motor insulation (500 V) is not at risk. The question is thermal and magnetic validation at the higher voltage. The motor supplier has not confirmed 48 V. | Obtain written confirmation from the motor supplier, including the 52 V peak. |
| A19 | L1 (60 V rating) | Medium | 47 V normal operation is within the rating. The 52 V peak leaves 8 V, and 55 V leaves 5 V (92 %). A fault or a V21 clamp event (from about 64 V) exceeds it. | Ask the supplier whether 60 V is a working or an absolute limit. |
| A20 | SMPS output protection and peak load | High | Hiccup at 110–140 % of 158 W (174–222 W). Door peaks (reversal at high speed, maximum door mass) are estimated at 150–200 W, so the lower limit may be reached. Hiccup stops the drive during door movement. The overvoltage trip at 55.2–64.8 V shuts the output off until mains is cycled. DN1 should isolate the SMPS from regenerated energy. | Measure the SMPS output current and voltage at the worst-case door peaks. Options: larger SMPS, lower current limit (parameter 205), more capacitance. |
| A21 | SMPS earth (FG) and conducted noise | Medium | The SMPS adds 65 kHz switching noise and a new return path to mains for common-mode current. | Measure conducted emission at the SMPS input (EN 12015). |
| A22 | C12 capacitance (4700 µF) and the footprints C66–C68 | High | Table 4.2 shows 8200 µF or more is needed to hold 1.2 J from 47 V to 50 V. The schematic shows C66–C68 as "Part not present" next to the note "Assembly option for C12". On the D100 board the equivalent parts are 3 × 1500 µF. Capacitance falls 20–30 % at −20 °C. | Decide together with the SMPS set-point (A16). Check whether the footprints add capacitance or are an alternative to C12. Check start-up into the larger capacitance with the SMPS. |
| A23 | SMPS output pot SVR1 | High | At the maximum position the DC link reaches 55 V, above the datasheet range (52.8 V). The tested unit output (55.4–55.8 V) is above the minimum overvoltage trip, which varies between units, so a unit may latch off at the end-stop. At 55 V the capacitor is at 87 % and L1 at 92 % (Section 4.3). | Set the output to 48 V (or the lower value) at end-of-line, seal the pot, and verify in production test. Define a design maximum for the link. Check whether the field or a replacement SMPS can change it. |

### 5.2 Change 2: 3 m motor and encoder cables

**Sheet 5, Powerstage, motor output**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| B1 | L1 three-phase choke "500R@40MHz" (KM51320452) | High | L1 is rated 3 A (6 A for 1 s). The duty is 4.6 A for up to 10 s, 6.9 A for 1 s and a balancing current of 6 A for up to 2 s. Braking by phase shorting is estimated at 5–7 A and is now more frequent (A16). The inductance is 2.5 µH, so the choke attenuates MHz noise but does not limit dv/dt. The schematic label (500 Ω at 40 MHz) is not stated in the datasheet text (320 Ω at 25 MHz, 100 Ω at 100 MHz). | Thermal and peak-current tests. Confirm the 40 MHz value with the supplier. |
| B2 | Q27–Q32 IRFH5210, phase nodes | High | The cable inductance (1.5–3 µH) and capacitance (0.3–0.6 nF per phase) form a resonance at about 2.4–3.4 MHz with L1. Peak voltage at the motor end may approach twice the DC link (about 94–104 V at 47–52 V). At the drive end ringing adds to the DC link. | Measure V_DS and phase voltage at both ends. Proposed limit for V_DS 80 V. |
| B3 | Output filtering at X4A, X4B, X4C | High | Only L1 is present. No capacitor or snubber is visible on the phase outputs. The D100 schematic (52269767D02) shows 2.2 nF per phase placed next to its choke (C104, C123, C124). | Evaluate a per-phase RC damping network or capacitor next to L1 after the first measurements. |
| B4 | Current-sense filters (R8, R10 100 Ω with C2, C3 10 nF; R28, R29 with C7 100 pF, C10 and C11 22 pF) and short-circuit comparator | Medium | The 1 µs filter reduces the 0.3–0.4 µs ring. Charging-current spikes of 0.4–1.5 A per edge add to the phase current and appear in the positive-rail shunt. The margin to the 13.5 A minimum trip level is about 2× at 5 A. | Measure the current spikes and sampling noise. Soak test for false trips. |
| B5 | Motor control parameters in firmware (resistance, back-EMF) | Low | The cable adds about 0.15 Ω line-to-line (10 % of the 1.5 Ω motor). | Check whether the firmware identifies or fixes the resistance. |
| B6 | Voltage drop | Low (47 V) / Medium (20 V battery) | About 1.3 V at 8.6 A. At 20 V battery the back-EMF at maximum speed (23 V peak) already exceeds the link, so the drop lowers speed further. | Measure battery-mode door speed and time. |
| B7 | X4 faston connection and motor cable routing | Medium | Fastons at the end of a 3 m cable need strain relief. The shield and PE termination are not defined on the board (X6 is the only PE faston). | Define shield termination and cable clamp. |

**Sheet 2, I/O, encoder input X10 (SNS0, SNS1, TEMP, +5 V)**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| B8 | SNS0 and SNS1 input chains (R4, R5 1.21 kΩ series; R277, R279 18.2 kΩ; R40, R41 33.2 kΩ; C219, C220 1 nF). Topology inferred from placement. | High | The Hall outputs are open-drain with weak pull-ups of tens of kilohms. Cable capacitance (0.3–0.6 nF) adds an extra 5–20 µs time constant. This is small against the signal period (each channel 590 Hz at 3545 rpm, state change every 420 µs). The larger risk is noise. Assuming 20 pF mutual capacitance between the encoder cable and the motor cable, a 47 V edge injects a pulse of about 0.3–3 V at the connector node, depending on where the filter capacitor sits. The input thresholds are 1.9 V (low) and 2.8 V (high). | Measure the noise at the connector and at the processor. Confirm the pull-up and series values from the netlist. Count errors over 100 door cycles. First-level result to be reported. |
| B9 | X10 protection | Medium | No surge or ESD clamp is visible on SNS0, SNS1 or TEMP (only V13 and V14 33 V clamps on the photocell inputs). A longer cable raises ESD and fast-transient exposure (EN 12016). | Add the protection test. Evaluate a series resistor and clamp. |
| B10 | TEMP input and motor-type detection (R70, R80 15 kΩ; inferred) | Low | The cable adds about 0.4–0.7 Ω in the loop. This is negligible against the NTC network of kilohms. Noise pick-up may disturb the type detection at power-up. | Check the motor-type detection over 50 power-ups. |
| B11 | Encoder 5 V supply (pin 1, 15 mA) | Low | Cable drop at 15 mA is about 6–11 mV. | Measure the supply at the encoder end. |

**Other sheets**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| B12 | Conducted and radiated emissions of the whole door operator | Medium | The 3 m motor cable acts as an antenna for the 20 kHz edges and their harmonics. | EN 12015 and EN 12016 pre-compliance. |
| B13 | Sheet 1 (LCE interface, X1) and sheet 6 (KCE interface, X2) | Low | Opto-isolated. Affected only if cables are bundled with the motor cable. | Keep routing separate. |

### 5.3 Circuits not affected

| Circuit | Reason |
|---|---|
| Sheet 1 LCE interface optocouplers and 24 V inputs | Referenced to the 24 V supply generated by the flyback. |
| Sheet 6 KCE interface and serial lines | Isolated. |
| LDO regulators U7 and U16 (from +6.5 V) | Downstream of the flyback. |
| Photocell supply U14/U19 (24 V) | Downstream of the flyback. |
| Processor U5, crystals, memory | Only firmware constants change (A10, A16, A17). |

## 6 CONSOLIDATED FINDINGS

| No. | Finding | Rating | Evidence | Recommendation |
|---|---|---|---|---|
| F1 | Braking peak and energy: 52 V measured against a 48 V threshold; C12 absorbed about 1.2 J against 0.2 J headroom (A16, A22) | High | Measured (V21 disconnected) | Lower the SMPS set-point to about 45 V and the braking threshold to about 46 V, and/or add capacitance, or use the 36 V option. Re-measure with V21 fitted. |
| F2 | Protection levels not coordinated: 63 V capacitor and 60 V L1 below the V21 breakdown (64.4 V); clamp 93.6 V next to 100 V MOSFETs; SMPS trip up to 64.8 V (A1, A2, A12, A19) | High | Documents, public datasheets | Choose V21 and the capacitor together (SMCJ51A/54A with 80 V, or SMCJ58A with 100 V). Bench overvoltage test. |
| F3 | C12 63 V: the 52 V peak is 83 % and the pot maximum (55 V) 87 % of the rating (A1) | High | Measured, rating from the project team | Supplier derating and lifetime confirmation. Evaluate 80 V. |
| F4 | C12 capacitance too small for the measured energy; C66–C68 footprints (A22) | High | Calculated from the measurement | Select with F1. Check start-up into the SMPS. |
| F5 | SMPS hiccup at 174 W minimum against estimated door peaks of 150–200 W; the 5 A fuse cannot protect the SMPS-supplied path (A5, A20) | High | Estimated | Measure the SMPS output at worst-case peaks. Decide the SMPS size, current limit and fuse role. |
| F6 | L1 rated 3 A (6 A for 1 s) against a duty of 4.6–6.9 A, with more frequent phase-shorting braking (B1) | High | Datasheet, motor specification | Thermal and peak-current tests. Prepare an alternative. |
| F7 | MOSFET voltage margin with the 52 V peak, cable ringing and a 94 V clamp (A12, B2, B3) | High | Estimated | Measure V_DS (limit 80 V). Output damping if needed. |
| F8 | Encoder inputs: noise margin with the 3 m cable, no ESD clamp (B8, B9) | High | Estimated; first-level result pending | Count test, noise measurement, add protection test. |
| F9 | SMPS output setting: the pot at maximum gives 55 V on the DC link, 87 % of the capacitor and 92 % of L1 ratings; unit-to-unit overvoltage trip (A23) | High | Measured | Set, seal and verify the output in production test. Define the design maximum. Consider the 36 V SMPS option (Section 4.4). |
| F10 | Flyback stress and EMI at 47–55 V (A6, A8, A9) | Medium | Estimated | Measure secondary reverse voltages, frequency, conducted emission. |
| F11 | Motor and X4 specified to 45 V; operation at 47 V, a 52 V peak and 55 V with the pot at maximum (A18) | Medium | Motor specification | Written confirmation from the motor supplier. |
| F12 | Firmware constants for the DC link and braking (A10, A17) | Medium | Schematic | Review the list of constants. Confirm that the lab check covered line-loss and braking. |
| F13 | Documents still describe the transformer design | Low | Functional Description | Update before release. |

**Closed:** idle leakage and heating of V21 at 47.8 V (the 58 V working voltage gives 10 V of margin); V21 absorbing the braking peak (the 52 V peak is below its breakdown).

## 7 VERIFICATION MAPPING

The 3 m cable test plan (D10_3m_motor_cable_test_plan) covers the cable items. The 48 V items need a separate list.

| Item | Covered by the cable test plan | Additional verification needed |
|---|---|---|
| B1, A19 | 9.6 L1 thermal, 9.7 L1 peak current | None |
| B2, B3, A12 | 9.2 voltage and dv/dt | Run at 47 V and at the 52 V braking peak |
| B4, A14, A15 | 9.5 current sensing and overcurrent | Include a short-circuit peak current measurement at 47 V |
| A16, A22, A2 | 9.8 braking with the 3 m cable | Repeat the 52 V test with V21 fitted at −20, +25, +50 °C; short-lead reference; capacitance options |
| A1, A2, A11 | Not covered | Capacitor supplier derating, bench overvoltage test, V21 current and temperature |
| A20, A5 | Not covered | SMPS output current and voltage at worst-case peaks; fuse position and rating |
| A23 | Not covered | Pot setting at end-of-line, seal, production check; behaviour at end-stop on a bench supply, not on a real unit |
| B8–B11 | 9.9 encoder integrity | Add ESD and fast-transient test on X10 |
| B12 | 9.10 EMC | Include the SMPS conducted emission |
| B6 | 9.3 voltage drop | None |
| A3, A4, A7 | Not covered | Component temperature review at 48.5 V |
| A6, A8, A9 | Not covered | Flyback stress and frequency measurement |
| A10, A17 | Not covered | Firmware constants review |
| A18, A21 | Not covered | Motor supplier confirmation, SMPS earth path |
| A13 | Partly (9.2 records V_GS) | Add V_GS of the off MOSFET during switching |

The test plan does not yet record whether V21 is fitted. It should be added as a test condition, because V21 changes the DC-link peak only if it conducts.

## 8 INFORMATION NEEDED

1. First-level lab results beyond the 52 V: waveforms, encoder errors, common-mode current, and whether the cable was shielded.
2. Test scenario of the 52 V measurement (door mass, speed, direction) and the braking threshold in the firmware.
3. Pot position used in the 52 V regenerative test, and the reason for choosing the 48 V SMPS over the 36 V model.
4. Capacitor supplier data: repetitive peak voltage and lifetime for the 63 V part, and 80 V and 100 V alternatives.
5. Position of fuse SI1 relative to DN1 and DN2, and the values of C66–C68.
6. Netlist for the encoder input and the U_LINE circuit.
7. Turns ratios of transformer T1.
8. L1 value at 40 MHz, supplier current rating at this duty, and whether 60 V is a working or an absolute limit.
9. Written confirmation of the motor supplier for 48 V and a 52 V peak.
10. Cable and encoder cable datasheets, and the V21 SMCJ58A datasheet (Vishay).

## 9 APPROVALS AND REVISION HISTORY

| Role | Title | Name |
|---|---|---|
| Compiled by | Design reviewer | |
| Checked by | Test Manager / Reliability | |
| Approved by | Reliability Manager | |

| Issue | Date | Description of change | Reference CR | Approved by |
|---|---|---|---|---|
| - | 2026-12-22 | Design change impact analysis, 48 V DC link and 3 m cables (draft) | - | |
| A.1 | 2026-12-24 | Updated with first-level lab results (52 V regenerative peak, V21 disconnected), V21 SMCJ58A, 63 V capacitor, fuse and SMPS hiccup, capacitor size; findings consolidated (draft) | - | |
| A.2 | 2026-12-24 | Added SMPS pot result (55 V at the DC link), new finding F9, section 4.3 (pot at maximum) and 4.4 (36 V SMPS option); findings renumbered (draft) | - | |
