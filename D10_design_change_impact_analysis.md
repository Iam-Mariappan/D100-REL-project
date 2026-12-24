# AMD D10 drive design change impact analysis: 48 V DC link from SMPS and 3 m motor and encoder cables

Design Review: Impact Analysis

## TEST DESCRIPTION

| Item | Description |
|---|---|
| Document name | AMD D10 drive design change impact analysis (48 V DC link from SMPS, 3 m motor and encoder cables) |
| Object under review | AMD Drive 10B/10C PCBA 51222157D02, schematic issue G01, sheets 1–6 |
| Change 1 | DC link changes from about 35 V (rectified transformer secondary) to about 47 V (commercial 48 V SMPS Mean Well LRS-150-48 through the existing input rectifier). Battery input (20–30 V) retained. |
| Change 2 | Motor cable and encoder cable both change from a short lead to 3 m. |
| Review type | Document and schematic review. No measurements were made. |
| References | 51222157D02/en/G.1 AMD Drive 10 schematic; 51222157D04/en/F.1 AMD Drive 10S and Drive 10P Functional Description; EC020635/en/A.1 KM51320452 (PI-101920-00) choke datasheet; 903360D02 AMD Drive 10 motor specification; Mean Well LRS-150 series datasheet; LAB-11.65.964/en/A.1 Trafox make Common mode filter verification in KDM40; 52269767D02/G01 AMD Drive D100 schematic (comparison only) |

## SUMMARY

The review found no change that is impossible, but eleven findings need to be closed before the design is released, six of them rated High (Section 6). The two changes act on different parts of the board.

**Change 1, 47 V DC link.** The operating point moves above the range the board was designed around. The old DC link was about 35 V (28–42 V by tolerance, about 45 V at the transformer's maximum rating). The new link is a fixed 46.6–47.8 V. Three parts of the design were sized for the old range and now have almost no margin:

1. **Braking.** The board shorts the motor phases above 48 V. The DC link now sits 1 V below that. The energy that C12 (4700 µF) can absorb before the limit falls from about 2.5 J to about 0.2 J. The braking threshold and its interaction with V21 (53.3 V) and the SMPS overvoltage trip (55.2 V minimum) must be re-set.
2. **V21 TVS.** Its stand-off voltage appears to be 48 V (minimum breakdown 53.3 V). The operating voltage is now at its stand-off. Leakage, heating and clamping above 53.3 V must be checked.
3. **C12 voltage rating.** The rating is not on the schematic. It must be confirmed for 48.5 V (52.8 V if the SMPS output is adjusted up).

Other affected parts: the flyback supply (secondary rectifier V22 60 V, loss of frequency dithering through R17), MOSFET voltage margin (100 V devices at 2.1× instead of 2.9×), U_DC and U_LINE measurement scaling, and the motor DC-link rating (45 V in the motor specification, supplier confirmation not yet received).

**Change 2, 3 m cables.** The motor output has only L1 as filtering. The cable adds about 0.3–0.6 nF per phase and 1.5–3 µH per conductor. Expected effects: ringing and overshoot at the MOSFETs, charging-current spikes in the current-sense and overcurrent paths, higher peak and thermal stress on L1 (rated 3 A, 6 A for 1 s, against a 4.6–6.9 A duty), and noise coupling into the encoder inputs. The encoder inputs have high-impedance pull-ups and no visible surge or ESD protection.

**Combined effect.** Both changes raise dv/dt and ringing amplitude together. At 47 V the cable effects are about 1.34 times larger than they would be at 35 V. The cable tests must therefore run at the new DC link.

The lab functional check (software and functions) is reported as passed. It does not show component stress, so the items below remain open.

## 1 GENERAL

The D10 door drive is being modified in two ways:

1. **DC link supply.** The operator transformer is removed. A commercial 48 V SMPS on 230 VAC feeds connector X3 and passes through the existing input rectifier (DN1) to the DC link capacitor C12. Battery operation through X5 and DN2 (0–30 V) is retained.
2. **Cables.** The motor cable (connector X4) and the encoder cable (connector X10) both become 3 m long.

New design documents have not yet been created. This analysis uses the existing documents of the transformer-supplied design and shows where those documents no longer hold.

## 2 PURPOSE OF THE ANALYSIS

1. Compare the old and new operating conditions with numbers.
2. Identify, sheet by sheet and reference by reference, the circuits and components of the D10 schematic that are affected by each change.
3. Rate each impact and state what must be verified.
4. List the review findings in priority order.
5. Show which items the 3 m cable test plan already covers, and which items need separate verification.

## 3 SCOPE

In scope: schematic 51222157D02 (sheets 1–6), the effect on firmware constants where the schematic fixes them, connectors X3, X4, X5, X10, the motor and L1.

Not in scope: mechanical design, certification EMC, SMPS internal design.

### 3.1 Method and assumptions

- Source of component data: the schematic text, the Functional Description, the L1 datasheet, the motor specification and the SMPS datasheet. Part ratings that are not in these documents come from public datasheets and are marked.
- The schematic was read as text with component positions. Connections were inferred from reference designators and placement. Where a conclusion depends on an inferred connection, the text says "(inferred)". These points must be confirmed against the netlist.
- Cable values are assumptions: 100–200 pF/m (unshielded to shielded), 0.5–1 µH/m, 0.75 mm² for the motor cable and 0.25 mm² for the encoder cable. Edge times of 20–40 ns are assumed. Both are to be measured.
- Impact rating:
  - **High:** a limit is reached or exceeded, or a protection function changes. Must be closed before release.
  - **Medium:** margin is reduced and needs measurement or a documented decision.
  - **Low:** change is small and expected to be acceptable. Check during normal testing.

## 4 OPERATING POINT COMPARISON

| Parameter | Existing design | New design | Source |
|---|---|---|---|
| DC link supply | Transformer, centre-tapped 24 VAC, rectified by DN1 | LRS-150-48 SMPS, through the same rectifier (one diode path) | Functional Description 2.7; user |
| Nominal DC link | About 35 V | About 47 V (48 V ±1 % minus rectifier drop of 0.7–0.9 V) | Functional Description 2.7.3; LRS-150 datasheet |
| DC link range | 28–42 V (35 V ±20 %); about 45 V at the connector rating (32.4 VAC) | 46.6–47.8 V; about 52 V if the SMPS potentiometer is turned to its maximum (52.8 V) | Functional Description Table 19; LRS-150 datasheet |
| Ripple | 100 Hz ripple and load sag | 200 mVp-p, 65 kHz, regulated | LRS-150 datasheet |
| Ratio to nominal | 1.00 | 1.34 | Calculated |
| Braking threshold (phase shorting) | 48 V, 6 V above the 42 V maximum | Recorded value to be confirmed. At 48 V it is 1 V above nominal | Functional Description 2.7 |
| Energy C12 can absorb up to 48 V | About 2.5 J (nominal), 1.3 J (high line) | About 0.2 J (0.7 J if the limit moves to 50 V) | ½·4700 µF·(V_limit² − V_DC²) |
| Supply overload capability | Transformer, 6 A secondary rating | 158 W, hiccup at 110–140 % | LRS-150 datasheet |
| Supply overvoltage | None | 55.2–64.8 V, output shuts down until mains is cycled | LRS-150 datasheet |
| Motor cable | Short lead | 3 m | Change request |
| Encoder cable | Short lead | 3 m | Change request |
| Motor DC-link range | 18–45 V (R4); X4 specified 0–45 V | Same specification, 47 V is above it | Motor specification; Functional Description Table 20 |

## 5 IMPACT ON THE SCHEMATIC

Sheet names: 1 LCE interface, 2 I/O, 3 Power supply, 4 Processor, 5 Powerstage, 6 Serial interfaces.

### 5.1 Change 1: DC link from 35 V to 47 V

**Sheet 3, Power supply**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| A1 | C12 4700 µF (DC link capacitor) | High | Voltage rating is not on the schematic or in the documents. Operating voltage is now 47–48.5 V against a design range of 28–45 V. A 50 V part would have no margin. | Read the voltage and ripple-current rating from the BOM. Recommend a rating of at least 63 V. Confirm temperature rise at ripple current. |
| A2 | V21 TVS "48V" | High | The minimum breakdown of 53.3 V (Functional Description) matches a 48 V stand-off part. The normal DC link is now at the stand-off. Leakage current rises near stand-off. The part clamps near 77 V during a surge. | Measure V21 leakage and temperature at 48.5 V and 50 °C. Check the clamp voltage against L1 (60 V) and the MOSFETs (100 V). Evaluate a higher stand-off part. |
| A3 | DN1 (200 V, 2 × 8 A) input rectifier, connector X3 | Medium | DC from the SMPS passes through one diode of DN1. Drop is about 0.7–0.9 V. At the SMPS limit of 3.3 A dissipation is about 3 W in one half of the package. 200 V rating is sufficient. | Define and mark the X3 pins (plus to pin 2 or 3, minus to pin 1, GND). Measure DN1 temperature at full load. |
| A4 | X5 battery input, DN2 | Low | Battery 20–30 V is below the 47 V link, so DN2 is reverse biased while the SMPS is present. The SMPS cannot charge or load the battery. On mains loss the link falls to the battery level, as before. | Confirm the changeover from SMPS to battery without reset. |
| A5 | SI1 fuse 5 A fast, holder H1 | Low | The SMPS is limited to 3.3 A. The battery path still needs 5 A. | None. |
| A6 | Flyback: U15 UCC2801, T1 E16/8/5, Q6 IRF7451, R42 0.39 Ω current shunt | Medium | Q6 is a 150 V, 3.6 A device (public datasheet), so voltage margin is acceptable. Higher input changes the duty cycle, the on-time at light load and the reflected voltage on the primary. The 0.39 Ω shunt limits the peak current to about 2.6 A (assuming a 1 V current-sense threshold), so the saturation limit (3 A) is still protected. | Measure Q6 drain voltage at no load and full load at 48.5 V. Check output regulation of 24 V, 12 V, 6.5 V. |
| A7 | Flyback start-up resistors R148, R83, R210, R81 (3.32 kΩ each, inferred to be in series from +DC to U15 VCC) | Low | Start-up current rises from about 1.7 mA to 2.6 mA. Dissipation per resistor stays below 0.1 W. | Check the dissipation if the string stays connected after start-up. |
| A8 | Flyback diodes V9, V10, V25 (RS1G, 400 V) and V22 (1 A, 60 V); roles inferred (secondary rectifiers, clamp) | Medium | Reverse voltage on a secondary diode equals the output voltage plus the input voltage times the turns ratio. It rises 34 % with the input. The 400 V diodes have margin. The 60 V diode V22 depends on the turns ratio of T1, which is not in the documents. | Measure the reverse voltage across V22 and the other rectifiers at 48.5 V. Keep at least 20 % margin. |
| A9 | R17 1 MΩ frequency dither | Medium | The 100 Hz ripple that spread the flyback frequency (about 70 kHz) is gone. The mean current through R17 changes with the DC level (from about 35 µA to 47 µA), so the switching frequency shifts. EMI is no longer spread. | Measure the flyback frequency and the conducted emission at the SMPS input. |
| A10 | U_DC and U_LINE dividers (R26/R24 and R49/R38, 82.5 kΩ/4.75 kΩ, 10 nF filters, clamps V16 and V17 BAV99) | Medium | Ratio is about 18.4:1. With a 3.3 V reference, full scale is about 60 V. 47 V gives 2.6 V at the processor (79 % of full scale). 53 V gives 2.9 V. Firmware thresholds (21 V, 18 V, 48 V) were set for 35 V. U_LINE (inferred) was intended for an AC or pulsating input. | Check the firmware constants for U_DC and U_LINE, the measurement accuracy at 47 V, and line-loss detection with a DC supply. |
| A11 | C30 10 µF, C81, C38, C29, C32, C9 and other capacitors on +DC (values 10 nF to 10 µF) | Low | Ratings not on the schematic. | Confirm that every capacitor on +DC is rated for at least 63 V. |

**Sheet 5, Powerstage**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| A12 | Q27–Q32 IRFH5210 (100 V MOSFETs) | Medium | Ratio of rating to DC link falls from 2.9 to 2.1 before any overshoot. The overshoot allowance falls from about 65 V to about 53 V. | Measure V_DS peak at the worst edge. Proposed limit 80 V. |
| A13 | Gate drive U2–U4 IRS2101, bootstrap diodes V19, V20, V38 (BAW21W), C15, C16, C35 220 nF, gate resistors R50–R63 33.2 Ω | Medium | The switching voltage is 34 % higher, so dv/dt is 34 % higher. The Miller current into the off MOSFET (C_rss × dv/dt) rises in the same proportion and may lift its gate toward the threshold. The bootstrap diode reverse voltage is about 59 V against a 200 V rating. | Measure V_GS of the off MOSFET during the opposite switch edge at 48.5 V. Check dead time (about 400 ns). |
| A14 | Current sense: shunts R1, R6, R7 0.01 Ω, amplifiers U13, filters R8 and R10 100 Ω with C2 and C3 10 nF | Low | Low-side shunts do not see the DC link voltage. Higher dv/dt adds more switching noise. | Check current measurement noise at 47 V. |
| A15 | Short-circuit protection Q1–Q3 BSS63 (100 V), Q4 BSS64 (80 V), D23 and D26 BAV99, zener V5 | Medium | Transistor voltage ratings are sufficient for 47–53 V. The trip level is set by current, but a short circuit rises faster at 47 V (di/dt = V/L), so the peak current reached before the stage turns off is higher. | Measure the peak current at trip for a phase-to-ground short at 47 V. Trip level 15 A ±10 %. |
| A16 | Braking: motor-phase shorting at the DC link limit | High | See Section 4. The DC link is 1 V below a 48 V limit. Energy capacity of C12 falls by about 90 %. The phase-shorting current flows through L1 (see B1). | Record the braking threshold in the lab firmware. Choose it between the SMPS maximum and V21 (53.3 V). Measure DC link peak in a worst-case deceleration. |

**Sheet 4, Processor**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| A17 | U5 STM32 ADC inputs U_DC, U_LINE | Medium | Hardware unchanged. Firmware scaling and thresholds depend on the DC level (see A10, A16). | Review the firmware constants. The lab check reports normal function. |

**Connectors, motor and supply**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| A18 | X4 phase connector (specified 0–45 V) and the D10 motor (DC link 18–45 V) | Medium | The operating voltage is 47 V, 2 V above both specifications. Motor insulation (500 V) is not at risk. The question is thermal and magnetic validation at the higher voltage. The motor supplier has not confirmed 48 V. | Obtain written confirmation from the motor supplier. |
| A19 | L1 (60 Vdc rating) | Medium | 47 V normal operation is within the rating. A V21 clamp event (near 77 V) exceeds it. | Keep transients below 60 V with a lower clamp or a higher-rated choke. |
| A20 | SMPS output protection | Medium | Overvoltage trip at 55.2 V minimum latches the output off. Overload hiccup at 110–140 % (174–222 W). Peak motor demand at maximum door mass is estimated at 120–130 W. | Measure the SMPS output at peak load and in braking. Cover the SMPS potentiometer setting. |
| A21 | SMPS earth (FG) and conducted noise | Medium | The SMPS adds 65 kHz switching noise and a new return path to mains for common-mode current. | Measure conducted emission at the SMPS input (EN 12015). |

### 5.2 Change 2: 3 m motor and encoder cables

**Sheet 5, Powerstage, motor output**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| B1 | L1 three-phase choke "500R@40MHz" (KM51320452) | High | L1 is rated 3 A (6 A for 1 s). The duty is 4.6 A for up to 10 s, 6.9 A for 1 s and a balancing current of 6 A for up to 2 s. Braking by phase shorting is estimated at 5–7 A. The 3 m cable adds HF current. The inductance is 2.5 µH, so the choke attenuates MHz noise but does not limit dv/dt. The schematic label (500 Ω at 40 MHz) is not stated in the datasheet text (320 Ω at 25 MHz, 100 Ω at 100 MHz). | Thermal and peak-current tests. Confirm the 40 MHz value with the supplier. |
| B2 | Q27–Q32 IRFH5210, phase nodes | High | The cable inductance (1.5–3 µH) and capacitance (0.3–0.6 nF per phase) form a resonance at about 2.4–3.4 MHz with L1. Peak voltage at the motor end may approach twice the DC link (about 94 V). At the drive end ringing adds to the DC link of 47 V. | Measure V_DS and phase voltage at both ends. Proposed limit for V_DS 80 V. |
| B3 | Output filtering at X4A, X4B, X4C | High | Only L1 is present. No capacitor or snubber is visible on the phase outputs. The D100 schematic (52269767D02) shows 2.2 nF per phase placed next to its choke (C104, C123, C124), which indicates that a damped output filter was considered for the next design. | Evaluate a per-phase RC damping network or capacitor next to L1 after the first measurements. |
| B4 | Current-sense filters (R8, R10 100 Ω with C2, C3 10 nF; R28, R29 with C7 100 pF, C10 and C11 22 pF) and short-circuit comparator | Medium | The 1 µs filter reduces the 0.3–0.4 µs ring. Charging-current spikes of 0.4–1.5 A per edge add to the phase current and appear in the positive-rail shunt. The margin to the 13.5 A minimum trip level is about 2× at 5 A. | Measure the current spikes and sampling noise. Soak test for false trips. |
| B5 | Motor control parameters in firmware (resistance, back-EMF) | Low | The cable adds about 0.15 Ω line-to-line (10 % of the 1.5 Ω motor). Balancing and current control use the motor model. | Check whether the firmware identifies or fixes the resistance. |
| B6 | Voltage drop | Low (47 V) / Medium (20 V battery) | About 1.3 V at 8.6 A. At 20 V battery the back-EMF at maximum speed (23 V peak) already exceeds the link, so the drop lowers speed further. | Measure battery-mode door speed and time. |
| B7 | X4 faston connection and motor cable routing | Medium | Fastons at the end of a 3 m cable need strain relief. The shield and PE termination are not defined on the board (X6 is the only PE faston). | Define shield termination and cable clamp. |

**Sheet 2, I/O, encoder input X10 (SNS0, SNS1, TEMP, +5 V)**

| ID | Circuit / component | Impact | Basis | Verification / action |
|---|---|---|---|---|
| B8 | SNS0 and SNS1 input chains (R4, R5 1.21 kΩ series; R277, R279 18.2 kΩ; R40, R41 33.2 kΩ; C219, C220 1 nF). Topology inferred from placement. | High | The Hall outputs are open-drain with weak pull-ups of tens of kilohms. Cable capacitance (0.3–0.6 nF) adds an extra 5–20 µs time constant. This is small against the signal period (each channel 590 Hz at 3545 rpm, state change every 420 µs). The larger risk is noise. Assuming 20 pF mutual capacitance between the encoder cable and the motor cable, a 47 V edge injects a pulse of about 0.3–3 V at the connector node, depending on where the filter capacitor sits. The input thresholds are 1.9 V (low) and 2.8 V (high). | Measure the noise at the connector and at the processor. Confirm the pull-up and series values from the netlist. Count errors over 100 door cycles. |
| B9 | X10 protection | Medium | No surge or ESD clamp is visible on SNS0, SNS1 or TEMP (only V13 and V14 33 V clamps on the photocell inputs). A longer cable raises ESD and fast-transient exposure (EN 12016). | Add the protection test. Evaluate a series resistor and clamp. |
| B10 | TEMP input and motor-type detection (R70, R80 15 kΩ; inferred) | Low | The cable adds about 0.4–0.7 Ω in the loop. This is negligible against the NTC network of kilohms. Noise pick-up may disturb the type detection at power-up. | Check the motor-type detection over 50 power-ups. |
| B11 | Encoder 5 V supply (pin 1, 15 mA) | Low | Cable drop at 15 mA is about 6–11 mV. Decoupling at the encoder end is not part of the drive. | Measure the supply at the encoder end. |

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

## 6 REVIEW FINDINGS

| No. | Finding | Rating | Recommendation |
|---|---|---|---|
| F1 | Braking threshold, C12 energy and V21 form a narrow window (A16, A2) | High | Fix the braking threshold between the SMPS maximum and 53.3 V. Measure DC link peak in worst-case braking. Document the value in the new Functional Description. |
| F2 | V21 stand-off equals the operating voltage (A2) | High | Measure leakage and temperature. Evaluate a higher stand-off TVS. |
| F3 | C12 voltage rating unknown (A1) | High | Confirm in the BOM. Use at least 63 V. |
| F4 | L1 current rating is below the motor duty (B1) | High | Run the thermal and peak-current tests. Prepare an alternative. |
| F5 | MOSFET voltage margin with ringing from the cable (A12, B2, B3) | High | Measure V_DS. Evaluate output damping if V_DS exceeds 80 V. |
| F6 | Encoder inputs: noise margin and no ESD protection (B8, B9) | High | Count test, noise measurement, add protection test. Evaluate shielded cable and input protection. |
| F7 | Flyback stress and EMI at 47 V (A6, A8, A9) | Medium | Measure secondary reverse voltages, frequency, conducted emission. |
| F8 | Motor and X4 specified to 45 V (A18) | Medium | Written confirmation from the motor supplier. |
| F9 | Firmware constants for the DC link (A10, A17) | Medium | Review the list of constants. Confirm that the lab check covered line-loss and braking. |
| F10 | SMPS overload and overvoltage latch (A20) | Medium | Measure the SMPS output at peak load and in braking. |
| F11 | Documents: the Functional Description still describes the transformer design | Low | Update before release. |

## 7 VERIFICATION MAPPING

The 3 m cable test plan (D10_3m_motor_cable_test_plan) covers the cable items. The 48 V items need a short separate list.

| Item | Covered by the cable test plan | Additional verification needed |
|---|---|---|
| B1, A19 | 9.6 L1 thermal, 9.7 L1 peak current | None |
| B2, B3, A12 | 9.2 voltage and dv/dt | Run at 47 V as in the plan |
| B4, A14, A15 | 9.5 current sensing and overcurrent | Include a short-circuit peak current measurement at 47 V |
| A16, A2 | 9.8 braking with the 3 m cable | Braking threshold and DC link peak with short leads as reference |
| B8–B11 | 9.9 encoder integrity | Add ESD and fast-transient test on X10 |
| B12 | 9.10 EMC | Include the SMPS conducted emission |
| B6 | 9.3 voltage drop | None |
| A1, A3, A4, A5, A11 | Not covered | Component ratings and temperature review at 48.5 V |
| A6–A9 | Not covered | Flyback stress and frequency measurement |
| A10, A17 | Not covered | Firmware constants review |
| A18, A20, A21 | Not covered | Motor supplier confirmation, SMPS peak load, SMPS earth path |
| A13 | Partly (9.2 records V_GS) | Add V_GS of the off MOSFET during switching |

## 8 INFORMATION NEEDED

1. BOM and parts list: voltage rating of C12 and all capacitors on +DC; V21 part number; the pull-up and series resistors on SNS0, SNS1, TEMP.
2. Netlist or layout of the encoder input and the U_LINE circuit, to confirm the inferred connections.
3. Transformer T1 turns ratios, to calculate the secondary diode stress.
4. Firmware: braking threshold, U_DC and U_LINE scaling, power-up and power-down thresholds, current limit.
5. L1 datasheet value at 40 MHz and the supplier's current rating at the actual duty.
6. Written confirmation of the motor supplier for 48 V.
7. Cable and encoder cable datasheets.

## 9 APPROVALS AND REVISION HISTORY

| Role | Title | Name |
|---|---|---|
| Compiled by | Design reviewer | |
| Checked by | Test Manager / Reliability | |
| Approved by | Reliability Manager | |

| Issue | Date | Description of change | Reference CR | Approved by |
|---|---|---|---|---|
| - | 2026-12-22 | Design change impact analysis, 48 V DC link and 3 m cables (draft) | - | |
