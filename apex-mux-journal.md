# Apex MUX 

A Blackmagic Design DaVinci Resolve Speed Editor with Slide Potentiometers, designed for budget video editors

# 2026-08-14: Fabrication Package and Final Checks

**Total time spent: 2 hours**

For the final session I generated the fabrication package with front/back copper, solder mask, silkscreen, paste, edge cuts, plated drill and non-plated drill files. I also exported the BOM, component positions, designators and IPC netlist so the project has the normal manufacturing handoff files.

I ran fresh ERC and DRC checks, instead of calling the board finished only because the traces looked complete. KiCad reported 0 unconnected PCB pads but it also listed local items around SW35 (mask clearance and a dangling no-net track), plus a footprint-library mismatch warning on SW8. The schematic check also flagged unused/no-connect pins and a few off-grid wire endpoints. I kept these as a proper final review list, the fabrication ZIP should be treated as a preview package until those items are cleared.

Fabrication-style board export used for checking the copper and outline:

Apex Mux board fabrication export

And yea, this project ended up having a lot more small checks than I expected... but seeing the full control surface routed and rendered made it worth it !!!

![Uploading image.png...]()

# 2026-07-20: Pure Cadding

**Total time spent: 8 hours 25 minutes**

I designed the keeb on Onshape.com, and was pretty new but anyways.... its done !!

Final Design
![image.png](https://cdn.hackclub.com/019f7fdb-a5ab-7ac0-b468-b53e648e6806/image.png)

PCB
![image.png](https://cdn.hackclub.com/019f7fdc-211b-7e59-9af2-c8b22781bcc0/image.png)

Main body
![image.png](https://cdn.hackclub.com/019f7fdc-eba6-7ced-a785-98eb743d823d/image.png)

Plate / Top Cover
![image.png](https://cdn.hackclub.com/019f7fdd-7fef-7d1b-8b8e-52feb9ca69e3/image.png)

Onshape Link:https://cad.onshape.com/documents/44a69a40acb0e650c22a62f3/w/2481ffdb6423d7d406302ac1/e/cd8d07efb7cdc3b210952147?renderMode=0&uiState=6a5e2c7f2ec24abcf6781101

*this includes the time from beginning till the end, + time taken for changing based on friends opinions.... 

# 2026-07-18: Designed the PCB layout

**Total time spent: 5 hours 24 minutes**

I spent alot time just trying to match the Davinci Layout but doing it manually placing each button to its slot was pain-taking and time consuming task and it ended bad.. real bad...

After asking for help, DM more like spamming peoples DM, I got some advice on trying to map the layout on keyboard layout editor and then autoplace using the json, tho u need to setup some package in KiCAD for auto placing based on your JSON....

A bit of polishing and filling the panel with ground pour... and mapping its rounded corners, I completed the PCB designing ran some DRCs a couple of times, fixing most of the errors.

And I ended up with this beauty, hope this works.... can't to build this Editors only Keyboard !

### PCB
![Screenshot 2026-07-16 172435.png](https://cdn.hackclub.com/019f760d-d7dc-7372-9dab-bb679ff7fa65/Screenshot%202026-07-16%20172435.png)

### 3D
![image.png](https://cdn.hackclub.com/019f7610-ca99-7cad-8a47-36adf7e05e39/image.png)

# 2026-07-17: Drawing Schematic Diagram

**Total time spent: 4 hours 25minutes**

After setting my project folder with all the required sub folders, I started downloading all the required Libraries and footprints.

And after spending about 3 hours, I completed drawing the schematics with the x amount of MX buttons, 3x Slide Potentiometers and a single Potentiometer!
![Screenshot 2026-07-16 172459.png](https://cdn.hackclub.com/019f6fbe-98d8-7663-9e64-ebef398efe5d/Screenshot%202026-07-16%20172459.png)

Also spend another hours, making the schematic loook more presentable and easier to understand.

After a thorough inspection and DRC, The drawing was ready for Routing 

# 2026-07-16: What I did ?

**Total time spent: 35 Minutes**

# What I did ?
<p> I spent about 15 minutes or so on pondering about my project, I wanted to build something that is already on the market but way cheaper... Well I'm an amateur photographer and video editor, so i wanted something that can help me decrease my cooking time for editing, an I found this Blackmagic Design DaVinci Resolve Speed Editor ridiculously priced at Rs43,000 that's $450, so now that I found the project to be designed and build. I started research on it, from appropriate MCU, Slide Potentiometer, RGB leds, Rotary Encoder for controlling timeline and color grading, and the list goes on..... </P>

![image.png](https://cdn.hackclub.com/019f147a-f641-7572-a30a-b8ac0a1fda20/image.png)

## Tools I decided to go with:
- PCB: KiCAD
- CAD: Onshape
- Canva: for Marketing & posters
- Store: Robu.in

