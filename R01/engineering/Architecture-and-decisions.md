# ZHO-100 · Architecture and feasibility · R01

The intended experiment is a single authorized operator viewing a synthetic test display on a private lab network. The first article should answer whether off-axis image quality and rail stability are adequate at VGA before a smaller carrier is justified. All acceptance thresholds below are proposed engineering targets unless a manufacturer or interface specification is cited.

## Functional architecture

```mermaid
flowchart LR
  PSU["Specified 5.1 V / 2.5 A captive Micro-B supply"] --> USB["Retained Micro-B coupler · VBUS and GND only"]
  USB --> F["J1 → F1 PPTC"]
  F --> SW["J2 · accessible SW1 series disconnect"]
  SW --> D["D1 Schottky → MOD_VIN · C1/C2 · R3 discharge"]
  D --> P["On-module power conversion"]
  D --> Y["R1 → J4 yellow POWER lamp"]
  P --> IMG["Visible lens and sensor · module daughterboard"]
  IMG -->|DVP / SCCB| MCU["XIAO ESP32S3 Sense · RAM-only JPEG"]
  A["J3 · local one-shot button"] -->|D0 / GPIO1| MCU
  MCU -->|D1 / GPIO2| R["R2 → J5 red CAPTURE lamp"]
  MCU --> RF["2.4 GHz station and kit antenna"]
  RF -->|Mutual TLS / single authorized collector| RX["Lab display-test receiver"]
```

The schematic diode designator D1 and the module's digital pin D1 are distinct. The former carries power. The latter drives R2. Board coordinates use the lower-left corner. The mechanical datum is at the centre of the carrier in XY, so subtract (27, 18) mm when transferring carrier coordinates into the assembly. The mainboard's USB edge faces +Y. The power entry outside the head has only two harness conductors. Leave the coupler's D+, D− and ID pads open. The module's USB-C service connector stays inside the housing.

## Architecture comparison

| Candidate | Complexity and time | Power and reliability | Availability and software | Manufacturing risk and budget | Decision |
|---|---|---|---|---|---|
| Seeed Sense stack on custom two-layer control/power carrier | Fastest separate tests of imaging and carrier. No high-speed camera routing on carrier | Smaller MCU load hypothesis. Regulators already on module. Connector, flex, firmware and peak load require validation | Commercial kit, esp32-camera supports candidate sensors. Vendor describes several kit revisions | Fourteen through pads, serviceable harness. Module height and optical axis depend on shipped stack. Medium unit cost, low NRE | Select for bench R01 with SKU and sensor identity inspection |
| Raspberry Pi Zero 2 W and Camera Module 3 | Fast imaging software, separate flex and thin OS image needed | Linux boot, storage and abrupt power-off require read-only filesystem and power-loss qualification. More heat expected | CSI-2 and libcamera/Picamera2. Camera has autofocus. Separate Zero-format flex needed | Larger PCB, enclosure and more mounting hardware. Camera alone starts at USD 25 | Reconsider if short-distance focus or image quality fails |
| ESP32-S3-WROOM-1-N16R8 plus discrete camera assembly | Design sensor rails, clocks, flex connector, pin mux and test fixtures. Longer bring-up | Can select regulator, isolate camera rails and bound thermal performance after design | ESP-IDF support. Vendor lists this module for mass production. Separate lens/sensor supply required | More RF/layout review, denser board, lower recurring silicon cost possible, higher first-article NRE | Reserve for size or repeat-build optimization |

The module kit provides MCU, PSRAM, camera subsystem, 2.4 GHz radio and an antenna. The 2026 series datasheet describes a fixed-focus OV5640 in current kits. The older SKU sheet identifies OV3660. Treat both sensor identity and the exact optical assembly as incoming-inspection items. Lens selection remains conditional on a target test. For a 180 mm target at 350 mm standoff the on-axis horizontal angle is about 28.8° from 2 atan(90/350). At 25° yaw, evaluate the far edge, distortion and focus individually. The test is for a defined region of interest, with resizing to VGA and no digital zoom. Readability of ordinary desktop text is outside the R01 acceptance target.

At 100 KiB per JPEG and one image every 2 s the application budget is 0.410 Mbit/s before protocol overhead. Measure JPEG byte counts and time to receipt. The single-shot policy allows one frame per fresh button press. Specify physical human-operated presses during validation if measuring throughput.

## USB and electrical feasibility

Use the Raspberry Pi 12.5 W captive Micro-B wall supply, in a regional mains variant approved by the lab. The manufacturer specifies a fixed 5.1 V, 2.5 A DC output with short-circuit and overcurrent protection. That rating applies to this dedicated source. It requires no USB host enumeration. Fit and retain its Micro-B connection in an insulated coupler, then feed the head via the two-wire harness. The connection between PSU and breakout is a service interface. **The retainer and strain relief still require mechanical design and pull testing.** An ordinary host port could physically fit the loose breakout before it is retained. Keep that assembly off host ports.

Default USB current, a higher Type-C current advertisement, BC1.2 detection and a PD contract are different source conditions. A future host-compatible design needs a source detector and hardware load gate that removes the load when entitlement falls. Passive CC termination alone cannot authorize the proposed peak. A dedicated fixed supply removes this dependency for the bench experiment. Bring-up uses a current-limited bench source first, with the actual cable and series elements included in the subsequent supply test.

The workbook uses provisional module-terminal current scenarios for disabled, powered idle, capture, startup and coincident TX peak. Board-input current already contains the module regulator's load. Its conversion loss is not added a second time. The 5.1 V nameplate is not the minimum voltage at the carrier. D1, F1, harness resistance and contacts reduce headroom. At the 0.8 A engineering peak, a 0.45 V diode allowance and 0.33 ohm series path leave roughly 4.39 V from a 5.10 V source, before source tolerance. The vendor calls the input a 5 V pin. The allowed minimum for the assembled kit and clean 3V3 rail during capture are unresolved. Scope both rails before approving this topology. If marginal, compare a reverse-blocking ideal-diode stage with the passive diode and repeat shutdown/backfeed tests. The 1.10 A PPTC hold rating at 23°C is temperature-dependent. It does not clamp instantaneous current at 1.10 A. Validate thermal recovery and the PSU's short-circuit behaviour.

External panel parts are wired to labeled J2–J5 solder pads. Connect only common and the ON throw of SW1. Leave its unused lug insulated. SW1 opens the module supply, MCU and radio simultaneously. No battery, USB service cable or powered UART is permitted in normal operation. Onboard button services require opening the enclosure. Fit R3 across the module supply to discharge capacitance. Its RC estimate cannot establish shutdown latency because actual module capacitance, leakage and reset behaviour are unknown. The hardwired yellow lamp indicates available module power even if firmware stalls. Firmware turns the red lamp on before camera initialization and holds it on through sensor deinit and frame disposal. Verify LED failures by inspection before bench runs. R01 has no LED continuity interlock.

## Alternatives and evidence

| Item | Alternatives considered | R01 rationale / uncertainty |
|---|---|---|
| Imaging | Fixed-focus kit optic, separate autofocus Pi camera, separately sourced DVP sensor/lens | Kit minimizes integration effort. Require exact sensor ID, FOV and focus measurements before setting lens bore and working distance. |
| Regulation | Kit regulator, external 3.3 V buck, linear regulator from 5 V | Start with supported 5 V input path. An external 3V3 source needs a backfeed and rail-sequencing analysis. At 0.5 A the illustrative linear loss from 5 to 3.3 V is 0.85 W. |
| Carrier laminate | Standard two-layer FR-4, four-layer FR-4, aluminium-core substrate | Only low-speed power/control routes leave the module. Two-layer 1 oz FR-4, 1.6 mm nominal is an RFQ assumption. Four layers add a return plane if EMI tests demand it. Metal core complicates isolation and RF integration. |
| RF | Kit flex antenna, separate radio module, embedded PCB antenna | Route kit coax through a dedicated nonmetallic keep-out. Verify cable reach and return loss or comparative link quality with lid installed. |
| CNC housing | Natural POM-C, 6061-T6 aluminium, polycarbonate | POM-C machines well, electrically insulates and avoids a continuous metal shield. Its low thermal conductivity motivates a soak test. Aluminium provides stiffness, threads and heat spreading but needs a deliberate RF window. PC resists impact but workholding stress and heat affect finish. |
| Fabrication | General two-layer service, local prototype shop, in-house mill | Use JLCPCB capabilities as a comparison baseline. No supplier chosen. Compare actual slot, NPTH, stack and mask allowances and request a quote before release. |

## Decision and assumption register

| ID | Basis | Decision or assumption | Close or revise when |
|---|---|---|---|
| D01 | User requirement | Visible bench instrument, labeled aperture and two indicators | Operator inspection and target test |
| D02 | Architecture comparison | Own carrier + purchased module and factory RF chain | Reopen if rail, focus or thermal tests fail |
| D03 | Source specification | Captive 5.1 V supply and mechanically independent stand | Validate retention and measured source behaviour |
| D04 | Failure analysis | Physical series-power disconnect plus fresh one-shot activation on each run | Brownout, reconnect and disable tests |
| D05 | RF and CNC feasibility | Machined POM-C body and faceplate. Stand may use aluminium away from antenna | Quote, thermal and RF measurements |
| A01 | Assumption | 15–35°C ambient, 300–500 mm standoff, 15–35° yaw | Confirm test station and target |
| A02 | Estimate | 3 mm carrier-to-module gap, 15 mm nominal module stack and centred lens | Measure actual headers, sensor revision and lens offset |
| A03 | Estimate | Coil/cable and panel-control rear envelopes fit | Inspect selected button, toggle lugs, LEDs, antenna and wire bends |
| A04 | Assumption | Proposed ±0.10 mm machined linear tolerance achievable | Written DFM and material-specific quote |
| A05 | Estimate | Workbook peak, source voltage at J1 and series resistance | Differential probing during startup/TX in both cable orientations where relevant |
| A06 | Estimate | Budget excludes labour, tax, shipping and test equipment | Dated quotes for the chosen region and quantities |
| A07 | Assumption | A 22 mm adjacent-port pitch represents a convenient test setting | Caliper measurements of the intended reference device; gauge is hidden from assembled view |

## Primary references

**A02 update in R02.** Seeed's v24 STEP places the barrel at X −0.639, Y +7.009 mm relative to the installed header centre. The [optical revision](../../R02-optics/README.md) replaces the centred-lens assumption for that model. Header lift and the delivered camera lot still require measurement.

- Module variants, pin maps, camera revisions, power observations and manufacturer CAD links. [Seeed product documentation](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) · [series datasheet, figures 7-1/7-2](https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf) · [older SKU sheet](https://files.seeedstudio.com/Bazaar/product_pdf/113991115.pdf) · [camera usage](https://wiki.seeedstudio.com/xiao_esp32s3_camera_usage/)
- Alternative modular processor and optics. [Raspberry Pi Zero 2 W](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/) · [Camera Module 3](https://www.raspberrypi.com/products/camera-module-3/) · [Espressif module datasheet](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf)
- Fixed supply, connector, source current and protection. [Raspberry Pi power supply](https://www.raspberrypi.com/products/micro-usb-power-supply/) · [Pololu 2586](https://www.pololu.com/product/2586) · [USB-IF Type-C source/sink current behaviour, §2.3.4](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019_0.pdf) · [Littelfuse 1812L](https://www.littelfuse.com/assetdocs/resettable-ptcs-1812l-datasheet?assetguid=ca5c80cb-504e-4a8a-8e74-0107520a1717) · [Vishay 1N5817](https://www.vishay.com/docs/88525/1n5817.pdf)
- Materials and PCB capability baseline. [Ensinger TECAFORM AH natural](https://www.ensingerplastics.com/en-gb/shapes/acetal-tecaform-ah-natural) · [JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities/)
