# Engineering file inventory

70 files are included in this review package, including this index. Paths are relative to the repository root. Independent CAD, EDA and software checks have the scope indicated in each row. No physical-device test is recorded.

The latest integrated fit model is [R02](R02-optics/ZHO-110-integrated-R02.step). The native parametric Fusion baseline is [R01](R01/mechanical/ZHO-100-R01.f3d).

## Outstanding release deliverables

| Deliverable | Current state |
|---|---|
| Managed Fusion Electronics design and live-linked 3D PCB | Hub project creation returned an offline-state error. Local supported-interface requests later timed out at 120 s. Editable EAGLE assets, source-to-STEP generator and checked review copies are available. |
| Native Fusion ERC and DRC reports | Independent final KiCad reports supplied. Native checks require a working Fusion Electronics project. |
| R02 native Fusion archive | Editable generation script and checked STEP supplied. The native baseline archive remains R01. |
| Purchase-ready BOM, fabrication release and CNC machine program | Exact camera, control and alternate supply details, retained coupler, supplier-specific DFM, machine setup and post remain open. STEP and drawing files are for review and quotation. |
| Physical validation and first article | Firmware compiled, host TLS tested and digital models checked. On-device capture, disable, thermal, electrical, fit and machining measurements require a physical article. |

## Project

| File | Revision | Purpose and verification |
|---|---|---|
| [Inventory.md](Inventory.md) | R01–R02 | Per-file index and fabrication-release status. |
| [README.md](README.md) | R01–R02 | Project entry point and current release disposition. |

## R01

| File | Revision | Purpose and verification |
|---|---|---|
| [README.md](R01/README.md) | R01 | Guide to the editable baseline and offline Fusion recovery. |

## R01/electronics

| File | Revision | Purpose and verification |
|---|---|---|
| [ZHO-200-R01.lbr](R01/electronics/ZHO-200-R01.lbr) | R01 | Editable EAGLE XML device, symbol and land-pattern library. Supplier footprint audit remains open. |
| [ZHO-201-R01.brd](R01/electronics/ZHO-201-R01.brd) | R01 | Routed two-layer carrier. 13 placements, 28 assigned contacts. Independently checked with KiCad and copper checker. |
| [ZHO-201-R01.sch](R01/electronics/ZHO-201-R01.sch) | R01 | Editable Autodesk EAGLE XML schematic. Nine net memberships reconciled with the board and ERC review copy. |
| [ZHO-201-assembly-R01.svg](R01/electronics/ZHO-201-assembly-R01.svg) | R01 | Top assembly placement drawing exported from the independently imported board. |
| [ZHO-201-schematic-review-R01.svg](R01/electronics/ZHO-201-schematic-review-R01.svg) | R01 | Plotted from the independent ERC schematic, including its power-source and unused-pin annotations. |
| [ZHO-202-PCBA-R01.step](R01/electronics/ZHO-202-PCBA-R01.step) | R01 | Drilled substrate and populated carrier envelopes regenerated from board source. B-rep checked. |
| [build_3d_review.py](R01/electronics/build_3d_review.py) | R01 | Executed OCP generator for the board and integrated R01 STEP files. Reads the routed file. |

## R01/electronics/review-CAM

| File | Revision | Purpose and verification |
|---|---|---|
| [SMD-placement-R01.csv](R01/electronics/review-CAM/SMD-placement-R01.csv) | R01 | Six top-side SMD positions and rotations compared with EAGLE placements. |
| [ZHO-201-B_Cu.gbl](R01/electronics/review-CAM/ZHO-201-B_Cu.gbl) | R01 | Bottom copper Gerber from the DRC review board. File termination checked. Supplier CAM review open. |
| [ZHO-201-B_Mask.gbs](R01/electronics/review-CAM/ZHO-201-B_Mask.gbs) | R01 | Bottom solder mask Gerber from the DRC review board. File termination checked. Supplier CAM review open. |
| [ZHO-201-Edge_Cuts.gm1](R01/electronics/review-CAM/ZHO-201-Edge_Cuts.gm1) | R01 | Board outline Gerber from the DRC review board. File termination checked. Supplier CAM review open. |
| [ZHO-201-F_Cu.gtl](R01/electronics/review-CAM/ZHO-201-F_Cu.gtl) | R01 | Top copper Gerber from the DRC review board. File termination checked. Supplier CAM review open. |
| [ZHO-201-F_Mask.gts](R01/electronics/review-CAM/ZHO-201-F_Mask.gts) | R01 | Top solder mask Gerber from the DRC review board. File termination checked. Supplier CAM review open. |
| [ZHO-201-F_Paste.gtp](R01/electronics/review-CAM/ZHO-201-F_Paste.gtp) | R01 | Top paste stencil Gerber from the DRC review board. File termination checked. Supplier CAM review open. |
| [ZHO-201-F_Silkscreen.gto](R01/electronics/review-CAM/ZHO-201-F_Silkscreen.gto) | R01 | Top legend Gerber from the DRC review board. File termination checked. Supplier CAM review open. |
| [ZHO-201-NPTH.drl](R01/electronics/review-CAM/ZHO-201-NPTH.drl) | R01 | Review Excellon nonplated drills, four coordinates checked. |
| [ZHO-201-PTH.drl](R01/electronics/review-CAM/ZHO-201-PTH.drl) | R01 | Review Excellon plated drills, 26 coordinates checked. |
| [ZHO-201-job.gbrjob](R01/electronics/review-CAM/ZHO-201-job.gbrjob) | R01 | Gerber job metadata exported alongside the seven layer files. Supplier approval open. |

## R01/engineering

| File | Revision | Purpose and verification |
|---|---|---|
| [Architecture-and-decisions.md](R01/engineering/Architecture-and-decisions.md) | R01 | Architecture diagram, comparisons, requirements conflicts, assumptions, decisions and primary sources. |
| [Component-selection.md](R01/engineering/Component-selection.md) | R01 | Engineering comparison and interface review. Incoming part and ordering-code checks are identified. |
| [Risks-and-revisions.md](R01/engineering/Risks-and-revisions.md) | R01 | Failure analysis, mitigation, remaining tests and changes through optical R02. |
| [ZHO-registers-R01.xlsx](R01/engineering/ZHO-registers-R01.xlsx) | R01 | Editable requirements, power scenarios and BOM/cost. Formula results and one load sensitivity case checked. |

## R01/firmware

| File | Revision | Purpose and verification |
|---|---|---|
| [Bring-up.md](R01/firmware/Bring-up.md) | R01 | Toolchain, build invocation, private provisioning, receiver operation and failure behaviour. |

## R01/firmware/ObservationHead

| File | Revision | Purpose and verification |
|---|---|---|
| [ObservationHead.ino](R01/firmware/ObservationHead/ObservationHead.ino) | R01 | ESP32-S3 camera application. Compiled twice. Device, RF and image behaviour require hardware. |
| [lab_settings.h](R01/firmware/ObservationHead/lab_settings.h) | R01 | Empty provisioning template included in the checked blank build. |

## R01/mechanical

| File | Revision | Purpose and verification |
|---|---|---|
| [Assembly-and-CNC.md](R01/mechanical/Assembly-and-CNC.md) | R01 | Assembly order, proposed CNC tolerances, machinability limits and first-article inspections. |
| [ZHO-100-R01.f3d](R01/mechanical/ZHO-100-R01.f3d) | R01 | Native Fusion feature history with 22 user parameters. Archive integrity and Fusion timeline checked. |
| [ZHO-100-R01.step](R01/mechanical/ZHO-100-R01.step) | R01 | Whole Fusion baseline assembly. Reopened and B-rep checked. |
| [ZHO-100-assembly-R01.svg](R01/mechanical/ZHO-100-assembly-R01.svg) | R01 | Assembled and exploded projections from the baseline Fusion STEP. |
| [ZHO-100-section-R01.svg](R01/mechanical/ZHO-100-section-R01.svg) | R01 | Centre section through the original estimated lens position. Superseded for v24 optical analysis. |
| [ZHO-101-R01.step](R01/mechanical/ZHO-101-R01.step) | R01 | Rear housing for CNC review. Reopened as a valid solid. Tool access and shop tolerances pending. |
| [ZHO-101-drawing-R01.svg](R01/mechanical/ZHO-101-drawing-R01.svg) | R01 | Dimensioned housing, screw patterns and pocket schedule. Engineering review. |
| [ZHO-102-R01.step](R01/mechanical/ZHO-102-R01.step) | R01 | Original centred-aperture lid. Valid solid. Superseded for the Seeed v24 reference stack. |
| [ZHO-102-drawing-R01.svg](R01/mechanical/ZHO-102-drawing-R01.svg) | R01 | Baseline centred-hole drawing. Superseded for the v24 camera. |
| [ZHO-102-marking-R01.svg](R01/mechanical/ZHO-102-marking-R01.svg) | R01 | Full-size panel marking proof for the original aperture. Switch state direction requires bench check. |
| [ZHO-103-R01.step](R01/mechanical/ZHO-103-R01.step) | R01 | Independent bench fixture. Valid solid. Table stability and cutter-radius test pending. |
| [ZHO-103-drawing-R01.svg](R01/mechanical/ZHO-103-drawing-R01.svg) | R01 | Stand geometry, mounting and inspection notes. Engineering review. |
| [ZHO-110-integration-R01.step](R01/mechanical/ZHO-110-integration-R01.step) | R01 | Routed carrier and preliminary component envelopes in the R01 housing. Pairwise overlap checked. |
| [ZHO-201-R01.step](R01/mechanical/ZHO-201-R01.step) | R01 | Fusion substrate geometry and mounting holes. Valid reference solid. |
| [build_mechanical.py](R01/mechanical/build_mechanical.py) | R01 | Fusion generator used for R01. Its installed Fusion execution produced the archived design and individual STEP files. |
| [restore_fusion_project.py](R01/mechanical/restore_fusion_project.py) | R01 | Online hub and assembly restoration. Python syntax checked. Cloud run pending. |

## R01/validation

| File | Revision | Purpose and verification |
|---|---|---|
| [Acceptance-and-tests.md](R01/validation/Acceptance-and-tests.md) | R01 | Executed results, ten acceptance dispositions and physical verification procedures. |
| [check_carrier.py](R01/validation/check_carrier.py) | R01 | Executed schematic/board contact, copper, drilling and spacing check. Nine nets matched. |
| [lab_receiver.py](R01/validation/lab_receiver.py) | R01 | Mutual-TLS JPEG receiver with optional temporary viewer. Loopback and decoded display queue tested. |
| [synthetic-target-R01.svg](R01/validation/synthetic-target-R01.svg) | R01 | Optical station target with four corner IDs and scale bar. Requires display calibration. |
| [test_receiver.py](R01/validation/test_receiver.py) | R01 | Reproducible ephemeral-certificate regression. Eight host-side assertions passed. |

## R01/validation/eda-review

| File | Revision | Purpose and verification |
|---|---|---|
| [DRC.rpt](R01/validation/eda-review/DRC.rpt) | R01 | Actual KiCad DRC result. Zero violations, unconnected pads or footprint errors under the included profile. |
| [ERC.rpt](R01/validation/eda-review/ERC.rpt) | R01 | Actual KiCad ERC result. Zero errors and zero warnings. Ignored tests listed in report. |
| [ZHO-201.kicad_dru](R01/validation/eda-review/ZHO-201.kicad_dru) | R01 | Rules used by the KiCad board review. Actual supplier profile pending. |
| [ZHO-201.kicad_pcb](R01/validation/eda-review/ZHO-201.kicad_pcb) | R01 | Editable imported board used for independent DRC and CAM. |
| [ZHO-201.kicad_pro](R01/validation/eda-review/ZHO-201.kicad_pro) | R01 | Minimal KiCad project descriptor for project-local symbol and rule resolution. |
| [ZHO-201.kicad_sch](R01/validation/eda-review/ZHO-201.kicad_sch) | R01 | Editable independent ERC review schematic. All 28 assigned contacts reconciled to source. |
| [ZHO.kicad_sym](R01/validation/eda-review/ZHO.kicad_sym) | R01 | Local review symbols used by the ERC copy. |
| [sym-lib-table](R01/validation/eda-review/sym-lib-table) | R01 | Local KiCad symbol library mapping for the review project. |

## R02-optics

| File | Revision | Purpose and verification |
|---|---|---|
| [README.md](R02-optics/README.md) | R02 | Reference measurements, vendor provenance, screening calculation and reproducible R02 checks. |
| [ZHO-102-drawing-R02.svg](R02-optics/ZHO-102-drawing-R02.svg) | R02 | Corrected faceplate projections and hole schedule. Visually checked against the STEP study. |
| [ZHO-102-faceplate-R02.step](R02-optics/ZHO-102-faceplate-R02.step) | R02 | Revised plate. B-rep and volume change checked after readback. |
| [ZHO-102-marking-R02.svg](R02-optics/ZHO-102-marking-R02.svg) | R02 | Full-size revised panel artwork. Visually checked. Switch orientation awaits continuity test. |
| [ZHO-110-integrated-R02.step](R02-optics/ZHO-110-integrated-R02.step) | R02 | 21 named occurrences with Seeed and Pololu references. Reopened, B-rep and pairwise overlaps checked. |
| [ZHO-110-product-views-R02.png](R02-optics/ZHO-110-product-views-R02.png) | R02 | Four illustrative product renders based on the assembly and faceplate artwork. Appearance study. |
| [ZHO-110-review-R02.png](R02-optics/ZHO-110-review-R02.png) | R02 | Two raster projections of the actual integrated STEP mesh. Visually checked. |
| [ZHO-110-section-R02.svg](R02-optics/ZHO-110-section-R02.svg) | R02 | Section computed from the integrated STEP through the v24 optical axis. Visually checked. |
| [build_fusion_faceplate.py](R02-optics/build_fusion_faceplate.py) | R02 | Standalone parametric Fusion generator for revised plate. Syntax checked. Native R02 execution pending. |
| [build_optical_revision.py](R02-optics/build_optical_revision.py) | R02 | Executed editable OCP assembly and faceplate generator. Includes positive-volume interference audit. |

## R03 miniature feasibility

| File | Revision | Purpose and verification |
|---|---|---|
| [Study](R03-concept/README.md) | R03 | Geometric estimate and published component and USB specifications. |
| [Editable sketch](R03-concept/dual-receiver.svg) | R03 | Provisional dimensions and optical section. |
| [Sketch preview](R03-concept/dual-receiver.png) | R03 | Rendered from the SVG. |
