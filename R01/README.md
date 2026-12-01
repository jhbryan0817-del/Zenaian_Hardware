# Zenaian laboratory observation head · R01

An independently supported USB-powered camera for single-shot observation of an authorized test display. The 80 × 56 × 32 mm head contains an editable 54 × 36 mm carrier design for the XIAO ESP32S3 Sense. A front-panel switch physically opens the imaging system's power circuit. A local pushbutton authorizes each image.

**Engineering review only. Fabrication release is open.** The captured sensor revision, module input-voltage margin, control geometry, optical alignment, captive USB coupler, thermal performance and physical disable tests require closure. The prototype cost allowance is USD 176–586 for one article.

## Start here

- Open [the native Fusion assembly](mechanical/ZHO-100-R01.f3d) using **File → Open → Open from my computer**. Expand the individual components or edit user parameters. The hidden port-spacing gauge is a separate reference occurrence. The STEP assembly omits this hidden gauge.
- Inspect the [assembled and exploded views](mechanical/ZHO-100-assembly-R01.svg) and the [optical section](mechanical/ZHO-100-section-R01.svg).
- Review the [architecture and decisions](engineering/Architecture-and-decisions.md) and [requirements, power model and cost workbook](engineering/ZHO-registers-R01.xlsx).
- Edit the [schematic](electronics/ZHO-201-R01.sch), [board](electronics/ZHO-201-R01.brd) and [library](electronics/ZHO-200-R01.lbr). They are Autodesk EAGLE XML interchange assets for Fusion Electronics. Create a Fusion Electronics design and reference both matching files when the Fusion hub is available.
- The [Arduino sketch](firmware/ObservationHead/ObservationHead.ino) ships with empty provisioning fields. Do not commit private keys, SSIDs or lab infrastructure credentials.

The engineering record and verification inventory identify the remaining native Fusion, supplier and first-article checks. No hardware was purchased or fabricated.
