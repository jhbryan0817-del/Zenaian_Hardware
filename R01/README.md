# Zenaian laboratory observation head · R01

An independently supported USB-powered camera for single-shot observation of an authorized test display. The 80 × 56 × 32 mm head contains an editable 54 × 36 mm carrier design for the XIAO ESP32S3 Sense. A front-panel switch physically opens the imaging system's power circuit. A local pushbutton authorizes each image.

**Engineering review only. Fabrication release is open.** The captured sensor revision, module input-voltage margin, control geometry, optical alignment, captive USB coupler, thermal performance and physical disable tests require closure. The prototype cost allowance is USD 176–586 for one article.

## Start here

The R01 mechanical files preserve the original centred-aperture assumption. For the Seeed v24 reference geometry, use the [R02 optical revision, assembly and faceplate](../R02-optics/README.md).

- Open [the native Fusion assembly](mechanical/ZHO-100-R01.f3d) using **File → Open → Open from my computer**. Expand the individual components or edit user parameters. The hidden port-spacing gauge is a separate reference occurrence. The STEP assembly omits this hidden gauge.
- Inspect the [assembled and exploded views](mechanical/ZHO-100-assembly-R01.svg) and the [optical section](mechanical/ZHO-100-section-R01.svg).
- Review the [architecture and decisions](engineering/Architecture-and-decisions.md) and [requirements, power model and cost workbook](engineering/ZHO-registers-R01.xlsx).
- Edit the [schematic](electronics/ZHO-201-R01.sch), [board](electronics/ZHO-201-R01.brd) and [library](electronics/ZHO-200-R01.lbr). They are Autodesk EAGLE XML interchange assets for Fusion Electronics. Create a Fusion Electronics design and reference both matching files when the Fusion hub is available.
- The [Arduino sketch](firmware/ObservationHead/ObservationHead.ino) ships with empty provisioning fields. Do not commit private keys, SSIDs or lab infrastructure credentials.

## Verification and handoff

- The [file inventory](../Inventory.md) lists each artifact, revision and verification state. The [acceptance and test record](validation/Acceptance-and-tests.md) documents executed checks and physical tests still required.
- The [populated integration STEP](mechanical/ZHO-110-integration-R01.step) includes the routed carrier's drilled substrate, header and component envelopes. The [native Fusion assembly](mechanical/ZHO-100-R01.f3d) contains the earlier substrate placement reference. The [3D generation script](electronics/build_3d_review.py) reads both design sources.
- [KiCad ERC and DRC review files](validation/eda-review/) and [CAM exports](electronics/review-CAM/) are available for independent review. The final verification copy passed ERC and DRC. Fusion's own checks and the actual supplier's release profile remain open.
- The [CNC and assembly instructions](mechanical/Assembly-and-CNC.md), [component selection matrix](engineering/Component-selection.md) and [risk and revision log](engineering/Risks-and-revisions.md) identify the dimensions, ratings and source assumptions that need confirmation.
- Follow [firmware and receiver bring-up](firmware/Bring-up.md) to build, provision and bench-test the single-shot camera. The [synthetic optical target](validation/synthetic-target-R01.svg) includes a 50 mm on-screen calibration bar.

Fusion reported a hub outage during project creation. The local F3D is the authoritative native mechanical file. When online, the [Fusion restoration script](mechanical/restore_fusion_project.py) can create the four cloud folders and save the assembly. This recovery script has not been executed online. To run a standalone script in Fusion, use **Utilities → Scripts and Add-Ins**, create a Python script and replace its entry-point source with the supplied file. Then use **New Electronics Design → Reference a schematic document / Reference a PCB document** for the matching pair. Read [Autodesk's Electronics project instructions](https://help.autodesk.com/view/fusion360/ENU/?contextId=ECD-START) for the linked-document workflow.

No hardware was purchased or fabricated.
