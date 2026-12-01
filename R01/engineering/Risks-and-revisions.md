# First-article risks and revision history

| Risk | Consequence | Present control | Closure evidence |
|---|---|---|---|
| Unknown input minimum after PPTC, contacts and diode | Resets or corrupted frames during coincident TX/capture | Dedicated source, scope points on carrier, 0.8 A module peak allowance | T06 at temperature extremes, recorded regulator/dropout limit; change reverse-block stage if necessary |
| Loose serviceable USB breakout or energized debug cable | Unentitled host current, backfeed or camera active with SW1 off | Dedicated captive PSU, only two harness conductors; internal service USB | Design mechanically retained coupler and strain relief, tamper-by-hand check, T04/T05 before service |
| PTC fault energy, reverse wiring or poor joint | Hot lead, brownout or damaged module | Rated protected PSU, F1 close to entry, insulated harness and series diode | Dummy load short, polarity and thermal test under current-limited lab procedure |
| Wrong camera or new module revision | Focus failure, shifted lens, different current/thermal envelope | Verify lot on receipt, include alternate architecture | Sample measurement, sensor ID and T01 before fixing enclosure dimensions |
| LED short/open, stalled software or press bounce | Missing capture indication or unexpected capture | Independent hardwired power indication, debounced local press, physical disconnect | T02–T04; add indicator current sensing if mandatory single-fault capture interlock is required |
| RF detuning, damaged coax, interference with nearby interfaces | Low throughput or intermittent connection | Polymer main housing and independent stand | Coax routing fit and lid-on/open T08/T09 comparative results |
| Stand tips/slips or wire strain reaches laptop port | Dropped article or damaged connector | Separate foot and remote power cable | 2 N pull and stability tests; add clamp, ballast or bolted bench fixture as needed |
| Thermal drift or tap stripping in POM-C | Misalignment or insecure closure | Provisional tolerances and room-temperature metrology | Coupon torque and 35°C soak, measured assembly tolerance stack |
| Module certificates or flash image copied | Unauthorized client or collector impersonation | Per-device identity, mutual TLS and receiver fingerprint allowlist | Negative identity tests, private provisioning, documented revocation and replacement procedure |
| Drawing/CAM drift after editing | Mismatched holes, BOM or boards manufactured | R01 archive, common board datum, checked review copies and inventory | Repeat checks and revision-tag new package before any fabrication authorization |

## Change record

| Revision | Material change | Reason / verification |
|---|---|---|
| R01 design baseline | Select independent fixture, fixed USB supply, modular XIAO and custom 2-layer carrier. Add switched rail, two indicators and local one-shot control. | Requirements and architecture review. Component verification remains conditional. |
| R01 routing iteration | Reroute the capture GPIO path and bottom ground return. | Initial independent geometric check detected four clearance issues. Recheck found zero issues with 0.470 mm minimum screened gap. |
| R01 integration / DFM iteration | Move axial D1 to board y = 31.3 mm. Enlarge and reposition silk reference markings. | KiCad DRC initially reported 30 silk violations. Intermediate rerun found two remaining. Final run found zero. |
| R01 verification iteration | Add explicit notes for unconnected module pads and externally fed rails. Create separate ERC review file with corresponding NC and power-source markers. | Final ERC netlist compared against source. Nine connected nets and 28 contacts agree. |
| R01 release record | Export native Fusion model, seven neutral STEP models including regenerated populated integration, CAM, drawings, build and test evidence. | Review package only. No supplier order, machining, deployment or physical validation. |
| R02 optical fit study | Replace Seeed and Pololu placeholders with supplier reference models in the integration STEP. Move sight bore to (−0.639, +7.009), enlarge to Ø20, move red lamp to (−12, +16). | The R01 aperture clipped the projected v24 barrel. The R02 section and interference checks were regenerated. Camera-lot confirmation and optical tests remain open. [Revision record](../../R02-optics/README.md) |
