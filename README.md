# Reverse Your Style

*An analogue watchface you design yourself, running backwards.*

Based on [Your Style](https://github.com/ProggroP/YourStyle) by Axel Kark, with
a **Reverse Dial** setting added, on by default. It has its own app ID, so both can be
installed side by side.

A Pebble watchface (v2.3.0). Every part of the dial is adjustable on the
settings page: hands, hand fillings, hour and minute marks, colours and
proportions, so the same face can look like a sports watch, a dress watch or
something entirely your own.

## Settings

- **Presets**: store up to five complete configurations, or copy a whole
  configuration as a text code and apply it elsewhere
- **Screen adjustment**: nudge everything a few pixels if the display is not
  perfectly centred
- **Colours**: background, each hand, each hand filling, hour and minute marks
- **Lengths**: each hand from the centre to the rim, the inner start of the
  hands, and optional snapping of the hands to 6° steps
- **Reverse dial**: run the hands and hour numbers counterclockwise
  (on by default; turn it off for a normal dial)
- **Hand fillings**: start and end position
- **Hour marks**: all, even or odd hours, gaps at certain hours, all except
  12 o'clock, optionally extended to the case rim on rectangular watches
- **Mark positions**: up to 160 % of the rim, so that marks can run to the edges
  and corners of a rectangular screen
- **Number fonts**: one font for the hour numbers and one for all other numbers
- **Minute marks**: every 5th or 15th minute, with gaps around the hour marks

## Complications

Each can be placed, coloured and switched on separately:

- **Weather**: symbol with today's high and low, from
  [Open-Meteo](https://open-meteo.com) about every 30 minutes. Off by default;
  while it is on, the phone's approximate location (rounded to about 1 km) is
  sent to that service. Without updates the display tilts after an hour, 15
  degrees per hour in the direction the hands turn, until it is upside down
- **Date**: day of the month, optionally with the weekday in English or German
- **Steps**: count with an optional bar towards a daily goal, or a sub-dial
- **Moon phase**: optionally with an outer ring
- **Battery**: percentage, percentage inside a battery, or a battery with
  up to five bars
- **Bluetooth**
- **Notifications**: how many are waiting on the phone, optionally inside a
  bell; hidden when there are none. Needs a recent Pebble app and its
  permission; only the number is used
- **Next alarm**: its time inside an alarm clock; hidden when no alarm is set
  or, optionally, when it is more than 24 hours away. Pebble Time 2, Round 2
  and Pebble 2 Duo only

The weather, weekday, goal bar and moon ring come from
[Your Style Light](https://github.com/ProggroP/YourStyleLight), also by Axel Kark.

## Platforms

- Pebble Time 2 (`emery`)
- Pebble Round 2 (`gabbro`)
- Pebble Time Round (`chalk`)
- Pebble Time (`basalt`)
- Pebble 2 (`diorite`)
- Pebble 2 Duo (`flint`)

## Building

With the [Pebble SDK](https://developer.repebble.com/sdk/):

```bash
pebble build
pebble install --emulator emery
```

The repository can also be imported into CloudPebble as is.

## License

MIT License, see [LICENSE](LICENSE). The weather symbols are rendered from
[Weather Icons](https://erikflowers.github.io/weather-icons/) by Erik Flowers
and Lukas Bischoff with `tools/make_icons.py`, and are under the SIL Open Font
License 1.1, see [LICENSES/WeatherIcons-OFL.txt](LICENSES/WeatherIcons-OFL.txt).

The optional number fonts, Barlow, Bebas Neue, Rajdhani, Righteous and
Audiowide, are under the same license; see their files in [LICENSES](LICENSES).
