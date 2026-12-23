# -*- coding: utf-8 -*-
"""All site copy and media lives here. build.py turns it into html."""

SITE = "https://xodq.github.io"

CONTACT = [
    ("discord", "ddxoxd", True),
    ("mail", "xoddx@proton.me", False),
    ("voice", "773 536 9010", False),
]

INTRO = (
    "Fabrication, embedded control and reverse engineering. Everything here "
    "went from nothing to working, mostly from salvage, on a student budget."
)

EDU = "pre-engineering associate's at BCTC, in progress."

# Which projects the idle background drifts through, in this order. Only the
# ones whose footage actually looks good full size: no static screenshots and
# nothing soft. Hover still works on every row regardless.
IDLE_REEL = ["smgprototype", "m82", "rcflame", "zippolaser", "tail", "vapetaser", "bike"]

# per project: how long it holds the screen (ms) and how fast its clip runs.
# the rate is set so one full pass of the motion fits inside the dwell, which
# is why the long m82 fold and the slow tail sweep get pushed hard.
REEL_TIMING = {
    "smgprototype": (4700, 2.0),
    "m82":          (3100, 4.0),
    "rcflame":      (2700, 1.5),
    "zippolaser":   (2500, 1.0),
    "tail":         (2800, 2.7),
    "vapetaser":    (2400, 2.5),
    "bike":         (2600, 2.0),
}

PROJECTS = [
{
 "id": "smgprototype", "show": "steel cut, welded and machined from my own CAD",
 "title": "smgprototype", "tag": "metal + polymer prototype fabrication",
 "bg": "bg_smg.mp4", "hero": "smg.png", "nonfunctional": True,
 "blurb": "nonfunctional demonstration build. does not fire, barrel deliberately "
          "undersized, blank rounds at most. 4mm steel frame, aluminium slide, "
          "printed furniture. it exists to show the fabrication.",
 "stages": [
   {"n": "01", "name": "CAD assembly",
    "desc": "Designed as a complete assembly rather than loose parts so travel and "
            "clearance could be checked before anything got cut. <b>The bolt uses a "
            "dual-rail design taken from the M3 grease gun</b> and the overall "
            "architecture is closest to a PA Luty, but every part is my own, worked out "
            "by studying WW2 machine guns, watching teardowns and reverse engineering "
            "how the mechanisms index. Modelled both ways, suppressed and unsuppressed.",
    "imgs": [("smg.png", "CAD, suppressor fitted"),
             ("smgbare.png", "CAD, without suppressor")]},
   {"n": "02", "name": "steel fabrication",
    "desc": "Frame was <b>cut out of 4mm steel by hand</b> and welded up, with aluminium "
            "brackets clamped on to hold everything square through the welding. Collars "
            "retain the ECM'd barrel in the frame. My machine tops out at aluminium, so "
            "I CNC'd the brackets and the smaller parts and cut the steel by hand. All "
            "the plastics and the magazine are printed, which kept iteration cheap while "
            "the metal parts stayed fixed.",
    "imgs": [("gif_smgframe.gif", "welded steel frame"),
             ("smgIRL.jpg", "assembled: 4mm steel frame, ECM'd barrel held in collars")]},
   {"n": "03", "name": "to be finished",
    "desc": "<b>This does not fire and is not built to.</b> The barrel is deliberately "
            "undersized, so it is a demonstration piece only. What is left is the moving "
            "group: the <b>slide is aluminium with steel fastened between the layers</b> "
            "where the wear and lockup loads would land, and the <b>trigger sear is still "
            "to be machined from steel with the bolt still to be CNC'd</b>.",
    "imgs": [("smgIRL.jpg", "current state, moving group still outstanding"),
             ("smgbare.png", "unsuppressed CAD for comparison")]},
 ]},

{
 "id": "m82", "show": "mechanism design, hinges that should not fold flat but do", "title": "m82", "tag": "shield sunglasses, contra-rotating hinges",
 "bg": "m82/assets/m82b-1600.mp4", "hero": "m82_assembled.jpg",
 "scroll": True,
 "blurb": "shield sunglasses where the temples are two barrett m82s. the hinges sit on "
          "tilted axes that turn against each other, so the rifles stack and the pair "
          "still folds flat.",
 "stages": [
   {"n": "01", "name": "the hinges",
    "desc": "Two rifles cannot fold onto the same plane, so each hinge sits on an "
            "<b>axis tilted 19&deg;, one each way</b>. The right temple drops as it closes "
            "and the left rides over it, so the pair folds flat. The first version was "
            "print-in-place, but sampling the as-printed gaps found <b>flakes down to "
            "0.0 mm</b>, enough to weld a metal hinge shut. The current one prints as "
            "separate parts with an <b>M2 screw as the hinge pin</b> and magnets that snap "
            "the temples into the open stop.",
    "imgs": [("m82_folded.jpg", "folded flat, right temple under, left over"),
             ("m82_assembled.jpg", "open, worn position")]},
   {"n": "02", "name": "blades + lens",
    "desc": "The front of each temple takes either a <b>one-piece blade plate</b> or "
            "<b>three fan blades on a pivot</b> that swing out and rest on a holding lip. "
            "The lens is 1/16\" polycarbonate cut from a flat pattern, either cold-flexed "
            "round or creased into <b>nine facets</b> to match the band.",
    "imgs": [("m82_blades.jpg", "fan blades swung out")]},
   {"n": "03", "name": "exploded",
    "desc": "Frame, two hollow temples, plates or blades, lens, nose pads, magnets and "
            "screws. Designed for <b>SLM AlSi10Mg</b> with drain holes so no powder gets "
            "trapped in the hollow temples, plus a PLA+ print set. Not ordered in metal "
            "yet. Every geometry change gets re-checked for clearance through the full "
            "fold, both ways.",
    "imgs": [("m82_exploded.jpg", "exploded view")]},
 ]},

{
 "id": "rcflame", "show": "mechanical actuation and ignition, safe to run", "title": "rcflame", "tag": "remote controlled flame torrent",
 "bg": "bg_flame.mp4", "hero": "flamethrower.jpg",
 "blurb": "butane can in a plastic chassis, rack-driven feed and nichrome ignition, "
          "all of it on RC.",
 "stages": [
   {"n": "01", "name": "ignition payload",
    "desc": "The <b>rack and pinion drives the butane can forward into a slightly larger "
            "nozzle</b>, and that is what fires it. Pushing the can into the nozzle opens "
            "it and the fuel sprays out, so the rack is the trigger rather than an aiming "
            "mechanism. Ignition is a <b>nichrome wire run off a 40A ESC</b>, sitting in "
            "the spray path and glowing hot enough to light it. Feed runs on its own RC "
            "channel so it cannot fire from a drive input.",
    "imgs": [("flamethrower.jpg", "assembled: butane can, rack and pinion feed, nichrome igniter"),
             ("rcflame.mp4", "live fire test, sound on")]},
 ]},

{
 "id": "zippolaser", "show": "power electronics debugged down to the headroom maths",
 "title": "zippolaser", "tag": "445nm laser in a zippo case",
 "bg": "bg_zippo.mp4", "hero": "gif_zippo_light.gif",
 "blurb": "dead zippo case rebuilt around a near 2W blue diode laser, buck "
          "constant-current driver and an external 18650 pack. lights a cigarette "
          "in about two seconds.",
 "stages": [
   {"n": "01", "name": "the build",
    "desc": "The lighter was broken, so the insert came out and the case became a "
            "housing. Inside is a <b>445nm M140 diode pressed into a brass barrel with "
            "a glass G-2 collimating lens</b> and a momentary illuminated pushbutton "
            "through the side. Driver and battery live outside on a short cord, which "
            "keeps the heat and the bulk out of a case with no room or airflow. About "
            "<b>$33 in parts</b>, the 2S2P pack salvaged. The first driver was an LM317 "
            "current source and <b>it never regulated</b>: 4.3V diode plus 1.25V "
            "reference plus 2V chip dropout needs 7.6V from a pack sitting at 7.4V. "
            "Swapped to an <b>LM2596 CC/CV buck</b>, set on a six-resistor dummy load, "
            "holding 1.4A down to about 6V.",
    "imgs": [("gif_zippo_guts.gif",
              "the guts in hand: pushbutton, driver board, cord out the base")]},
   {"n": "02", "name": "in use",
    "desc": "At 1.4A the diode takes about 6W in for about 2W of light, and the brass "
            "barrel is the whole heatsink, so it runs <b>5 second bursts</b> and cools "
            "between them. The diode is A-type, which puts the barrel at positive, so it "
            "is <b>wrapped in Kapton</b> to keep the zippo shell from going live. OD5+ "
            "445nm eyewear on before power, every time.",
    "imgs": [("gif_zippo_light.gif", "lighting a cigarette"),
             ("gif_zippo_focus.gif", "beam through smoke at full focus")]},
 ]},

{
 "id": "tail", "show": "designed, built and sold on commission", "title": "tail", "tag": "animatronic tail, designed and sold",
 "bg": "bg_tail.mp4", "hero": "cut_tail.png",
 "blurb": "segmented tail driven off a single high-torque servo, working as a pendulum "
          "so the whole spine swings from one input. built on commission and sold.",
 "stages": [
   {"n": "01", "name": "linkage design",
    "desc": "Each vertebra is a printed segment in a hanging chain and the <b>whole thing "
            "works like a pendulum</b>. One 35kg servo at the base swings the chain and "
            "the segments follow through on their own momentum, so there is no motor per "
            "joint and nothing to tension. Segments taper toward the tip so the swing "
            "looks natural rather than uniform. Printed in TPU on a <b>bearingless design, "
            "partial M3 rods joining the segments</b>, and the mount is a belt clip so it "
            "goes on and off without a harness.",
    "imgs": [("cut_tail.png", "CAD, 35kg servo, mount plate, tapered segment chain")]},
   {"n": "02", "name": "motion test",
    "desc": "Printed and driven. <b>Getting the swing right is the whole game</b>, since "
            "the motion depends on segment weight and how freely each joint pivots rather "
            "than on any tensioning. Too stiff at the rods and the tip never follows "
            "through, too loose and it flops instead of carrying the wave. Tuned the "
            "joints and the taper until one servo sweep reads as a single continuous motion.",
    "imgs": [("gif_tail.gif", "assembled tail under servo drive")]},
 ]},

{
 "id": "vapetaser", "show": "salvaged cells turned into a working high voltage build",
 "title": "vapetaser", "tag": "dead vape cells into a working taser",
 "bg": "bg_vapetaser.mp4", "hero": "vapetaser.jpg",
 "blurb": "built out of disposable vapes pulled from the bin. the cells people throw "
          "away still hold charge, so they drive the step up and the arc.",
 "stages": [
   {"n": "01", "name": "the build",
    "desc": "Disposable vapes get binned with a <b>usable lithium cell still in them</b>. "
            "Gutted the body, kept the cell, and packed the step up and the output "
            "electrodes back into the same shell so the whole thing stays handheld. "
            "It arcs on demand, on power that was already paid for and thrown out.",
    "imgs": [("vapetaser.mp4", "arcing, sound on")]},
 ]},

{
 "id": "bike", "show": "closed loop balance control running on real hardware", "title": "bike", "tag": "electric motorbike + robotics",
 "bg": "bg_bike.mp4", "hero": "gif_bikecover.gif",
 "blurb": "gas pit bike stripped to the frame, rebuilt electric, then handed to a "
          "controller that rides it with nobody on the seat.",
 "stages": [
   {"n": "01", "name": "electric conversion",
    "desc": "Built the pack by hand. <b>Salvaged 18650 cells, capacity matched, nickel "
            "strip spot welded</b> into a series-parallel block sized to the frame "
            "cavity. Mid-drive motor onto the reworked mounts, chain to the stock rear "
            "sprocket, ESC on the tray. <b>Tops out at 63 mph even with the controller "
            "limited to 100A.</b> First real load test was a burnout against the wall.",
    "imgs": [("gif_bikecover.gif", "finished conversion"),
             ("liionbatteryreconstruction.jpg", "pack reconstruction, spot welded nickel strip"),
             ("gif_burnout.gif", "first loaded pull, burnout test")]},
   {"n": "02", "name": "robotics implementation",
    "desc": "Arduino, IMU and steering servo on the bars so the bike balances itself. "
            "The control law is <b>countersteer to a target roll angle, then correct back "
            "to vertical on yaw error</b>, which is what a rider does without thinking. "
            "The policy was pretrained in a MuJoCo model of the bike with PPO before "
            "anything ran on hardware, and there is a failsafe cut on the throttle line.",
    "imgs": [("bike_robotics.mp4", "self-balancing run in the garage, throttle tapped to kick it"),
             ("gif_sim.gif", "MuJoCo sim, PPO training rollout")]},
   {"n": "03", "name": "combustion teardown",
    "desc": "Stock gas pit bike, running engine, exhaust and carb all still on it. "
            "Everything after this came out of stripping it to the bare frame, pulling "
            "the motor, fuel system and exhaust so the cavity could be measured for a "
            "pack and the mounts reworked for a mid-drive.",
    "imgs": [("bikebeforeconversion.jpg", "stock gas pit bike, before teardown")]},
 ]},

{
 "id": "clusterleg", "show": "firmware reverse engineered, binary patched, reflashed", "title": "clusterleg", "tag": "vag tuning, flashing + custom firmware",
 "bg": "cl_deck-flash.png", "hero": "cl_deck-flash.png",
 "links": [("repo", "https://github.com/xodq/clusterleg"),
           ("built on VW_Flash", "https://github.com/bri3d/VW_Flash"),
           ("esp32-isotp-ble-bridge", "https://github.com/bri3d/esp32-isotp-ble-bridge")],
 "blurb": "tuning, flashing and custom firmware for volkswagen auto group cars, tested "
          "on my own 2017 a3. engine, transmission and instrument cluster, through a DIY "
          "ESP32 CAN bridge instead of a paid diagnostic app.",
 "stages": [
   {"n": "01", "name": "the bridge",
    "desc": "A CAN transceiver into an ESP32 into USB-C, in a <b>case I designed and "
            "printed</b>, standing in for a paid diagnostic tool. The stock bridge "
            "firmware hard-codes four CAN links and drops cluster traffic, so I dumped "
            "it, found the <b>two instructions setting an unused link's CAN IDs</b>, "
            "retargeted them to the cluster at 0x714/0x77E, and repaired the image "
            "checksum and SHA-256 so it still boots. Binary patch, no source rebuild.",
    "imgs": [("cl_bridge.jpg", "the bridge, CAN transceiver into ESP32, in a case I designed")]},
   {"n": "02", "name": "cluster coding",
    "desc": "Writes came back refused with <b>UDS NRC 0x24</b> until I worked out VW's "
            "coding login order: workshop code F198, date F199, then the coding. That "
            "became a long-coding tool that reads, backs up, changes a byte or bit, "
            "verifies by readback and restores stock, plus a read-only odometer check "
            "across modules to spot tampering. With it I turned on the <b>Virtual Cockpit "
            "S sport layout</b> on my A3, on <b>cluster software 0045</b> where the guides "
            "say 0069 or newer.",
    "imgs": [("cl_deck-cluster.png", "cluster page, layout write staged as a dry run")]},
   {"n": "03", "name": "the deck",
    "desc": "A dark tkinter deck wrapping every VW_Flash action plus the cluster tools. "
            "<b>Every button builds an editable command line</b>, with a queue, saved "
            "playbooks and a real Ctrl+C stop on Windows. Flashing can <b>start from any "
            "block or do a single block</b> to recover a hung flash instead of redoing all "
            "five. Every write is a dry run until confirmed, coding is backed up first, "
            "per-car profiles refuse a mismatched cluster. 32 offline tests against a "
            "simulated cluster. The tunes it flashes are my own.",
    "imgs": [("cl_deck-flash.png", "resuming a flash at block 4"),
             ("cl_deck-disclaimer.png", "launch disclaimer and credits")]},
 ]},

]

ATW = [
 {"name": "wheelchair battery commission",
  "sub": "paid repair work on electric wheelchair packs for a local mobility centre, "
         "with new level indicators retrofitted onto 24v packs using gifted esp32 nanos",
  "imgs": [("batt_indicator.jpg", "fitted", 2800), ("batt_pack.jpg", "in pack", 2800),
           ("batt_bench.jpg", "bench", 2800)]},
 {"name": "ninebot z10 revival",
  "sub": "wheel written off as totaled, repaired and back to balancing on its own",
  "imgs": [("gif_z10.gif", "running", 2500), ("z10_internals.jpg", "internals", 2800)]},
 {"name": "welding + fab practice",
  "sub": "learned to weld on the bike frame itself, which is why the early beads look like that",
  "imgs": [("gif_grinding.gif", "grinding", 3000), ("gif_welding.gif", "welding", 2300)]},
 {"name": "battlebot chassis",
  "sub": "antweight printed chassis on N20 drives, became the rcflame platform",
  "imgs": [("battlebotcad.jpg", "CAD", 2600), ("gif_battlebot.gif", "driving", 3500)]},
 {"name": "ebike battery pack",
  "sub": "salvaged 18650s, capacity matched and spot welded into a frame-fit block",
  "imgs": [("liionbatteryreconstruction.jpg", "pack", 3000)]},
 {"name": "PPO bike sim",
  "sub": "MuJoCo model of the bike so the balance policy could fail somewhere cheap first",
  "imgs": [("gif_sim.gif", "training rollout", 3000)]},
]

CAPABILITIES = [
 ("metal", "MIG welding, angle grinding, hand-cut 4mm plate, ECM"),
 ("machining", "CNC up to aluminium, drilling and tapping, fitting"),
 ("additive", "PLA+, TPU, print-in-place tolerancing, design for SLM"),
 ("power", "18650 pack building, spot welding, BMS, ESC, high current wiring"),
 ("embedded", "ESP32, Arduino, CAN / ISO-TP, UDS diagnostics, firmware patching"),
 ("control", "PID, IMU fusion, PPO in MuJoCo, failsafe design"),
 ("CAD", "Fusion assemblies, clearance and travel checks, Blender for render"),
 ("software", "Python tooling, tkinter, reverse engineering binaries"),
]
