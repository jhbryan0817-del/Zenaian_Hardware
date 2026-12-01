# Zenaian laboratory observation head

**Current form-factor study:** [Two adjacent USB receiver bodies, one power plug and one mechanical dock](R03-concept/README.md). The freestanding R01/R02 design below is the earlier baseline.

A visible, USB-powered instrument for single-shot observation of an authorized test display. A fresh button press initiates acquisition. The device sends the resulting VGA JPEG over Wi-Fi to an authenticated lab receiver. A front-panel switch disconnects power to the processor and camera. The stand carries the mechanical load independently of the display and its USB ports.

**Engineering review · 1 December 2026.** R01 contains the native parametric Fusion baseline, custom carrier, editable engineering workbook, embedded software and validation records. R02 corrects the faceplate for the optical offset in Seeed's v24 reference model. Fabrication release remains open.

![R02 assembled observation head and exposed carrier, from STEP geometry](R02-optics/ZHO-110-review-R02.png)

| Start with | What it contains |
|---|---|
| [Four exterior views](R02-optics/ZHO-110-product-views-R02.png) | Photo-style concept renders of the front panel, both sides and rear mounting bracket. The enclosure finish, switch and fasteners are illustrative. |
| [R02 assembly and optical revision](R02-optics/README.md) | Latest integrated STEP with two manufacturer models, revised faceplate, drawings and measured reference optical axis |
| [R01 native Fusion design](R01/mechanical/ZHO-100-R01.f3d) | 22 named parameters, editable feature history, housing, independent stand, component references and variable port-spacing gauge |
| [R01 engineering package](R01/README.md) | Schematic, PCB, library, review Gerbers and drills, drawings, firmware, receiver and CNC review |
| [Requirements, BOM, power and cost workbook](R01/engineering/ZHO-registers-R01.xlsx) | 18 proposed requirements, five power cases, 23 BOM lines, cost allowances and open procurement items |
| [Architecture and decisions](R01/engineering/Architecture-and-decisions.md) | System diagram, source comparison, assumptions and decision log |
| [Acceptance record](R01/validation/Acceptance-and-tests.md) | Executed digital tests, acceptance status, outstanding physical tests and next prototype iteration |
| [File inventory](Inventory.md) | Every delivered file, its revision, purpose and verification status |

## Release position

The independent board review passed ERC and DRC. The sketch compiled for the XIAO ESP32S3, and the lab receiver passed synthetic mutual-TLS and JPEG checks. No hardware measurements or image captures from a physical device have been made. Use the workbook's USD 176–586 estimate as a planning allowance for one prototype.

The 5.1 V design assumes a dedicated captive Micro-B supply. The estimated module rail at peak load is 4.38 V. Its acceptable minimum still needs confirmation. Before ordering fabrication, close the supply-retention design, camera lot and panel hardware, first-article mechanical fits and CNC supplier review. The R01 centred aperture is superseded for the v24 camera geometry.

Fusion created the native mechanical archive locally. Its hub reported an outage during project creation, and the local interface later timed out while opening the Electronics files. The repository preserves editable Autodesk EAGLE XML schematic, board and library files, independent KiCad check files and a reproducible populated STEP. Fusion-managed schematic/PCB/3D linking, Fusion-native ERC/DRC and supplier-specific manufacturing sign-off remain pending. The [restoration procedure](R01/README.md) records the exact handoff.
