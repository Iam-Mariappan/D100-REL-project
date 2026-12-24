# D10 3 m motor and encoder cable impact verification with L1 common-mode choke

Test Plan

## TEST DESCRIPTION

| Item | Description |
|---|---|
| Test name | Impact of 3 m motor and encoder cables on the AMD D10 drive (48 V SMPS supply), including L1 common-mode choke verification |
| Device under testing | AMD D10 drive PCBA 51222157D02 (AMD Drive 10B/10C) with L1 common-mode choke "500R@40MHz", KONE KM51320452, Manufacturer: Prax (Herver-9 S.L.), MPN PI-101920-00; 3 m motor cable; 3 m encoder cable; D10 geared motor |
| Supply (not under test) | Mean Well LRS-150-48 on 230 VAC, connected to X3 through the existing input rectifier; battery operation 20–30 V retained |
| Testing location | Electrical Rellab (to be confirmed) |
| Test duration | To be planned |
| References | 51222157D02/G01 AMD Drive 10B/10C schematic; 51222157D04/en/F.1 AMD Drive 10S and Drive 10P Functional Description; EC020635/en/A.1 KM51320452 (PI-101920-00) choke datasheet; 903360D02 AMD Drive 10 motor specification; Mean Well LRS-150 series datasheet; LAB-11.65.964/en/A.1 Trafox make Common mode filter verification in KDM40 |

## SUMMARY

This is the test plan. The summary is completed when the test report is written.

Planned scope: the AMD D10 drive is changed from transformer supply to a 48 V SMPS (already verified in the lab) and the motor and encoder cables are extended to 3 m. This plan measures the effect of the 3 m cables on switching voltages, dv/dt, common-mode current, overcurrent protection, encoder signals, EMC, and the thermal and peak-current stress of the untested L1 common-mode choke.

The summary table in section 10 is filled in with the results. Main decisions after the test: shielded or unshielded cables, and whether L1 KM51320452 is accepted, changed, or supplemented with additional filtering.

## 1 GENERAL

The D10 door operator design is changing in two ways:

1. The operator transformer is removed. A commercial 48 V SMPS (Mean Well LRS-150-48) on 230 VAC mains now supplies the drive through X3 and the existing input rectifier. Battery operation (20–30 V) is retained as in the existing design.
2. The motor cable and the encoder cable both become 3 m long. Previously the motor was connected with a short lead.

The supply change has already been tested in the lab: software and drive functions work as expected with the SMPS. This plan covers only the impact of the 3 m motor and encoder cables, with the SMPS-supplied drive and short leads as the reference.

The three-phase common-mode choke L1 in the drive output was selected but never tested. It is the component most affected by the longer cable, so this plan also qualifies it.

The KDM40 report LAB-11.65.964 studied a dv/dt / common-mode filter with a 5 m motor cable at 400 V class. This plan reuses its structure, measurement points and repetition rules (10 iterations, both directions, drive end and motor end), adapted to a 48 V door drive.

## 2 PURPOSE OF THE TEST

1. Measure how the 3 m motor cable changes the switching waveforms at the drive and motor terminals: peak voltage, dv/dt, ringing and phase-to-ground voltage.
2. Measure common-mode (CM) current and its effect on current sensing and the 15 A overcurrent protection.
3. Verify encoder signal integrity with the 3 m encoder cable running next to the 3 m motor cable.
4. Verify L1 (KM51320452) electrically and thermally against the D10 duty profile with the 3 m cable.
5. Measure voltage drop and speed headroom, especially in battery operation.
6. Confirm the cable recommendation in 3.4 (shielded motor and encoder cables).
7. Check EMC against EN 12015 (emission) and EN 12016 (immunity) with the 3 m cables.
8. Decide whether L1 is acceptable, needs a different part, or needs extra filtering.

## 3 SCOPE

The scope of this test is the impact of the 3 m motor and encoder cables on the D10 drive, motor and encoder, with the 48 V SMPS supply and with battery supply. Performance of L1 is evaluated by waveform, common-mode current, thermal, peak-current, inductance, impedance and dielectric tests.

Not in scope:

- SMPS integration and software functions (already verified in the lab).
- Motor suitability for a 48 V DC link (open point Q1, motor supplier).
- Gear and mechanical tests.
- Certification EMC tests (pre-compliance only).

### 3.1 Technical basis

**Drive (51222157D02, 51222157D04)**

- Power stage: six IRFH5210 MOSFETs (100 V), three IRS2101 gate drivers, 33.2 Ω gate resistors. Maximum current 5 A, PWM 20 kHz, dead time about 400 ns.
- Phase current sensing: two-phase amplifier on 0.01 Ω shunts in the low-side arms, range ±8 A, output 0–3.3 V.
- Overcurrent / short-circuit protection: 15 A ±10 % (13.5–16.5 A), measured by a shunt in the positive DC-link rail through a current mirror. The microcontroller switches off the power stage and sets error "OC". It protects against a motor wire shorted to ground, which the low-side shunts cannot see.
- L1: three-phase CMC "500R@40MHz" in the motor output, before X4A/B/C (6.3 mm fastons). The Functional Description (section 7.2) describes it as an EMI suppression ferrite.
- Input: X3, rectifier DN1/DN2, DC link C12 4700 µF, 5 A fuse, V21 TVS (minimum breakdown 53.3 V).
- Braking: above a DC-link threshold the board shorts the motor phases. The braking current then flows through the low-side MOSFETs, L1 and the motor cable. The Functional Description gives 48 V for the transformer design; record the value in the SMPS firmware.
- Balancing: after power-up the drive injects 6 A DC for about 0.5–2 s, at 3–4 test currents, with up to four attempts.
- Encoder: two Hall sensors on a 10-pole-pair magnet, 40 state changes per motor revolution, two digital signals 90° apart (SNS0, SNS1), plus TEMP (NTC). The motor type (D10 vs D1) is detected from the NTC plus series resistor voltage. Errors: EC (counting), NE (no encoder), ME (motor or encoder).
- Board ground is connected to protective earth.

**Supply as built (verified in lab, not under test)**

- LRS-150-48: 48 V ±1 %, 3.3 A, 158.4 W, ripple 200 mVp-p, mains 230 VAC.
- Connected through the existing rectifier DN1/DN2, so U_DC is about 47 V. The rectifier blocks braking energy from reaching the SMPS output.
- Battery: 20–30 V, up to 4 A, retained.
- Normal operation at about 47 V gives about 1.4× the dv/dt and CM current of the old 35 V transformer link, so the cable effects are larger than in the previous design.
- Battery operation at 20 V is the worst case for voltage drop and speed headroom.

**L1 choke KM51320452 (EC020635)**

| Parameter | Datasheet value |
|---|---|
| Rated voltage | 60 Vdc max |
| Rated current | 3 A (6 A for 1 s) |
| Inductance per winding | 2.5 µH typ at 10 kHz, 10 mVac |
| CM impedance (3 turns) | 320 Ω typ at 25 MHz, 100 Ω typ at 100 MHz |
| DCR per winding | 4.5 mΩ typ, 6 mΩ max |
| Temperature rise | 45 °C at rated current |
| Operating temperature | −40 to +130 °C (includes self-heating) |
| Hi-pot | 200 Vac, 1 mA, 2 s between windings |

**Motor (903360D02)**

| Parameter | Value |
|---|---|
| Type / control | PMSM, 4 poles, 6 slots, delta, FOC |
| DC-link voltage range | 18 to 45 V (rated 32 V), see open point Q1 |
| Rated current / peak current | 1.85 A rms / 8.6 A |
| R / Lq / Ld (line-to-line) | 1.5 Ω / 4.5 mH / 3.9 mH |
| Ke (line-to-line) | 59 mVs/rad (4.55 mV/rpm rms) |
| Insulation | Class B; 500 Vdc dielectric, 500 Vac winding, > 100 MΩ at 500 Vdc |
| Max ambient | 50 °C |
| Belt travel per motor revolution | 8.46 mm |
| Maximal application speed | 3545 rpm |

**Motor duty profile (903360D02 section 5)**

| Phase | Peak current | Duration |
|---|---|---|
| P1 close keeping | 2.3 A | 5 s to infinite |
| P2 coupler | 0.8 A | 0.5–2 s |
| P3 open | 4.6 A | 1–10 s, up to 3500 rpm |
| P4 open keeping | 1.9 A | 5 s to infinite |
| P5 close | 4.0 A | 1–10 s, up to 2300 rpm |
| P6 reverse | 6.9 A | 1 s, up to 3500 rpm |

The motor specification allows 8.6 A peak, but the power stage is specified for 5 A maximum and the current amplifier for ±8 A. The drive current limit (parameter 205) sets the real peak. Record it before testing.

### 3.2 Engineering assessment of the 3 m cables

These are estimates from the documents, to be confirmed by test.

| # | Risk | Basis | Test |
|---|---|---|---|
| A | L1 thermal overload. Rated 3 A (6 A for 1 s), but the duty needs 4.6 A for up to 10 s and 6.9 A for 1 s. Balancing injects 6 A DC for up to 2 s per step. Phase-shorting braking drives an estimated 5–7 A through L1 at high speed. The 3 m cable adds HF ripple and CM current on top. | (4.6/3)² = 2.35× rated loss for up to 10 s; balancing at 6 A for 2 s is twice the 1 s rating; braking current ≈ Ke/(2·L) ≈ 0.059/(2 × 4.5 mH) | 9.6, 9.7 |
| B | L1 does little for dv/dt. 2.5 µH and 320 Ω at 25 MHz make it an HF ferrite choke. The KDM40 Trafox filter (about 150–280 µH plus 5 nF) cut dv/dt from 3.8 to 0.28 kV/µs; L1 cannot do the same. | Impedance at 3 MHz ≈ 47 Ω | 9.2 |
| C | Cable near critical length. At 3 m the motor terminals can see up to about 2 × U_DC ≈ 94 V at 47 V, more during braking. Low stress for 500 V motor insulation; ringing at the drive end must be checked against the 100 V MOSFETs and 60 V L1. | l_c = v·t_r/2; v ≈ 150–200 m/µs, t_r ≈ 20–40 ns, l_c ≈ 1.5–4 m | 9.2, 9.8 |
| D | CM charging current. Unshielded cable (about 0.3 nF per phase): about 0.4–0.7 A per edge. Shielded (about 0.6 nF per phase): about 0.7–1.5 A per edge, before ringing. The spikes pass through the DC+ overcurrent shunt and the low-side shunts. Margin to the 13.5 A minimum trip is about 2× at 5 A load. Part of the CM current returns through the SMPS FG and mains. | i = C·dv/dt with dv/dt ≈ 1.2–2.4 V/ns at 47 V; 120 000 edges per second at 20 kHz; heating about 30 mW per phase | 9.4, 9.5 |
| E | L1 and cable resonance. The ring period (0.3–0.4 µs) is short against the 50 µs PWM period, but may coincide with the current sample at extreme duty. | f = 1/(2π√(L·C)): unshielded ≈ 3.4 MHz, shielded ≈ 2.4 MHz | 9.2, 9.4, 9.5 |
| F | Encoder disturbance. Coupling from the motor cable and CM current returning through encoder GND can cause extra or missing SNS0/SNS1 counts (EC errors), TEMP noise or wrong motor-type detection. The encoder 5 V supply drops over 3 m. | Single-ended 5 V inputs referenced to drive GND | 9.9 |
| G | Voltage drop and battery-mode speed. On the 47 V SMPS link the drop only adds loss. On a 20 V battery the drive is already voltage-limited at high speed and the cable drop lowers speed further. | 0.75 mm², 3 m: about 0.15 Ω line-to-line, about 1.3 V at 8.6 A; back-EMF at 3545 rpm ≈ 16 V rms (23 V peak) | 9.3 |
| H | Braking through the cable. The cable adds resistance and inductance in the phase-shorting path, and ringing on U_DC. U_DC plus ringing must stay below V21 (53.3 V) and L1 (60 V). | Schematic, choke datasheet | 9.8 |
| I | EMC. A 3 m cable radiates and conducts more CM noise than the short lead. Part of it returns through the SMPS to mains. | EN 12015 / EN 12016 | 9.10 |

### 3.3 Entry conditions

| ID | Condition |
|---|---|
| E1 | Reference setup K0 (SMPS, short leads) runs with the lab-verified firmware. Record firmware version, braking phase-shorting threshold and current limit (parameter 205). |
| E2 | SMPS output set to 48.0 V and sealed; SMPS FG connected to PE. |
| E3 | Battery supply set up for battery-mode tests (20 V and 30 V). |

### 3.4 Cable recommendation

The cable part numbers are not yet available. Recommendation: use a shielded motor cable and a separate shielded encoder cable. An unshielded cable is tested as a comparison (configuration K1U) so that the choice is backed by data.

1. Encoder coupling (decisive): the encoder inputs are single-ended 5 V signals referenced to drive GND. A shield on the motor cable returns CM current to the drive along a defined path close to the conductors, instead of through PE, the door frame, the encoder GND and the SMPS.
2. EMC: without a shield, a 3 m cable switching 120 000 edges per second acts as an antenna. EN 12015 radiated emission margin is the main risk of the unshielded option.
3. Precedent: the KDM40 tests used a single shielded cable grounded at both ends.

Penalty: a shield roughly doubles conductor-to-ground capacitance, so CM current per edge rises (risk D) and the L1–cable resonance drops (risk E). Tests 9.4 and 9.5 measure this.

| Item | Motor cable | Encoder cable |
|---|---|---|
| Construction | 4 cores (U, V, W, PE) with overall shield, tinned copper braid ≥ 80 % coverage (foil + braid acceptable) | Shielded; SNS0, SNS1 and TEMP each twisted with GND; +5 V with GND |
| Cross-section | ≥ 0.75 mm² | ≥ 0.25 mm² for +5 V and GND |
| Capacitance | Low-capacitance insulation preferred (PP/PE over PVC); target ≤ 150 pF/m core-to-shield | — |
| Voltage rating | ≥ 300/500 V | ≥ 30 V |
| Shield termination | 360° clamp or pigtail ≤ 30 mm to PE at the drive end, and to the motor frame | Drive end to GND/PE; one-end and both-end termination tested in 9.9 |
| Routing | ≥ 100 mm from the encoder cable where possible, crossing at 90°; if bundled, both shielded | Same |

The drive must offer a PE / shield connection point near X4 and the encoder connector. If none exists, it is recorded as a design finding (open point Q2).

### 3.5 Decisions and open points

Decided:

- Target board: D10, 51222157D02, L1 "500R@40MHz" (KM51320452).
- Supply: transformer removed; LRS-150-48 on 230 VAC, connected to X3 through the existing rectifier. Battery operation (20–30 V) retained. Software and functions verified in the lab with the SMPS; not retested here.
- Scope of this plan: impact of the 3 m motor and encoder cables only.
- No new design documents yet; the existing Functional Description 51222157D04 F.1 is the baseline.
- Cable part numbers not available: shielded motor and encoder cables recommended (3.4); unshielded tested as comparison.
- PWM 20 kHz; OC level unchanged at 15 A ±10 %.

Open:

- Q1. Motor supplier confirmation for a 48 V DC link (motor specification gives 18–45 V). Outside this plan's scope, but all cable tests run at about 47 V.
- Q2. Does the D10 drive have a PE / shield termination point near X4 and the encoder connector?
- Q3. Encoder board datasheet (supply range, output type).
- Q4. Drive current limit (parameter 205) and braking phase-shorting threshold in the SMPS firmware.
- Q5. Should 9.2 stay a performance test reviewed with the tribe (as in KDM40), or use the proposed limits?

## 4 TEST TYPE

Performance test (9.2, 9.3, compared against the short-lead reference, as in LAB-11.65.964) and qualification test (9.1, 9.4–9.11, with acceptance criteria).

## 5 REFERENCES

- 51222157D02/G01 AMD Drive 10B/10C schematic
- 51222157D04/en/F.1 AMD Drive 10S and Drive 10P Functional Description
- EC020635/en/A.1 KM51320452 / Prax PI-101920-00 common mode choke 3-ph datasheet
- 903360D02 AMD Drive 10 motor specification (D10 geared motor)
- Mean Well LRS-150 series datasheet (LRS-150-48)
- LAB-11.65.964/en/A.1 Trafox make Common mode filter verification in KDM40
- EN 12015, EN 12016, IEC 61000-4-2, IEC 61000-4-4, IEC 61000-4-6, EN 60068-2-6, EN 60068-2-30
- Cable and encoder datasheets (to be provided)

## 6 DESCRIPTION OF ABBREVIATIONS

| Abbreviation | Description |
|---|---|
| CM / DM | Common mode / differential mode |
| CMC | Common-mode choke (L1) |
| DUT | Device Under Test |
| FG | Frame ground (SMPS earth terminal) |
| FOC | Field oriented control |
| OC | Overcurrent protection / error |
| P1–P6 | Motor duty phases (motor specification section 5) |
| PE | Protective earth |
| PMSM | Permanent magnet synchronous motor |
| SMPS | Switched Mode Power Supply (LRS-150-48) |
| TDR | Time domain reflectometry |
| U_DC | DC-link voltage on C12 |

## 7 TEST MANAGEMENT

### 7.1 Responsibilities

| Item | Action | Responsible person |
|---|---|---|
| 1 | Create test plan based on the project's verification plan. | Test engineer / KTI Reliability (name to be added) |
| 2 | Checks the test plan and stores it into PDM in checked state. | Test manager / KTI Reliability |
| 3 | Proposes resources. | Test manager / KTI Reliability |
| 4 | Approve the test plan and provide information for decision-making. Releases test plan in PDM. | General manager / KTI Reliability |
| 5 | Organize budget and time for the planned test and provide test samples. | AMD drive R&D |
| 6 | Perform the test. | Test engineer / KTI Reliability |
| 7 | Report the test results. Creates new revision of test plan and stores it as test report to PDM in ready state. | Test engineer / KTI Reliability |
| 8 | Checks the test report. Changes state in PDM to checked. | Head of Hardware Reliability |
| 9 | Approve the test report. Releases test report in PDM. | Head of Rellab |
| 10 | Take care of the re-use / disposal of the test samples. | AMD drive R&D |

### 7.2 Description of the Test System

Door operator test rig: 230 VAC mains → LRS-150-48 → X3 (through DN1/DN2) → D10 drive PCBA → motor cable → D10 geared motor → door panel or load machine (adjustable to maximum door mass 150 kg, 1300 mm width). Encoder cable from the motor encoder board to the drive. Battery supply 20–30 V for battery-mode tests. The SMPS is mounted in its intended position, FG to PE.

| Config | Motor and encoder cables | L1 | Purpose |
|---|---|---|---|
| K0 | Short leads (≤ 0.3 m), as today | Fitted | Reference (lab-verified setup) |
| K1 | 3 m shielded motor and encoder cables (3.4 recommendation) | Fitted | Main DUT |
| K1U | 3 m unshielded motor and encoder cables | Fitted | Cable decision (9.2, 9.4, 9.5, 9.9, 9.10) |
| K2 | 3 m shielded | Bypassed (0 Ω links) | Contribution of L1 |
| K3 | 1 m and 2 m shielded | Fitted | Length trend (9.2, 9.4 only) |
| K4 | 3 m: coiled, bundled together, along grounded metal; shield one end vs both ends | Fitted | Worst-case routing (9.4, 9.9, 9.10) |
| K5 | 3 m | Alternative choke or filter | Corrective action if K1 fails |

#### 7.2.1 Test Monitoring points

| Channels | Name of the measurement | Measuring point |
|---|---|---|
| 1 | DC link voltage U_DC | C12, DC+ to DC− |
| 2–4 | U-V, V-W, W-U phase to phase voltage | Motor end terminals |
| 5–7 | U, V, W phase to PE voltage | Motor end terminals (PE = motor frame) |
| 8–10 | U-V, V-W, W-U phase to phase voltage | Drive X4A/B/C |
| 11–13 | U, V, W phase to PE voltage | Drive X4A/B/C |
| 14–16 | Phase currents I_U, I_V, I_W | Current probe, drive end |
| 17 | CM current (U+V+W together) | HF current probe, drive end and motor end |
| 18 | PE / shield current, motor cable | HF current probe |
| 19 | MOSFET V_DS (one high-side, one low-side) | Q27–Q32 |
| 20 | Shunt amplifier outputs, DC+ shunt current mirror, OC signal | Drive test points |
| 21 | Temperatures: L1, MOSFETs, PCB near L1 | Thermocouples |
| 22–23 | Encoder SNS0, SNS1 | Encoder end, drive input, after 74HC14 |
| 24 | Encoder +5 V and GND difference | Encoder end vs drive end |
| 25 | Shield current, encoder cable | HF current probe |
| 26 | SMPS FG / PE current | HF current probe |

#### 7.2.2 Software details

| Item | Value |
|---|---|
| D10 drive firmware | Lab-verified SMPS version (to be recorded) |
| PWM frequency | 20 kHz |
| Braking phase-shorting threshold | To be recorded (open point Q4) |
| Current limit (parameter 205) | To be recorded (open point Q4) |
| Overcurrent detection level | 15 A ±10 % |

#### 7.2.3 Hardware Details

| Item | Part / value |
|---|---|
| Drive PCBA | 51222157D02 (AMD Drive 10B/10C), revision to be recorded |
| L1 | KM51320452 / Prax PI-101920-00, batch to be recorded |
| SMPS | Mean Well LRS-150-48, serial to be recorded, output 48.0 V |
| Motor | D10 geared motor (903360D02), serial to be recorded |
| Motor cable | 3 m shielded, 3 m unshielded, 1 m, 2 m (types to be recorded) |
| Encoder cable | 3 m shielded, 3 m unshielded (types to be recorded) |

#### 7.2.4 Data sheet of Common mode choke

EC020635/en/A.1, Common mode choke 3-ph 30-40MHz, KONE KM51320452, Prax PI-101920-00. Key values are listed in 3.1.

#### 7.2.5 Measurement instruments

| Instrument | Requirement |
|---|---|
| Oscilloscope / Motor Drive Analyzer (e.g. Teledyne LeCroy MDA8108HD) | ≥ 1 GHz, ≥ 8 channels |
| Differential probes | ≥ 200 MHz, ±100 V or better |
| Passive probes with spring ground | V_DS and gate |
| AC/DC current probes | ≥ 50 MHz, 30 A |
| HF CM current probe / clamp | 100 kHz–100 MHz |
| Precision component analyzer (e.g. Wayne Kerr 6440B) | L, Z, DCR vs frequency, DC bias |
| Impedance analyzer or VNA | 10 kHz–100 MHz; TDR for cable delay |
| Dielectric analyzer (e.g. Associated Research 07850) | Hi-pot |
| Data acquisition (e.g. Dewesoft SIRIUS) and thermocouples | Long thermal runs |
| Thermal camera | L1 hotspot |
| Climatic chamber | Up to 50 °C |
| EMC pre-compliance receiver, LISN, clamps | EN 12015 ranges |

### 7.3 Specific Requirements for Device Under Test (DUT)

| Description | No of samples needed for the test |
|---|---|
| D10 drive PCBA (1 for destructive and short-circuit tests) | 3 |
| Mean Well LRS-150-48 (as lab setup) | 1 |
| L1 KM51320452 loose samples | 10 |
| D10 geared motor | 2 |
| Motor cable: 3 m shielded × 2, 3 m unshielded × 1, 1 m, 2 m | 5 |
| Encoder cable: 3 m shielded × 2, 3 m unshielded × 1 | 3 |

### 7.4 Test Time and Period

To be planned.

### 7.5 Contact persons

To be added (test engineer, test manager, AMD drive R&D owner).

## 8 RISK ASSESSMENT

| Item | Potential risks during test | Protective measures |
|---|---|---|
| 1 | Electric shock from mains voltage at the SMPS terminals | Covered terminals; isolate mains before rewiring; Take 5 procedure |
| 2 | Pinch / crush from the door panel or load machine | Guarding and emergency stop |
| 3 | Burns from L1, MOSFETs or motor during thermal and overload tests | Hot-surface labels; wait for cool-down |
| 4 | DC-link energy (4700 µF) after power off | Discharge and measure before touching |
| 5 | Fire or smoke during short-circuit and overload tests | Dedicated sample; fire-proof mat |
| 6 | Wrong phase order or wrong L1 bypass wiring | Check wiring against the diagram before power-on |
| 7 | Battery polarity reversed | Check polarity before connecting the fuse |
| 8 | Electric shock during Hi-pot | Interlocked test area |

## 9 TEST PLAN

General conditions for all waveform measurements, as in LAB-11.65.964:

- Record 10 iterations per condition, in both directions (open and close).
- Report min, average and max.
- Measure dv/dt from 10 % to 90 % of the edge.
- Use the same probes and settings for all configurations.
- Supply: SMPS on 230 VAC (U_DC about 47 V); battery 20 V and 30 V where stated.
- Load: 0 %, 50 %, 100 % door mass (150 kg). Duty phases P1–P6.
- Ambient: 25 °C; 50 °C where stated.

Execution sequence:

1. Entry conditions E1–E3.
2. 9.1 component and cable measurements.
3. 9.2, 9.3, 9.4 on K0 and K1, then K1U, K2 and K3.
4. 9.9 encoder tests. Cable decision point: shielded vs unshielded and shield termination.
5. 9.5, 9.6. Go/no-go point: if L1 fails 9.6 or 9.7, select an alternative (K5) before continuing.
6. 9.7, 9.8, 9.10.
7. 9.11 on the final configuration.

### 9.1 Inductance, impedance, capacitance and dielectric strength test of L1, and cable characterization

**Objective**

Establish L1, cable and motor baselines and find any faults or defects in the L1 windings (adapted from LAB-11.65.964 9.3).

**Acceptance criteria**

- L1: L = 2.5 µH ± tolerance (agree with supplier; proposed ±30 %), DCR ≤ 6 mΩ, impedance within ±25 % of the datasheet curve, Hi-pot pass with leakage ≤ 1 mA.
- Cable: measured values recorded and used to update the estimates in 3.2.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | L1, 10 samples: measure inductance of W1, W2 and W3 at 10 kHz and 10 mVac (datasheet condition), and at 1 kHz and 100 kHz. |
| 2 | Measure DCR per winding at 25 °C. |
| 3 | Measure CM impedance with all three windings in parallel, 1–100 MHz; compare with the datasheet curve. |
| 4 | Measure inter-winding capacitance and self-resonance frequency. |
| 5 | Hi-pot between windings at 200 Vac, 1 mA, 2 s (datasheet). Do not use the 2000 Vac level from LAB-11.65.964; it would exceed the L1 rating. |
| 6 | Motor and encoder cables: measure capacitance phase-phase and phase-shield, inductance, DC resistance and propagation delay (TDR). |
| 7 | Motor: measure winding-to-frame capacitance. |
| 8 | Tabulate the test results. |

### 9.2 Motor phase to phase voltage, phase to PE voltage and slew rate (dv/dt) measurement

**Objective**

Measure peak voltage, dv/dt, ringing frequency and time to peak at the drive end and motor end for K0, K1, K1U, K2 and K3 (adapted from LAB-11.65.964 9.1).

**Acceptance criteria (proposed)**

- MOSFET V_DS peak ≤ 80 V (80 % of 100 V).
- Voltage at drive terminals and across L1 ≤ 60 V.
- Motor terminal peak recorded (expected ≤ 2 × U_DC, well below 500 V). Performance record, reviewed with the tribe as in KDM40 (open point Q5).
- CM ringing frequency recorded and compared with the estimate in 3.2 risk E.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Set up K0 and ensure the door operator is running on the SMPS supply. |
| 2 | Configure oscilloscope channels 1–13 and 19 as in Table 7.2.1 and start recording. |
| 3 | Run open and close cycles at 0 %, 50 % and 100 % load. Capture the worst edges during P3, P5 and P6. |
| 4 | Record 10 times: peak U-V, V-W, W-U and phase-to-PE at both ends, dv/dt, ringing frequency, and V_DS peak. |
| 5 | Repeat steps 2–4 for K1, K1U, K2 and K3. |
| 6 | Compare drive end and motor end. The difference is the reflection gain of the cable. |
| 7 | Repeat K0 and K1 once on 30 V battery. |
| 8 | Tabulate the test results. |

### 9.3 Voltage drop and speed headroom (drive end, motor end)

**Objective**

Compare the voltage at the drive end and motor end with the 3 m cable, and the effect on door speed in battery operation (adapted from LAB-11.65.964 9.2).

**Acceptance criteria**

- Drop consistent with measured cable and L1 resistance (±20 %).
- SMPS supply: speed, force and door times within ±5 % of K0.
- Battery mode: speed and door times within ±5 % of K0 at the same battery voltage, or the reduction is documented and accepted by the product owner.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Record RMS U-V, V-W, W-U and phase-to-PE at both ends at 0 %, 50 % and 100 % load, both directions, 10 times, for K0 and K1. |
| 2 | Record phase current and calculate the cable plus L1 resistance drop. |
| 3 | Battery mode at 20 V and 30 V: measure maximum door speed, opening and closing time, and force at maximum door mass, for K0 and K1. |
| 4 | Tabulate the test results. |

### 9.4 Common-mode current and PE current measurement

**Objective**

Measure the CM charging current caused by the cable capacitance, the L1 insertion benefit, and the CM return path.

**Acceptance criteria**

- Peak CM current lower with L1 than without.
- Peak CM current < 50 % of 13.5 A (minimum OC trip).
- No CM resonance peak higher than in K2 (L1 bypassed).

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Clamp the HF probe around U, V and W together at the drive end (channel 17), on the motor cable shield/PE (18), and on the SMPS FG (26). |
| 2 | Record peak CM current per edge and the spectrum 100 kHz–100 MHz for K0, K1, K1U, K2, K3 and K4. |
| 3 | Calculate the L1 insertion benefit (K2 vs K1) in dB. |
| 4 | Record how the CM current divides between the motor cable shield and the SMPS FG path. |
| 5 | Tabulate the test results. |

### 9.5 Current sensing, overcurrent protection and false trips

**Objective**

Confirm that cable charging current does not corrupt current measurement or trip the 15 A overcurrent protection, and that the protection works with a short at the motor end of the 3 m cable.

**Acceptance criteria**

- Current measurement error change ≤ 2 % of full scale vs K0 (confirm with drive SW).
- OC trip within 13.5–16.5 A, and within ±5 % of K0 on the same board.
- Zero false OC trips or drive faults in the soak tests.
- Short circuit: the drive trips with error "OC" and survives. L1 inductance and Hi-pot after the test are within the datasheet values.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Measure shunt amplifier output noise at zero current and at 1.85 A for K0 and K1. |
| 2 | Overlay CM spikes on the ADC sampling instant at 20 kHz, including minimum and maximum duty. |
| 3 | Measure the OC trip level with a slow current ramp for K0 and K1. Record the DC+ shunt current mirror signal during normal running. |
| 4 | Soak test: 500 door cycles at 100 % load for K1, K1U and K4 on SMPS supply; 100 cycles on battery. |
| 5 | Short circuit at the motor end of the 3 m cable: phase-to-phase, phase-to-PE and phase-to-shield, on the destructive sample. Record peak current, time to trip, V_DS and L1 condition. |
| 6 | Tabulate the test results. |

### 9.6 L1 thermal test with motor duty profile

**Objective**

Verify the L1 temperature rise against the 3 A rating with the actual D10 door duty (risk A).

**Acceptance criteria**

- L1 hotspot ≤ 110 °C (130 °C rating minus 20 K).
- L1 rise consistent with the datasheet (45 K at 3 A) at the measured RMS current.
- No PCB discoloration.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Fit thermocouples on the L1 winding and core, the PCB near L1 and the MOSFETs; check with the thermal camera. |
| 2 | Run the worst-case door cycle at 50 °C, maximum door mass, pulley 35.01 mm: P3 open 10 s, P4, P5 close 10 s, with a P6 reversal in each cycle. Run until thermal steady state (≥ 3 × 900 s motor time constant). |
| 3 | Run continuous P1 close keeping at 2.3 A until steady state. |
| 4 | Repeat steps 2–3 for K0 and K1. |
| 5 | Tabulate the test results. |

### 9.7 L1 peak-current test

**Objective**

Check L1 at 6.9 A reversals, at the drive current limit, during 6 A balancing and during phase-shorting braking, all at or above the 6 A for 1 s rating.

**Acceptance criteria**

- CM impedance at 25 MHz at the current limit ≥ 50 % of the zero-bias value (proposed; agree with supplier).
- After stress: L change ≤ 10 %, DCR ≤ 6 mΩ, Hi-pot pass.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Bench, loose samples: measure CM impedance and DM leakage inductance with DC bias (0, 3, 6 A and the drive current limit), in one winding and with balanced three-phase current. |
| 2 | In the system at 50 °C with K1: 100 P6 reversals at 6.9 A for 1 s, and 100 peak-torque events at the drive current limit. |
| 3 | 50 power-up balancing sequences with a stuck door, so that all attempts and test currents run. |
| 4 | 50 phase-shorting braking events from maximum speed and mass (see 9.8). |
| 5 | Re-measure L1 inductance, DCR, impedance at 25 MHz and Hi-pot. |
| 6 | Tabulate the test results. |

### 9.8 Braking and DC link with the 3 m cable

**Objective**

Confirm that braking by phase shorting through L1 and the 3 m cable keeps the DC link and component voltages within limits.

**Acceptance criteria**

- Phase shorting starts at the recorded firmware threshold, same as K0.
- U_DC peak including ringing < 53.3 V (V21 minimum breakdown) and < 60 V (L1).
- V_DS ≤ 80 V.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Decelerate from maximum speed with maximum door mass in both directions; do reversals from full speed (P6) and emergency stops, for K0 and K1. |
| 2 | Record U_DC including ringing, phase currents, and the start and duration of phase shorting. |
| 3 | Record V_DS and the voltage across L1 during phase shorting. |
| 4 | Tabulate the test results. |

### 9.9 Encoder signal integrity with the 3 m encoder cable

**Objective**

Confirm that the 3 m encoder cable, routed with the 3 m motor cable, gives correct position, speed, temperature and motor-type readings (risk F).

**Acceptance criteria**

- Encoder supply at the encoder end within the encoder rated range (open point Q3).
- No glitch crosses the 74HC14 thresholds.
- Count per stroke equal to K0; no EC, NE or ME errors in 100 cycles.
- Motor type detected correctly in 50 of 50 power-ups.
- TEMP noise ≤ ±2 °C equivalent (proposed).

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Measure the encoder supply at the encoder end at maximum encoder current; calculate the drop over 3 m. |
| 2 | At 0 %, 50 % and 100 % load, record SNS0 and SNS1 at the encoder end, at the drive input and after the 74HC14. Trigger on PWM edges and look for glitches crossing the Schmitt thresholds. |
| 3 | Position check: 100 open/close cycles. Compare counted encoder states per full stroke with K0. Expected count = stroke ÷ 8.46 mm × 40 (about 4.7 counts per mm). At 3545 rpm each encoder signal is about 590 Hz (10 pole pairs) and a state change occurs about every 420 µs. |
| 4 | Record TEMP noise while running and at standstill. Check motor-type detection after 50 power-ups. |
| 5 | Repeat for K1 (separated ≥ 100 mm), K4 (bundled; encoder shield at one end vs both ends) and K1U. |
| 6 | Repeat step 3 on battery supply. |
| 7 | Apply EFT/burst on the motor cable (9.10) and monitor encoder errors. |
| 8 | Tabulate the test results. |

### 9.10 EMC pre-compliance

**Objective**

Check emissions and immunity with the 3 m cables against EN 12015 / EN 12016.

**Acceptance criteria**

- Emissions ≥ 6 dB below EN 12015 limits.
- Immunity per EN 12016: no unsafe door movement, automatic recovery.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Conducted emissions at the SMPS mains input with a LISN, 150 kHz–30 MHz, for K0, K1, K1U, K2 and K4. K0 already has the SMPS, so the difference is the cable effect. |
| 2 | Radiated emissions 30 MHz–1 GHz, cables stretched and coiled. |
| 3 | Immunity on the motor and encoder cables: EFT/burst via capacitive clamp (IEC 61000-4-4), conducted RF (IEC 61000-4-6), ESD (IEC 61000-4-2) to the motor frame and shields. |
| 4 | Monitor door operation, encoder, KCE serial interface and Wittur test interface throughout. |
| 5 | Tabulate the test results. |

### 9.11 Endurance test (final configuration)

**Objective**

Confirm that the final cable and L1 configuration has no degradation over door cycling and environmental stress.

**Acceptance criteria**

No failures. L1 drift ≤ 10 %. No fretting or heating at the fastons and cable terminations.

**Test procedure**

| S. No. | Step Action |
|---|---|
| 1 | Door cycling with K1 at 50 °C, 100 % load. Proposed 100 000 cycles, or as agreed in the reliability plan (motor lifetime 5 000 000 cycles; drive minimum 2 000 000 cycles). |
| 2 | Humidity (EN 60068-2-30, < 93 % at 40 °C) and vibration (EN 60068-2-6) with the cables and connectors fitted. |
| 3 | Before and after: repeat 9.1 on L1 and the 9.2 baseline. |
| 4 | Tabulate the test results. |

## 10 TEST RESULTS

To be filled in during testing. Use the table format of LAB-11.65.964 Table 11 for each test: configuration, supply (SMPS or battery voltage), U_DC, load, direction, 10 iterations, min / average / max, and waveform figures with probe type and scale.

Example result table for 9.2:

| S.No | Max. Voltage (V) | dV (V) | dt (µs) | dV/dt (V/ns) | Max. Voltage (V) | dV (V) | dt (µs) | dV/dt (V/ns) |
|---|---|---|---|---|---|---|---|---|
| | K0 | K0 | K0 | K0 | K1 | K1 | K1 | K1 |
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| … | | | | | | | | |
| 10 | | | | | | | | |

Summary table:

| Measurement | K0 short leads | K1 3 m shielded | K1U 3 m unshielded | K2 3 m shielded, no L1 | Limit | Result |
|---|---|---|---|---|---|---|
| Peak U-V at motor | | | | | record | |
| Peak phase-PE at motor | | | | | record | |
| dv/dt at motor (V/ns) | | | | | record | |
| V_DS peak | | | | | ≤ 80 V | |
| U_DC peak in braking | | | | | < 53.3 V | |
| Peak CM current | | | | | < 6.75 A | |
| Battery-mode door speed (20 V) | | | | | ±5 % of K0 | |
| L1 hotspot at 50 °C | | | | | ≤ 110 °C | |
| False trips / 500 cycles | | | | | 0 | |
| Encoder errors / 100 cycles | | | | | 0 | |
| Conducted emission margin | | | | | ≥ 6 dB | |

### 10.1 Periodically Calibrated

| Instrument | KONE Equipment Number | Calibration due date |
|---|---|---|
| | | |

## 11 APPROVALS AND REVISION HISTORY

| Role | Title | Name |
|---|---|---|
| Compiled by | Test Engineer / Reliability | |
| Checked by | Test Manager / Reliability | |
| Approved by | Reliability Manager | |

| Issue | Date | Description of change | Reference CR | Approved by |
|---|---|---|---|---|
| - | 2026-12-22 | D10 3 m motor and encoder cable impact verification, Test Plan (draft) | - | |
