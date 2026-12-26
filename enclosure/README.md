# Si5351A VFO 3D-printed enclosure (rev6)

> **Status:** rev6 (locked) + rev2 encoder knob, verified on PCBA hardware. Printed as a combined single-plate job in two-color PETG on an Elegoo Centauri Carbon 2.

Two-part supportless case for the Si5351A VFO board (100 × 65 mm). The case is 105 × 70 × 17.5 mm overall.

- **Front shell:** the panel, walls and screw bosses. It has a window and stops for the 1.3" OLED, holes for the three push buttons and the encoder, and openings for USB-C and the CLK0/1/2 SMA jacks. The product name, Etherkit logo and labels are a flush second-color inlay (white in black), 0.6 mm deep.
  - The three buttons are display soft keys, so they have no panel labels.
  - The encoder label is two lines, "TUNE/" over "STEP", centered on the shaft and placed so a 20 mm knob does not cover it.
  - Text uses Barlow Bold, and Barlow Semi Condensed Bold for the tight CLK0/1/2 row. Strokes narrower than 0.8 mm are widened (`INLAY_MIN_STROKE` in `vfo_case.py`) so small text prints solid with a 0.4 mm nozzle.
- **Back cover:** a plate with standoffs that clamps the PCB with 4 screws through its M3 holes.
- **Encoder knob (rev2):** a custom printable 20 mm knob for the Alps EC11 6 mm D-shaft.

## Changes since rev4

- **Rev5:** enlarged M3 heat-set insert holes to 4.33 mm (for 4.31–4.35 mm spec inserts) and thickened bosses (~3 mm walls tied into the shell) so they don't warp during heat-set insertion.
- **Rev6:** shortened the four back-cover standoffs by 1.0 mm so the lid sits flush at the screw corners with the assembled PCBA.
- **Encoder knob (rev2):** custom printable 20 mm knob for the Alps EC11 6 mm D-shaft (`src/knob.py`, `stl/vfo_encoder_knob.stl`, `step/vfo_encoder_knob.step`), printed top-face down with bore up (no supports); rev2 eased shaft bore crush ribs (0.20 → 0.10 mm) and D-flat interference (0.10 → 0.05 mm) on a 6.10 mm bore.

## Contents

| Folder | What's in it |
|---|---|
| `src/` | CadQuery source: `vfo_case.py` (case, rev6), `labels.py` (panel text and logo), `etherkit_logo_ekm.json` (logo outline from the EtherKeyerMini case), `fitcheck.py`, `render.py`, `knob.py` (rev2 encoder knob) |
| `fonts/` | Barlow Bold and Barlow Semi Condensed Bold, with `OFL.txt` (SIL Open Font License 1.1) |
| `stl/` | Print orientation: `vfo_front_shell_body.stl` + `vfo_front_shell_inlay.stl` (two-color front), `vfo_front_shell.stl` (single-color front), `vfo_back_cover.stl`, `vfo_encoder_knob.stl` (top face on bed, bore up) |
| `step/` | Print orientation: `vfo_front_shell.step`, `vfo_front_shell_2color.step` (body + inlay assembly), `vfo_back_cover.step`, `vfo_encoder_knob.step`. Board frame: `*_assembly_frame.step` |
| `3mf/` | `VFO_full_set_PETG_CC2_rev6.3mf`: OrcaSlicer project, front shell (body + inlay), back cover and knob on one Centauri Carbon 2 plate |
| `gcode/` | `VFO_full_set_PETG_CC2_rev6.gcode`: the sliced full-set job |
| `renders/` | Rev6 case renders (blue PCB solder mask), rev6 boss/standoff detail renders, rev2 knob renders, and `vfo_full_set_plate.png` (single-plate layout preview) |

## Print settings

Printed on an Elegoo Centauri Carbon 2, Textured PEI plate. The current job is the combined single-plate print: `3mf/VFO_full_set_PETG_CC2_rev6.3mf` and `gcode/VFO_full_set_PETG_CC2_rev6.gcode`.

| Setting | Value |
|---|---|
| Nozzle | 0.4 mm |
| Filament | T0 Elegoo PETG PRO black (case and knob), T1 generic PETG white (inlay). 240 °C nozzle; bed 75 °C first layer, then 70 °C |
| Layer height | 0.20 mm |
| Walls | 3 |
| Top / bottom layers | 4 / 5 |
| Infill | 15 % gyroid |
| Supports / brim | None. Prime tower 20 mm |
| Elephant-foot compensation | 0.1 mm |
| Orientation | Front shell face-down; back cover outer side down; knob top face on the bed, bore up |
| Plate | All three parts on one plate |
| Estimate | 3 h 1 min 34 s, 50.51 g total (50.05 g black PETG PRO + 0.46 g white PETG) |
| Job extras | Embedded 144×144 thumbnail; saved bed mesh |

## Build steps

1. **Encoder hole:** a 0.2 mm skin prints over the encoder shaft hole so that the recess above it bridges cleanly. After printing, cut it out to 7.6 mm diameter (hobby knife or a 7.5–8 mm drill by hand).
2. **OLED header:** after soldering the OLED module's 7-pin header, trim the pins flush. The panel is solid over the header.
3. Fit the board into the front shell, fit the back cover, and fasten it with the 4 screws.
4. Fit the encoder washer and nut on the front, then press on the printed rev2 knob (20 mm). The shaft tip sits 24.5 mm above the PCB.

## Hardware

| Qty | Part |
|---|---|
| 4 | M3 × 12 countersunk screws (ISO 10642 / DIN 7991) |
| 4 | M3 heat-set inserts for a 4.33 mm hole (4.31–4.35 mm spec, >= 5 mm deep); the bosses are 6 mm deep (or set `FASTENER = "selftap"` in `vfo_case.py` for 2.6 mm self-tapping holes) |
| 1 | M7 × 0.75 hex nut, 11 mm AF × 2 mm, for the Alps EC11E18244A5 encoder (**not supplied with the encoder**) |
| 1 | Washer, 12 mm OD / 7.1 mm ID × 0.5 mm |
| 1 | Printed rev2 encoder knob (`stl/vfo_encoder_knob.stl`) |

## Regenerating

Requires CadQuery 2.8 and shapely (plus pyvista and trimesh for `render.py` and `fitcheck.py`). All paths are relative to the script files, so the scripts run from any working directory. The fonts are loaded from `enclosure/fonts/`, and the board model from `docs/mechanical/Si5351AVFO_board.step`.

```sh
python3 -m venv ~/.venvs/cad
~/.venvs/cad/bin/pip install cadquery==2.8.0 shapely trimesh pyvista
~/.venvs/cad/bin/python enclosure/src/vfo_case.py   # writes STEP/STL exports into enclosure/src/
~/.venvs/cad/bin/python enclosure/src/knob.py       # writes knob.step / knob.stl into enclosure/src/
mv enclosure/src/*.step enclosure/step/ && mv enclosure/src/*.stl enclosure/stl/
~/.venvs/cad/bin/python enclosure/src/render.py         # regenerates enclosure/renders/*.png
```

The committed `stl/vfo_encoder_knob.stl` is print-oriented (top face on the bed, bore up). `knob.py` models the knob with the bore opening at Z=0; flip it for printing.

Set `PANEL_GRAPHICS = True` in `vfo_case.py` for single-color debossed graphics instead of the inlay.
