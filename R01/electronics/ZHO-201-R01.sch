<?xml version='1.0' encoding='UTF-8'?>
<!DOCTYPE eagle SYSTEM "eagle.dtd">
<eagle version="9.6.2">
  <drawing>
    <settings>
      <setting alwaysvectorfont="no"/>
      <setting verticaltext="up"/>
    </settings>
    <grid distance="0.1" unitdist="inch" unit="inch" style="lines" multiple="1" display="no" altdistance=".01" altunitdist="inch" altunit="inch"/>
    <layers>
      <layer number="1" name="Top" color="4" fill="1" visible="yes" active="yes"/>
      <layer number="16" name="Bottom" color="1" fill="1" visible="yes" active="yes"/>
      <layer number="17" name="Pads" color="2" fill="1" visible="yes" active="yes"/>
      <layer number="18" name="Vias" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="19" name="Unrouted" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="20" name="Dimension" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="21" name="tPlace" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="22" name="bPlace" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="23" name="tOrigins" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="24" name="bOrigins" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="25" name="tNames" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="26" name="bNames" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="27" name="tValues" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="28" name="bValues" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="29" name="tStop" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="30" name="bStop" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="31" name="tCream" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="32" name="bCream" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="35" name="tGlue" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="36" name="bGlue" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="39" name="tKeepout" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="40" name="bKeepout" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="41" name="tRestrict" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="42" name="bRestrict" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="43" name="vRestrict" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="44" name="Drills" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="45" name="Holes" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="46" name="Milling" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="47" name="Measures" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="48" name="Document" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="49" name="Reference" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="51" name="tDocu" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="52" name="bDocu" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="91" name="Nets" color="2" fill="1" visible="yes" active="yes"/>
      <layer number="92" name="Busses" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="93" name="Pins" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="94" name="Symbols" color="4" fill="1" visible="yes" active="yes"/>
      <layer number="95" name="Names" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="96" name="Values" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="97" name="Info" color="7" fill="1" visible="yes" active="yes"/>
      <layer number="98" name="Guide" color="7" fill="1" visible="yes" active="yes"/>
    </layers>
    <schematic>
      <libraries>
        <library name="ZHO-200-R01">
          <packages>
            <package name="XIAO-2X7">
              <description>R01 preliminary land pattern; inspect against the selected ordering code and first article.</description>
              <pad name="D0" x="-7.62" y="7.62" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D1" x="-7.62" y="5.08" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D2" x="-7.62" y="2.54" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D3" x="-7.62" y="0.0" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D4" x="-7.62" y="-2.54" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D5" x="-7.62" y="-5.08" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D6" x="-7.62" y="-7.62" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="5V" x="7.62" y="7.62" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="GND" x="7.62" y="5.08" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="3V3" x="7.62" y="2.54" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D10" x="7.62" y="0.0" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D9" x="7.62" y="-2.54" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D8" x="7.62" y="-5.08" drill="1.05" diameter="1.85" shape="round"/>
              <pad name="D7" x="7.62" y="-7.62" drill="1.05" diameter="1.85" shape="round"/>
              <wire x1="-8.9" y1="-10.5" x2="8.9" y2="-10.5" width="0.15" layer="51"/>
              <wire x1="8.9" y1="-10.5" x2="8.9" y2="10.5" width="0.15" layer="51"/>
              <wire x1="8.9" y1="10.5" x2="-8.9" y2="10.5" width="0.15" layer="51"/>
              <wire x1="-8.9" y1="10.5" x2="-8.9" y2="-10.5" width="0.15" layer="51"/>
              <wire x1="-4" y1="10.5" x2="4" y2="10.5" width="0.25" layer="21"/>
              <text x="-6" y="-12.5" size="1.15" layer="25">&gt;NAME</text>
            </package>
            <package name="WIRE-2">
              <description>R01 preliminary land pattern; inspect against the selected ordering code and first article.</description>
              <pad name="1" x="0" y="0" drill="1.1" diameter="1.85" shape="round"/>
              <pad name="2" x="0" y="-2.54" drill="1.1" diameter="1.85" shape="round"/>
              <text x="-2" y="2.4" size="1.15" layer="25">&gt;NAME</text>
            </package>
            <package name="DO41-P10">
              <description>R01 preliminary land pattern; inspect against the selected ordering code and first article.</description>
              <pad name="A" x="0" y="0" drill="1.1" diameter="1.85" shape="round"/>
              <pad name="K" x="10.16" y="0" drill="1.1" diameter="1.85" shape="round"/>
              <wire x1="2.5" y1="-1.3" x2="7.7" y2="-1.3" width="0.18" layer="21"/>
              <wire x1="7.7" y1="-1.3" x2="7.7" y2="1.3" width="0.18" layer="21"/>
              <wire x1="7.7" y1="1.3" x2="2.5" y2="1.3" width="0.18" layer="21"/>
              <wire x1="2.5" y1="1.3" x2="2.5" y2="-1.3" width="0.18" layer="21"/>
              <wire x1="6.8" y1="-1.3" x2="6.8" y2="1.3" width="0.3" layer="21"/>
              <text x="-2" y="2.4" size="1.15" layer="25">&gt;NAME</text>
            </package>
            <package name="R0805">
              <description>R01 preliminary land pattern; inspect against the selected ordering code and first article.</description>
              <smd name="1" x="-0.95" y="0" dx="1.1" dy="1.3" layer="1"/>
              <smd name="2" x="0.95" y="0" dx="1.1" dy="1.3" layer="1"/>
              <text x="2.15" y="-0.5" size="1.15" layer="25">&gt;NAME</text>
            </package>
            <package name="C0805">
              <description>R01 preliminary land pattern; inspect against the selected ordering code and first article.</description>
              <smd name="1" x="-0.95" y="0" dx="1.1" dy="1.3" layer="1"/>
              <smd name="2" x="0.95" y="0" dx="1.1" dy="1.3" layer="1"/>
              <text x="2.15" y="-0.5" size="1.15" layer="25">&gt;NAME</text>
            </package>
            <package name="PPTC1812">
              <description>R01 preliminary land pattern; inspect against the selected ordering code and first article.</description>
              <smd name="1" x="-2.15" y="0" dx="2.2" dy="3.4" layer="1"/>
              <smd name="2" x="2.15" y="0" dx="2.2" dy="3.4" layer="1"/>
              <text x="-2" y="2.4" size="1.15" layer="25">&gt;NAME</text>
            </package>
          </packages>
          <symbols>
            <symbol name="XIAO-2X7">
              <wire x1="-10.16" y1="-10.16" x2="10.16" y2="-10.16" width="0.254" layer="94"/>
              <wire x1="10.16" y1="-10.16" x2="10.16" y2="10.16" width="0.254" layer="94"/>
              <wire x1="10.16" y1="10.16" x2="-10.16" y2="10.16" width="0.254" layer="94"/>
              <wire x1="-10.16" y1="10.16" x2="-10.16" y2="-10.16" width="0.254" layer="94"/>
              <pin name="D0" x="-12.7" y="7.62" visible="pin" length="short" direction="in" rot="R0"/>
              <pin name="D1" x="-12.7" y="5.08" visible="pin" length="short" direction="out" rot="R0"/>
              <pin name="D2" x="-12.7" y="2.54" visible="pin" length="short" direction="io" rot="R0"/>
              <pin name="D3" x="-12.7" y="0.0" visible="pin" length="short" direction="io" rot="R0"/>
              <pin name="D4" x="-12.7" y="-2.54" visible="pin" length="short" direction="io" rot="R0"/>
              <pin name="D5" x="-12.7" y="-5.08" visible="pin" length="short" direction="io" rot="R0"/>
              <pin name="D6" x="-12.7" y="-7.62" visible="pin" length="short" direction="io" rot="R0"/>
              <pin name="5V" x="12.7" y="7.62" visible="pin" length="short" direction="pwr" rot="R180"/>
              <pin name="GND" x="12.7" y="5.08" visible="pin" length="short" direction="pwr" rot="R180"/>
              <pin name="3V3" x="12.7" y="2.54" visible="pin" length="short" direction="out" rot="R180"/>
              <pin name="D10" x="12.7" y="0.0" visible="pin" length="short" direction="io" rot="R180"/>
              <pin name="D9" x="12.7" y="-2.54" visible="pin" length="short" direction="io" rot="R180"/>
              <pin name="D8" x="12.7" y="-5.08" visible="pin" length="short" direction="io" rot="R180"/>
              <pin name="D7" x="12.7" y="-7.62" visible="pin" length="short" direction="io" rot="R180"/>
              <text x="-3" y="12" size="1.55" layer="95">&gt;NAME</text>
              <text x="-3" y="-13" size="1.22" layer="96">&gt;VALUE</text>
            </symbol>
            <symbol name="WIRE-2">
              <wire x1="-3.81" y1="-3.81" x2="3.81" y2="-3.81" width="0.254" layer="94"/>
              <wire x1="3.81" y1="-3.81" x2="3.81" y2="3.81" width="0.254" layer="94"/>
              <wire x1="3.81" y1="3.81" x2="-3.81" y2="3.81" width="0.254" layer="94"/>
              <wire x1="-3.81" y1="3.81" x2="-3.81" y2="-3.81" width="0.254" layer="94"/>
              <pin name="1" x="-6.35" y="1.27" visible="pin" length="short" direction="pas" rot="R0"/>
              <pin name="2" x="-6.35" y="-1.27" visible="pin" length="short" direction="pas" rot="R0"/>
              <text x="-3" y="4.5" size="1.55" layer="95">&gt;NAME</text>
              <text x="-3" y="-5.9" size="1.22" layer="96">&gt;VALUE</text>
            </symbol>
            <symbol name="DO41-P10">
              <wire x1="-1.5" y1="-1.6" x2="-1.5" y2="1.6" width="0.24" layer="94"/>
              <wire x1="-1.5" y1="1.6" x2="1.5" y2="0" width="0.24" layer="94"/>
              <wire x1="1.5" y1="0" x2="-1.5" y2="-1.6" width="0.24" layer="94"/>
              <wire x1="1.5" y1="-1.6" x2="1.5" y2="1.6" width="0.24" layer="94"/>
              <wire x1="-2.54" y1="0" x2="-1.5" y2="0" width="0.24" layer="94"/>
              <wire x1="1.5" y1="0" x2="2.54" y2="0" width="0.24" layer="94"/>
              <pin name="A" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
              <pin name="K" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
              <text x="-3" y="4.5" size="1.55" layer="95">&gt;NAME</text>
              <text x="-3" y="-5.9" size="1.22" layer="96">&gt;VALUE</text>
            </symbol>
            <symbol name="R0805">
              <wire x1="-2.54" y1="-0.95" x2="2.54" y2="-0.95" width="0.254" layer="94"/>
              <wire x1="2.54" y1="-0.95" x2="2.54" y2="0.95" width="0.254" layer="94"/>
              <wire x1="2.54" y1="0.95" x2="-2.54" y2="0.95" width="0.254" layer="94"/>
              <wire x1="-2.54" y1="0.95" x2="-2.54" y2="-0.95" width="0.254" layer="94"/>
              <pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
              <pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
              <text x="-3" y="4.5" size="1.55" layer="95">&gt;NAME</text>
              <text x="-3" y="-5.9" size="1.22" layer="96">&gt;VALUE</text>
            </symbol>
            <symbol name="C0805">
              <wire x1="-0.5" y1="-1.5" x2="-0.5" y2="1.5" width="0.3" layer="94"/>
              <wire x1="0.5" y1="-1.5" x2="0.5" y2="1.5" width="0.3" layer="94"/>
              <wire x1="-2.54" y1="0" x2="-0.5" y2="0" width="0.1524" layer="94"/>
              <wire x1="0.5" y1="0" x2="2.54" y2="0" width="0.1524" layer="94"/>
              <pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
              <pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
              <text x="-3" y="4.5" size="1.55" layer="95">&gt;NAME</text>
              <text x="-3" y="-5.9" size="1.22" layer="96">&gt;VALUE</text>
            </symbol>
            <symbol name="PPTC1812">
              <wire x1="-2.54" y1="-0.95" x2="2.54" y2="-0.95" width="0.254" layer="94"/>
              <wire x1="2.54" y1="-0.95" x2="2.54" y2="0.95" width="0.254" layer="94"/>
              <wire x1="2.54" y1="0.95" x2="-2.54" y2="0.95" width="0.254" layer="94"/>
              <wire x1="-2.54" y1="0.95" x2="-2.54" y2="-0.95" width="0.254" layer="94"/>
              <pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
              <pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
              <text x="-3" y="4.5" size="1.55" layer="95">&gt;NAME</text>
              <text x="-3" y="-5.9" size="1.22" layer="96">&gt;VALUE</text>
            </symbol>
          </symbols>
          <devicesets>
            <deviceset name="XIAO-2X7" prefix="U" uservalue="yes">
              <gates>
                <gate name="G$1" symbol="XIAO-2X7" x="0" y="0"/>
              </gates>
              <devices>
                <device name="" package="XIAO-2X7">
                  <connects>
                    <connect gate="G$1" pin="D0" pad="D0"/>
                    <connect gate="G$1" pin="D1" pad="D1"/>
                    <connect gate="G$1" pin="D2" pad="D2"/>
                    <connect gate="G$1" pin="D3" pad="D3"/>
                    <connect gate="G$1" pin="D4" pad="D4"/>
                    <connect gate="G$1" pin="D5" pad="D5"/>
                    <connect gate="G$1" pin="D6" pad="D6"/>
                    <connect gate="G$1" pin="5V" pad="5V"/>
                    <connect gate="G$1" pin="GND" pad="GND"/>
                    <connect gate="G$1" pin="3V3" pad="3V3"/>
                    <connect gate="G$1" pin="D10" pad="D10"/>
                    <connect gate="G$1" pin="D9" pad="D9"/>
                    <connect gate="G$1" pin="D8" pad="D8"/>
                    <connect gate="G$1" pin="D7" pad="D7"/>
                  </connects>
                  <technologies>
                    <technology name=""/>
                  </technologies>
                </device>
              </devices>
            </deviceset>
            <deviceset name="WIRE-2" prefix="X" uservalue="yes">
              <gates>
                <gate name="G$1" symbol="WIRE-2" x="0" y="0"/>
              </gates>
              <devices>
                <device name="" package="WIRE-2">
                  <connects>
                    <connect gate="G$1" pin="1" pad="1"/>
                    <connect gate="G$1" pin="2" pad="2"/>
                  </connects>
                  <technologies>
                    <technology name=""/>
                  </technologies>
                </device>
              </devices>
            </deviceset>
            <deviceset name="DO41-P10" prefix="X" uservalue="yes">
              <gates>
                <gate name="G$1" symbol="DO41-P10" x="0" y="0"/>
              </gates>
              <devices>
                <device name="" package="DO41-P10">
                  <connects>
                    <connect gate="G$1" pin="A" pad="A"/>
                    <connect gate="G$1" pin="K" pad="K"/>
                  </connects>
                  <technologies>
                    <technology name=""/>
                  </technologies>
                </device>
              </devices>
            </deviceset>
            <deviceset name="R0805" prefix="X" uservalue="yes">
              <gates>
                <gate name="G$1" symbol="R0805" x="0" y="0"/>
              </gates>
              <devices>
                <device name="" package="R0805">
                  <connects>
                    <connect gate="G$1" pin="1" pad="1"/>
                    <connect gate="G$1" pin="2" pad="2"/>
                  </connects>
                  <technologies>
                    <technology name=""/>
                  </technologies>
                </device>
              </devices>
            </deviceset>
            <deviceset name="C0805" prefix="X" uservalue="yes">
              <gates>
                <gate name="G$1" symbol="C0805" x="0" y="0"/>
              </gates>
              <devices>
                <device name="" package="C0805">
                  <connects>
                    <connect gate="G$1" pin="1" pad="1"/>
                    <connect gate="G$1" pin="2" pad="2"/>
                  </connects>
                  <technologies>
                    <technology name=""/>
                  </technologies>
                </device>
              </devices>
            </deviceset>
            <deviceset name="PPTC1812" prefix="X" uservalue="yes">
              <gates>
                <gate name="G$1" symbol="PPTC1812" x="0" y="0"/>
              </gates>
              <devices>
                <device name="" package="PPTC1812">
                  <connects>
                    <connect gate="G$1" pin="1" pad="1"/>
                    <connect gate="G$1" pin="2" pad="2"/>
                  </connects>
                  <technologies>
                    <technology name=""/>
                  </technologies>
                </device>
              </devices>
            </deviceset>
          </devicesets>
        </library>
      </libraries>
      <attributes/>
      <variantdefs/>
      <classes>
        <class number="0" name="default" width="0" drill="0"/>
      </classes>
      <parts>
        <part name="J1" library="ZHO-200-R01" deviceset="WIRE-2" device="" value="SUPPLY + / GND"/>
        <part name="F1" library="ZHO-200-R01" deviceset="PPTC1812" device="" value="1812L110/16"/>
        <part name="J2" library="ZHO-200-R01" deviceset="WIRE-2" device="" value="SW1 COM / ON"/>
        <part name="D1" library="ZHO-200-R01" deviceset="DO41-P10" device="" value="1N5817"/>
        <part name="U1" library="ZHO-200-R01" deviceset="XIAO-2X7" device="" value="XIAO S3 SENSE"/>
        <part name="J3" library="ZHO-200-R01" deviceset="WIRE-2" device="" value="SW2 ARM / GND"/>
        <part name="R1" library="ZHO-200-R01" deviceset="R0805" device="" value="680R"/>
        <part name="J4" library="ZHO-200-R01" deviceset="WIRE-2" device="" value="LED1 A / K"/>
        <part name="R2" library="ZHO-200-R01" deviceset="R0805" device="" value="330R"/>
        <part name="J5" library="ZHO-200-R01" deviceset="WIRE-2" device="" value="LED2 A / K"/>
        <part name="C1" library="ZHO-200-R01" deviceset="C0805" device="" value="10u 10V X7R"/>
        <part name="C2" library="ZHO-200-R01" deviceset="C0805" device="" value="100n 16V X7R"/>
        <part name="R3" library="ZHO-200-R01" deviceset="R0805" device="" value="4k7 BLEED"/>
      </parts>
      <sheets>
        <sheet>
          <plain>
            <text x="5" y="135" size="2.0" layer="97">ZHO-201  /  USB CAMERA CARRIER     R01</text>
            <text x="5" y="125" size="2.0" layer="97">POWER ENTRY AND PHYSICAL DISCONNECT</text>
            <text x="5" y="86" size="2.0" layer="97">CAMERA MODULE</text>
            <text x="105" y="85" size="2.0" layer="97">LOCAL ARM</text>
            <text x="163" y="85" size="2.0" layer="97">DECOUPLING AND DISCHARGE</text>
            <text x="53" y="38" size="2.0" layer="97">PANEL INDICATORS</text>
            <text x="5" y="-4" size="1.6" layer="97">J1 receives only VBUS and GND from the captive USB supply. SW1 opens module power.</text>
            <text x="5" y="-8" size="1.6" layer="97">J3 uses D0 internal pull-up. D6/TX and D7/RX on the module header are service points. No external VCC.</text>
            <text x="5" y="-12" size="1.6" layer="97">LED1 yellow = powered. LED2 red = capturing. A is anode. K is cathode. Verify harness polarity.</text>
            <text x="5" y="-16" size="1.6" layer="97">U1 3V3 and D2-D10 have no carrier nets. J1 supplies GND; MOD_VIN is externally powered through F1, SW1 and D1.</text>
          </plain>
          <instances>
            <instance part="J1" gate="G$1" x="20.32" y="111.76"/>
            <instance part="F1" gate="G$1" x="76.2" y="111.76"/>
            <instance part="J2" gate="G$1" x="132.08" y="111.76"/>
            <instance part="D1" gate="G$1" x="187.96" y="111.76"/>
            <instance part="U1" gate="G$1" x="45.72" y="63.5"/>
            <instance part="J3" gate="G$1" x="132.08" y="60.96"/>
            <instance part="R1" gate="G$1" x="76.2" y="25.4"/>
            <instance part="J4" gate="G$1" x="132.08" y="25.4"/>
            <instance part="R2" gate="G$1" x="76.2" y="10.16"/>
            <instance part="J5" gate="G$1" x="132.08" y="10.16"/>
            <instance part="C1" gate="G$1" x="187.96" y="68.58"/>
            <instance part="C2" gate="G$1" x="187.96" y="53.34"/>
            <instance part="R3" gate="G$1" x="187.96" y="38.1"/>
          </instances>
          <busses/>
          <nets>
            <net name="VBUS_IN" class="0">
              <segment>
                <pinref part="J1" gate="G$1" pin="1"/>
                <wire x1="13.97" y1="113.03" x2="6.35" y2="113.03" width="0.1524" layer="91"/>
                <label x="6.35" y="113.03" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="F1" gate="G$1" pin="1"/>
                <wire x1="71.12" y1="111.76" x2="63.5" y2="111.76" width="0.1524" layer="91"/>
                <label x="63.5" y="111.76" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
            <net name="GND" class="0">
              <segment>
                <pinref part="J1" gate="G$1" pin="2"/>
                <wire x1="13.97" y1="110.49" x2="6.35" y2="110.49" width="0.1524" layer="91"/>
                <label x="6.35" y="110.49" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="U1" gate="G$1" pin="GND"/>
                <wire x1="58.42" y1="68.58" x2="66.04" y2="68.58" width="0.1524" layer="91"/>
                <label x="66.04" y="68.58" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="J3" gate="G$1" pin="2"/>
                <wire x1="125.73" y1="59.69" x2="118.11" y2="59.69" width="0.1524" layer="91"/>
                <label x="118.11" y="59.69" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="J4" gate="G$1" pin="2"/>
                <wire x1="125.73" y1="24.13" x2="118.11" y2="24.13" width="0.1524" layer="91"/>
                <label x="118.11" y="24.13" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="J5" gate="G$1" pin="2"/>
                <wire x1="125.73" y1="8.89" x2="118.11" y2="8.89" width="0.1524" layer="91"/>
                <label x="118.11" y="8.89" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="C1" gate="G$1" pin="2"/>
                <wire x1="193.04" y1="68.58" x2="200.66" y2="68.58" width="0.1524" layer="91"/>
                <label x="200.66" y="68.58" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="C2" gate="G$1" pin="2"/>
                <wire x1="193.04" y1="53.34" x2="200.66" y2="53.34" width="0.1524" layer="91"/>
                <label x="200.66" y="53.34" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="R3" gate="G$1" pin="2"/>
                <wire x1="193.04" y1="38.1" x2="200.66" y2="38.1" width="0.1524" layer="91"/>
                <label x="200.66" y="38.1" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
            <net name="VBUS_FUSED" class="0">
              <segment>
                <pinref part="F1" gate="G$1" pin="2"/>
                <wire x1="81.28" y1="111.76" x2="88.9" y2="111.76" width="0.1524" layer="91"/>
                <label x="88.9" y="111.76" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="J2" gate="G$1" pin="1"/>
                <wire x1="125.73" y1="113.03" x2="118.11" y2="113.03" width="0.1524" layer="91"/>
                <label x="118.11" y="113.03" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
            <net name="VBUS_ON" class="0">
              <segment>
                <pinref part="J2" gate="G$1" pin="2"/>
                <wire x1="125.73" y1="110.49" x2="118.11" y2="110.49" width="0.1524" layer="91"/>
                <label x="118.11" y="110.49" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="D1" gate="G$1" pin="A"/>
                <wire x1="182.88" y1="111.76" x2="175.26" y2="111.76" width="0.1524" layer="91"/>
                <label x="175.26" y="111.76" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
            <net name="MOD_VIN" class="0">
              <segment>
                <pinref part="D1" gate="G$1" pin="K"/>
                <wire x1="193.04" y1="111.76" x2="200.66" y2="111.76" width="0.1524" layer="91"/>
                <label x="200.66" y="111.76" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="U1" gate="G$1" pin="5V"/>
                <wire x1="58.42" y1="71.12" x2="66.04" y2="71.12" width="0.1524" layer="91"/>
                <label x="66.04" y="71.12" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="R1" gate="G$1" pin="1"/>
                <wire x1="71.12" y1="25.4" x2="63.5" y2="25.4" width="0.1524" layer="91"/>
                <label x="63.5" y="25.4" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="C1" gate="G$1" pin="1"/>
                <wire x1="182.88" y1="68.58" x2="175.26" y2="68.58" width="0.1524" layer="91"/>
                <label x="175.26" y="68.58" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="C2" gate="G$1" pin="1"/>
                <wire x1="182.88" y1="53.34" x2="175.26" y2="53.34" width="0.1524" layer="91"/>
                <label x="175.26" y="53.34" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="R3" gate="G$1" pin="1"/>
                <wire x1="182.88" y1="38.1" x2="175.26" y2="38.1" width="0.1524" layer="91"/>
                <label x="175.26" y="38.1" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
            <net name="ARM_N" class="0">
              <segment>
                <pinref part="U1" gate="G$1" pin="D0"/>
                <wire x1="33.02" y1="71.12" x2="25.4" y2="71.12" width="0.1524" layer="91"/>
                <label x="25.4" y="71.12" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="J3" gate="G$1" pin="1"/>
                <wire x1="125.73" y1="62.23" x2="118.11" y2="62.23" width="0.1524" layer="91"/>
                <label x="118.11" y="62.23" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
            <net name="CAP_ACTIVE" class="0">
              <segment>
                <pinref part="U1" gate="G$1" pin="D1"/>
                <wire x1="33.02" y1="68.58" x2="25.4" y2="68.58" width="0.1524" layer="91"/>
                <label x="25.4" y="68.58" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="R2" gate="G$1" pin="2"/>
                <wire x1="81.28" y1="10.16" x2="88.9" y2="10.16" width="0.1524" layer="91"/>
                <label x="88.9" y="10.16" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
            <net name="PWR_ANODE" class="0">
              <segment>
                <pinref part="R1" gate="G$1" pin="2"/>
                <wire x1="81.28" y1="25.4" x2="88.9" y2="25.4" width="0.1524" layer="91"/>
                <label x="88.9" y="25.4" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="J4" gate="G$1" pin="1"/>
                <wire x1="125.73" y1="26.67" x2="118.11" y2="26.67" width="0.1524" layer="91"/>
                <label x="118.11" y="26.67" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
            <net name="CAP_ANODE" class="0">
              <segment>
                <pinref part="R2" gate="G$1" pin="1"/>
                <wire x1="71.12" y1="10.16" x2="63.5" y2="10.16" width="0.1524" layer="91"/>
                <label x="63.5" y="10.16" size="1.0" layer="95" rot="R0"/>
              </segment>
              <segment>
                <pinref part="J5" gate="G$1" pin="1"/>
                <wire x1="125.73" y1="11.43" x2="118.11" y2="11.43" width="0.1524" layer="91"/>
                <label x="118.11" y="11.43" size="1.0" layer="95" rot="R0"/>
              </segment>
            </net>
          </nets>
        </sheet>
      </sheets>
    </schematic>
  </drawing>
</eagle>
