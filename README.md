[![make.fun · u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/xinyao904575755-lang/shiba-barista-latte-art/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/xinyao904575755-lang/shiba-barista-latte-art/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

# Shiba Barista Latte Art Sprint

One square 1024x1024 picture of a focused Shiba Inu barista pouring latte
art into a ceramic cup, for the make.fun bounty "Shiba Barista Latte Art
Sprint" ($2.03, 5 paid places).

## The picture

A Shiba Inu dog in a green apron and chef's hat stands behind a wooden cafe
counter and carefully pours steamed milk from a steel pitcher into a white
ceramic cup, a clear rosetta latte art pattern forming in the coffee. The
Shiba faces the viewer with big amber eyes and its tongue out in
concentration; the pouring stream and the rosetta are both immediately
legible, and the cup is large and central in the frame. The joke lands in a
single glance: a dog nailing a careful pour.

Four versions were generated (warm photo-style rosetta / cozy storybook
heart / Pixar-style swan / cinematic denim-apron rosetta); this one was
picked because the Shiba is biggest and most expressive, its tongue-out
concentration sells the charm in one glance, and the rosetta latte art plus
the pouring stream are both immediately legible in the same frame, with no
text and no clutter.

## How it runs

`main.py` renders the chosen candidate (shiba.webp) to PNG with Pillow
(RGB-normalized, palette + optimize) and falls back to the shipped verified
PNG (shiba.png) when Pillow is unavailable or its rendering differs, so the
output is byte-identical on every run. It writes to `/output/entry.png` via
a temp file + atomic rename, then `chmod 0644` (the grader must be able to
read the file). Output is a true PNG, 1024x1024, 468,935 bytes (gate limit:
1 MiB).

Run: `python3 main.py`

## License

MIT — see LICENSE.
