# Sunrise and sunset markers (mockup, not built)

Half suns on the dial where the hour hand points at sunrise and sunset.
Sunrise is yellow with an up arrow above, sunset red with a down arrow below.
`sun2.py` patches a throwaway copy of `src/c/main.c` with the drawing code;
`sun-close.png` shows the result, `sun-marks.png` the earlier styles.

Open: what to do when both are close together (around the equinoxes).
1. let them overlap, 2. push them apart, 3. two radii, 4. merge into one sun.
Suggested: merge up to about 15 minutes, nudge apart up to about 40.

Planned
- Settings: on/off, radius 0 to 160 (default 74), a color for each marker.
- Times from Open-Meteo (`daily=sunrise,sunset`) with the weather request, a
  week stored on the watch, the last known ones kept after that.
- Follow the reversed dial (`dial_deg`).
- Settings message is 1788 bytes of `APP_MSG_DICT_BYTES 1800`: raise that and
  the inbox sizes before adding keys. New keys go at the end of `ExtraSettings`,
  `messageKeys` and `PRESET_FIELDS`.

`tools/` has the emulator and settings page test scripts. Their paths are those
of the machine they were written on. `send.py` is the template for the
`send_<platform>.py` that the others call: set platform and app UUID in it.
