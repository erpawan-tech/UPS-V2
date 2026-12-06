# -*- coding: utf-8 -*-
"""
Editable dimensions for the UPS V2 open-frame cover (all lengths in mm).

Edit values here, then run macros/Generate_Cover.FCMacro again.
[V] = verify by measurement or datasheet before making the parts.
Board positions come from board_data.py.
"""

P = dict(
    pcb_thickness=1.6,
    # Covered (component) side
    cover_gap=9.5,             # [V] PCB face to bottom plate = frame height
    bottom_thickness=2.0,
    frame_rim=2.0,             # frame wall width
    boss_dia=6.0,              # material kept around each screw
    pin_protrusion=3.0,        # [V] through-hole leads on the covered side
    # Battery side
    pillar_height=25.0,        # holder is 21.5 high [V]
    pillar_flats=4.0,          # M2 hex standoff, across flats
    top_thickness=2.0,
    # Screws: M2 countersunk
    screw_hole_dia=2.4,
    csk_dia=4.4,
    screw_length_bottom=16.0,
    screw_length_top=6.0,
    thread_hole_dia=1.6,
    # Openings
    led_hole_dia=2.5,
    button_hole_dia=4.0,
    header_clearance=0.8,      # around the 8-pin header J3
    vent_width=2.0,            # slots in the bottom plate
    vent_length=22.0,
    vent_pitch=5.0,
    vent_count=7,
    vent_centre_x=-8.0,
    vent_centre_y=8.0,
    side_slot_length=9.0,      # slots in the two long frame walls
    side_slot_height=5.0,
    side_slot_x=(-30.0, -15.0, 0.0, 15.0, 30.0),
    # Part heights used only for the interference check [V]
    height_inductor=8.0,
    height_header=6.0,
    height_other_smd=1.8,
)
