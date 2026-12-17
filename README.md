# UPS V2 open-frame cover

Stacked cover for a 102.4 x 67.5 mm, 3 x 18650 UPS board. The component side is closed by a spacer frame and bottom plate so the board cannot short on the surface it sits on. The battery side has a top plate on four pillars. The sides above the board are open. Built with FreeCAD 26.3.

**Status: prototype design.** The geometry checks pass, but it has not been printed or fitted to a board.

![Exploded view](screenshots/02_exploded.png)

## Parts

| Part | Qty | File in `output/` | Thickness / height |
|---|---|---|---|
| Bottom plate | 1 | `Bottom_Plate.stl` | 2 mm |
| Spacer frame | 1 | `Spacer_Frame.stl` | 9.5 mm |
| Top plate | 1 | `Top_Plate.stl` | 2 mm |
| Hex pillar | 4 | buy, or `Pillar.stl` | 25 mm |

Overall size: 102.4 x 67.5 x 40.1 mm.

## Hardware

- 4 x M2 nylon hex standoff, female-female, 25 mm
- 4 x M2 x 16 countersunk screw (bottom)
- 4 x M2 x 6 countersunk screw (top)

Use nylon: the mounting holes on the board have plated pads.

## Openings

- Window for the 8-pin header on the component side
- Three 2.5 mm holes under the LEDs
- 4 mm hole in the top plate above the push button
- Vent slots in the bottom plate and in both long frame walls

## PCB model

`output/UPS_V2_Cover.FCStd` and the screenshots include the PCB, exported from KiCad with `kicad-cli pcb export step`. The macro reads it from `reference/UPS_V2_PCB.step`, which is not in the repository; without it the macro uses plain boxes. The battery holder, inductor L1, header J3, one IC and the fuse had no 3D model and are stand-ins.

## Change and regenerate

Edit `scripts/enclosure_parameters.py`, then run `macros/Generate_Cover.FCMacro` in FreeCAD. It overwrites `output/` and `screenshots/`. Check `output/Validation_Report.md`.

## Measure before printing

| Item | Assumed |
|---|---|
| Tallest part on the component side (inductor) | 8.0 mm |
| Longest through-hole lead on the component side | 3.0 mm |
| Header body height, without its plug | 6.0 mm |
| Battery holder height | 21.5 mm |

The mating plug and wires of the 8-pin header are not modelled. Bottom screws reach only 2.9 mm into the pillars.

## License

[MIT](LICENSE) (c) 2026 Pawan Singh.
