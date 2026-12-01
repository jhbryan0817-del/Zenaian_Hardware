# Assembly and machining review · R01

The released design state is a fit-study model for a stationary laboratory fixture. All drawing dimensions are millimetres. The front face normal is +Z. +Y is vertical on the bench. The nominal housing is 80 × 56 × 32 mm including the lid. The independent 80 mm-deep foot accepts yaw adjustment by repositioning the complete instrument.

## Manufacturing and inspection

The centred Ø16 aperture and provisional sensor position below describe R01. Use the [R02 faceplate drawing and optical measurements](../../R02-optics/README.md) when reviewing the Seeed v24 reference stack.

| Feature | Proposed requirement for quotation | Inspection and disposition |
|---|---|---|
| Rear housing and front panel | POM-C, clean insulating finish, linear ±0.10 unless specified. Main rear cavity corner radius 3 nominal | Inspect at controlled temperature after unclamping. Supplier to agree stock stress relief, flatness and coating/marking compatibility. |
| Housing mounting patterns | PCB centres 48 × 30, lid centres 68 × 44. Propose ±0.05 on centre coordinates about datums and ±0.10 on machined outer size | Use optical comparator or CMM at datum A (rear face), X and Y midplanes. Measured PCB hole tolerance must be added before release. |
| PCB-to-boss fit | Ø2.4 NPTH and nominal Ø2.0 screw give 0.20 radial play | Example stack ±0.05 boss centre + ±0.10 board hole position per axis gives up to 0.212 resultant error. This exceeds nominal radial play; measure, consider one round datum and slotted clearance features. Do not force four screws into a misaligned board. |
| Faceplate fastening | Four Ø2.8 lid clearances / M2.5 screws, 0.15 nominal radial play | Housing and lid each ±0.05 in X/Y could consume 0.141 radial. Evaluate screw OD, hole lower limit, mating face flatness and thermal drift. |
| Optical opening | Ø16 nominal, centre (0,0); estimated Ø8 lens. Nominal radial clearance 4 and lens setback behind outer face 5.4 | Measure actual entrance pupil and lens centre. Illustrative 30° half-angle adds 3.12 mm radius over 5.4 mm. A 0.9 mm decentre then consumes the nominal margin. Confirm using all four target corners at extreme yaw. |
| Standoff and rear hardware | Integral bosses 4 high. Board top 8.6 above rear datum. Space below board 4 | Check solder tails, nut height, washer stack and insulation. Nominal Ø3.4 rear screw holes take M3 hardware. Set length from measured stack before assembly. |
| Thread preparation | Lid pilot Ø2.05 × 8 deep. PCB pilot Ø1.6 × 4.5 deep. Thread completion is a secondary operation | Specify M2.5 × 0.45 and M2 × 0.4. Gauge thread depth including tap lead; inspect rear-wall breakthrough and test stripping on scrap. Torque limit awaits tapped POM-C coupon data. |
| Control and cable openings | Ø6.5 power switch, Ø7 arm switch, 2 × Ø3.2 LED. Rectangular 6 × 6 rim notch | Bore sizes provisional. Finalize to panel hardware drawings, anti-rotation tab and orientation. Round/deburr cable edges. Model keyed coupler capture and strain relief before approving any cutting. |
| Stand bearing face | Flatness target 0.2 over footprint; dress cable toward rear of stand | Trial on actual table surface. At a 56 mm lever arm a 2 N lateral load gives 0.112 N·m. A centred assembly with a 40 mm tipping arm needs more than 0.285 kg effective mass even before safety margin. Weigh article. Use a bench clamp or bolted base if insufficient. |

The deep pocket is accessible from +Z. Rough symmetrically, allow stock to relax and finish the sealing/mating rim last in a supported soft jaw. Use a long-reach cutter only after checking deflection and holder clearance at 26 mm depth. The R3 main corner permits a 6 mm or smaller end mill. The crescent spaces between Ø8 perimeter pillars and walls need a swept-tool test; a Ø6 tool cannot enter every narrow pocket in the idealized profile. Fill unmachinable cusps with radiused material and recheck faceplate seating. Blind pilots, threads and cable notch need separate tool setups. The stand's upright/foot intersection also needs an internal cutter-radius allowance or a two-piece bolted stand revision. STEP solids are the supplier's geometry for quotation. Toolpaths and G-code require the supplier's machine, workholding, tools, stock and postprocessor.

## Assembly sequence

1. Verify and record module SKU, sensor ID, measured height and optical position. Program and test it on a separate, current-limited service bench. Disconnect USB debug before fitting to the instrument.
2. Check the bare carrier against the drilling and artwork overlay. Populate F1, D1, R1–R3 and C1–C2. D1's band faces the camera-module supply. Inspect continuity between J1/J2 and the module before fitting U1.
3. Fit the two straight header rows to the module with its service USB edge at +Y. The nominal 3 mm lift is a fixture assumption. Gauge spacer height and solder tails. Place the stack, sensor and antenna according to the vendor revision; verify that the daughterboard is fully seated.
4. Wire J1 from the captive coupler using VBUS and GND only. J2 goes to toggle common and ON. J3 goes to the normally open arm button. J4/J5 pad 1 goes to each LED anode, pad 2 to cathode. Sleeve individual lugs; add wire labels, insulation and cable retention. Independently test OFF for no continuity through SW1.
5. Mount stand to the rear housing **before installing the PCB** so the nuts are reachable. Check screw projection and rear insulation. Fasten the board to its bosses and compare the lens axis to the opening. Fit antenna in its reserve with the cable clear of threads, metal foot and sensor flex.
6. Install the front controls, lamp retainers and matching artwork. Verify ON/OFF direction electrically before marking. Pull-test the coupler and strain relief. Dry-fit lid while observing wire bends, lug clearance and the connector. Install four M2.5 × 8 screws to coupon-qualified torque.
7. Set SW1 OFF, point at the calibrated synthetic target, then energize the qualified source. Verify the yellow lamp follows the switch. A fresh ARM press and trusted receiver are required for a captured image. Service with supply unplugged.

## Geometry status

The Fusion archive holds the feature history, lid/board screw patterns and port-spacing gauge. Most housing and board sizes use driving expressions. The nominal zero-offset optical centre is constrained to the origin in the saved sketches. For a measured nonzero lens offset, relocate both the aperture and sensor sketch centres or rebuild using nonzero optical-centre values in the supplied script. The port gauge is independent of the stand; reveal its component to inspect neighbouring port spacing.

The populated PCBA and ZHO-110 integration STEP are regenerated from the routed board and native Fusion STEP. They share the housing datum. The source-to-STEP script captures a repeatable placement transform; automatic Fusion linked-3D-PCB updates remain open. Solder fillets, flying leads, retainer, coax, exact button and toggle parts, board screws, stand hardware and real threads require first-article geometry. Cross-check the BOM and drawings after any physical measurement changes.
