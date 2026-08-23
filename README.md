# Apex MUX

A custom DaVinci Resolve Speed Editor you can actually build. Mechanical switches, slide pots, and a rotary jog wheel for the fraction of the cost. Starts at **₹13,432 (~$161 USD)** instead of the $450 Blackmagic asks for.

## Why I Built This

I spend way too much time in DaVinci Resolve, and half that time is spent hunting through menus and digging for keyboard shortcuts. The Blackmagic DaVinci Speed Editor looked perfect—until I saw the price tag (₹43,000). That's ridiculous for what's essentially a keyboard with some sliders.

So I did what any maker does when they find something too expensive: I built one myself.

Apex MUX is a fully custom control surface with 43 mechanical switches, 3 slide potentiometers for color grading, a rotary encoder for timeline scrubbing, and a custom PCB that actually fits the way DaVinci works. Everything you need. Nothing you don't.

## What's On This Thing

*   **43 Cherry MX mechanical switches** — Tactile, satisfying to press, and actually mechanical (not some mushy membrane pad)
*   **3 slide potentiometers** — For smooth adjustments. Grab the fader, move it. Works exactly like you'd expect.
*   **1 rotary encoder** — Jog wheel for scrubbing through footage. Has a click button too.
*   **Custom 2-layer PCB** — Routed in KiCAD, manufactured at JLCPCB, fits in a 3D-printed enclosure
*   **Raspberry Pi Pico W** — Cheap, powerful, runs CircuitPython. Programs over USB like you'd expect.
*   **Everything works over USB** — Plug it in, it's a keyboard. No drivers, no nonsense.

## The Numbers

**Total cost: ₹13,432** (about $161 USD)

| Component | Cost | Notes |
|:---|:---|:---|
| Electronics (Pico W + diodes + pots) | ₹2,104 | From Robu.in |
| Switches + stabilizers + encoder | ₹3,694 | Stackskb.com (Akko Cilantro switches are solid) |
| PCB manufacturing (5 boards) | ₹4,770 | JLCPCB |
| 3D printed enclosure | ₹2,414 | Two parts, FDM print |
| Solder, wire, cable | ₹450 | Stuff you'll need anyway |

**Comparison:** Blackmagic Speed Editor costs ₹43,000 and does basically the same thing (but locked to their layout).

## Firmware

It's just CircuitPython. Download it, flash it to the Pico, copy some files over, done. Your PC sees it as a keyboard.

**Setup:** 
1. Get CircuitPython 9.x from [circuitpython.org](https://circuitpython.org/board/raspberry_pi_pico_w/) for the Pico W
2. Flash by dragging the `.uf2` file onto the Pico while holding BOOTSEL
3. Copy the files from `firmware/` folder to the `CIRCUITPY` drive that appears
4. Plug into your computer—now it's a DaVinci keyboard

The firmware handles:
*   6x8 keyboard matrix with debouncing
*   3 analog sliders for smooth control  
*   Rotary encoder with acceleration
*   USB HID (keyboard, mouse, media keys)
*   Pre-mapped DaVinci Resolve shortcuts (but you can change any key)

**Want to remap buttons?** Edit `firmware/keymap.py`, change whatever you want, save it. CircuitPython picks it up automatically. No compilation, no flashing. Just edit and go.

See `firmware/README.md` for full docs and troubleshooting.

---

## Bill of Materials (BOM)

| Designator | Component | Part Number | Qty | Price (₹) | Price ($) | Supplier / Link |
|:---|:---|:---|:---:|:---:|:---:|:---|
| A1 | Raspberry Pi Pico W | RPI-PICO-W | 1 | ₹1,009.00 | $12.09 | [Robu.in](https://robu.in/product/raspberry-pi-pico-2-w-with-header/) |
| D1-D43 | 1N4148 Ultrafast Recovery Diode | 1N4148-NXP | 43 | ₹450.00 | $5.39 | [Robu.in](https://robu.in/product/1n4148-multicomp-pro-1n4148-diode-ultrafast-recovery-150ma-75v-do-204ah-2-2/) |
| R1/R2/R3 | Bourns Slide Potentiometer (3x) | PTA4543-2015DPB103 | 3 | ₹564.00 | $6.76 | [Robu.in](https://robu.in/product/pta4543-2015dpb103-bourns/) |
| R4 | Bourns Rotary Potentiometer | PTV09A-4225F-B203 | 1 | ₹81.00 | $0.97 | [Robu.in](https://robu.in/product/ptv09a-4225f-b203-bourns/) |
| SW1-SW43+ | Akko Cilantro Switch (Pack of 45) | CILANTRO-45 | 45 | ₹1,499.00 | $17.97 | [StacksKB](https://stackskb.com/store/akko-cilantro-switch-pack-of-45/?srsltid=AfmBOoqCZF1wtTuob_vb8w8vPu07K62xUVWzYuGUWTgnsMKdq1EC396n) |
| SW44 | Gateron Hotswap Sockets | GATERON-HS | 45 | ₹450.00 | $5.39 | [StacksKB](https://stackskb.com/store/gateron-hotswap-sockets/) |
| SW38 (Stab) | Durock Clear Screw-In Stabilizers V2 | DUROCK-STAB-V2 | 1 | ₹1,595.00 | $19.12 | [StacksKB](https://stackskb.com/store/durock-clear-screw-in-stabilizers-v2/) |
| PCB | 2-Layer FR4 PCB (5x units) | FR4-2L-274x130 | 5 | ₹4,770.00 | $57.17 | Robu.in |
| Enclosure | Main Body (FDM 3D Print) | PLA-WHITE-MAIN | 1 | ₹1,207.00 | $14.47 | Robu.in |
| Enclosure | Top Plate / Cover (FDM 3D Print) | PLA-WHITE-PLATE | 1 | ₹1,207.00 | $14.47 | Robu.in |
| Assembly | Lead-free Solder (30g) | SAC305-30G | 1 | ₹100.00 | $1.20 | [Robu.in](https://robu.in/product/tin-wire-soldering-tubeus-0-8mm-40-60-8gram/) |
| Accessory | USB 2.0 A-to-Micro Cable | USB-2.0-A-MICRO | 1 | ₹100.00 | $1.20 | Local |
| **Subtotal** | | | | **₹13,032.00** | **$156.20** | |
| **Tax / Estimated Fees** | | | | **₹400.00** | **$4.80** | |
| **TOTAL** | | | | **₹13,432.00** | **$161.00** | |

---

## Project Files

```
├── README.md                 # You are here
├── BOM.csv                   # Full bill of materials
├── apex-mux-journal.md       # Build log with timestamps
├── firmware/                 # CircuitPython code
│   ├── code.py              # Main loop
│   ├── config.py            # Pin configuration
│   ├── keymap.py            # DaVinci button mapping
│   ├── matrix.py            # Key scanning
│   └── analog.py            # Potentiometer + encoder
├── PCB/                      # KiCAD files
│   ├── apex-mux.kicad_sch   # Schematic
│   ├── apex-mux.kicad_pcb   # PCB layout
│   └── production/          # Fabrication files
│       └── apex-mux.zip     # Send this to JLCPCB
├── CAD/                      # 3D models
│   ├── Main.step            # Enclosure body
│   └── Plate.step           # Top cover
└── cart/                     # Cost breakdown screenshots
```

---

## Gallery

![PCB Design](img/Screenshot%202026-08-23%20103202.png)

![Schematic](img/Screenshot%202026-07-16%20172459.png)

![Final Render](img/apex-mux.png)

<img width="1247" height="667" alt="image" src="https://github.com/user-attachments/assets/29c4ba14-455c-4bb9-85f6-409b05b39114" />

<img width="962" height="650" alt="image" src="https://github.com/user-attachments/assets/c3e944e6-1bea-4fc8-9847-b4c9fd7772f2" />

<img width="982" height="616" alt="image" src="https://github.com/user-attachments/assets/c2d5998e-05cf-42bb-ac9b-82a0b78bbec1" />

<img width="872" height="425" alt="image" src="https://github.com/user-attachments/assets/abf56720-7229-4376-b363-98c40d18fb37" />

---

## License

MIT. Do whatever you want with it. Copy it, modify it, sell it (though honestly the margins aren't great). Just don't pretend you invented it.

---

*Made with actual soldering iron time and real frustration. August 2026.*
