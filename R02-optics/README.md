# ZHO-110 optical alignment study · R02

The Seeed reference assembly places the lens roughly 7.0 mm toward the USB edge of the module from the centre of its two header rows. The centred R01 opening leaves only 4.0 mm between the assumed barrel and the opening at nominal alignment. It clips the projected barrel outline of the v24 assembly. R02 moves and enlarges the opening and relocates the capture indicator. This revision is for optical fit review.

![Assembled instrument and carrier exposed in the R02 reference assembly](ZHO-110-review-R02.png)

## Files to use together

| File | Purpose |
|---|---|
| [Integrated assembly](ZHO-110-integrated-R02.step) | 21 named occurrences, including the custom carrier, Seeed v24 reference assembly and Pololu power breakout. Coordinates use the R01 rear housing datum. |
| [Faceplate](ZHO-102-faceplate-R02.step) and [dimensioned drawing](ZHO-102-drawing-R02.svg) | Revised sight and lamp bores. The STEP represents the plate at assembly Z = 29 to 32 mm. |
| [Installed optical section](ZHO-110-section-R02.svg) | Section of the integrated STEP through the v24 barrel axis. Shows the setback between the barrel tip and front face. |
| [Marking artwork](ZHO-102-marking-R02.svg) | Full-size front panel proof with power, capture, activation and disconnect labels. Confirm switch sense before marking. |
| [Optical revision source](build_optical_revision.py) | Executed, editable Open Cascade construction and pairwise interference check. Requires the R01 integration STEP plus the two vendor files identified below. |
| [Fusion faceplate generator](build_fusion_faceplate.py) | Creates a standalone native design with dimensional constraints and named parameters. Its local mating face is Z = 0. Translate it by +29 mm along Z when assembling. Script syntax checked. Fusion execution and export of an R02 F3D remain pending. |

## Measurement from reference CAD

With the module USB end toward housing +Y, the header-row midpoint in Seeed coordinates is X = 1.741, Z = −6.111 mm. The module underside at vendor Y = −0.25 seats on an assumed header stack at housing Z = 11.6. The mapping in the generation script is (housing X, Y, Z) = (vendor Z + 6.111, vendor X − 1.741, vendor Y + 11.85) mm. The reference shoulder heights, row pitch and registration govern the result.

| Quantity | Value | Evidence |
|---|---:|---|
| Header pin pitch within each row | 2.54 mm | Cylindrical hole centres in the vendor reference model |
| Optical centre relative to housing datum | X −0.639, Y +7.009 mm | Common axis of concentric barrel surfaces |
| Barrel radius / tip height above rear housing datum | 3.925 / 25.56 mm | Vendor shape after mounting transform |
| Tip setback from outer face | 6.44 mm | 32.00 − 25.56, assuming the modeled header stack |
| Revised sight opening | Ø20.0 mm | Centred on the measured reference axis |
| Red lamp centre / minimum nominal web to aperture | (−12, +16) mm / 2.89 mm | Centre separation minus the two bore radii |
| Pololu breakout envelope | 15.24 × 10.206 × 3.766 mm | Measured model extents, including connector |

The OV5640 optical drawing specifies 68° field of view, 0.2 m to infinity focus range and a 3.02 mm f/2.2 lens. Its field-of-view axis and the entrance pupil position need confirmation. A screening calculation using a 34° half angle and the full barrel radius at the tip gives 10 − 3.925 − 6.44 × tan(34°) = **1.73 mm nominal radial allowance** at the outer face. The 2023 v24 stack and the OV5640 optical drawing may represent different shipped versions. Measure the installed stack and test all four image corners at the required oblique angles before releasing the bore. [Seeed OV5640 optical drawing](https://files.seeedstudio.com/wiki/xiaos3-sscma/OV5640-8225N-120.pdf)

## Executed checks and outstanding integration

Both R02 STEP files reopened in Open Cascade. The faceplate and all 21 integrated component shapes passed the B-rep validity check. The change in faceplate solid volume matched the analytical bore enlargement within 0.02 mm³. Pairwise common-volume checks above 0.001 mm³ found 32.162 mm³ between the grouped screw shanks and the four unthreaded housing tap pilots. The nominal optic and plate have no positive-volume interference. A clear solid model does not establish optical performance.

The Seeed and Pololu geometry is traceable to supplier files. The other R01 electronics and controls use preliminary envelopes where indicated in the component report. The detachable power coupler is shown at a reference position outside the head. Its insulated retainer, cord restraint, harness routing and physical load transfer remain open. The front-panel artwork is supplied separately for marking. The preview is a CAD projection. General tolerance ±0.10 mm and mating screw coordinate tolerance ±0.05 mm are quotation proposals.

## Reproduce the assembly

Download and extract Seeed's archive. The STEP declares product XIAO-ESP32S3-Sense v24 and a 2023-05-27 file date. The archive SHA-256 is `773c16cb7518a3a18df926979f24c7e224f19309aad69962ec8a54454e288c59`. The Pololu STEP SHA-256 is `65f9ec5cb094083ca9df3cc343d8a24fa93800d6dbd6c1f393bb903c56356cbc`. [Seeed stack archive](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/seeed-studio-xiao-esp32s3-sense-3d_model.zip) · [Pololu 2586 STEP](https://www.pololu.com/file/0J1837/usb-micro-b-connector-breakout-board.step)

From the repository root in an environment containing `cadquery-ocp-novtk==8.0.1.1.0`, run the command below. It rewrites both R02 STEP files in this directory. To build the standalone plate in Fusion, use the Python script through Utilities → Scripts and Add-Ins.

```sh
python R02-optics/build_optical_revision.py "/path/to/Seeed Studio XIAO-ESP32-S3-Sense.step" "/path/to/usb-micro-b-connector-breakout-board.step"
```

The next optical decision requires the camera lot and a physical image of the [calibrated synthetic target](../R01/validation/synthetic-target-R01.svg). The [bench test plan](../R01/validation/Acceptance-and-tests.md) specifies the distances, viewing angles and pass threshold.
