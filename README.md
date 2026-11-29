[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/ban10ultra-ui/news-29nov/rank.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/ban10ultra-ui/news-29nov/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261129)

# The World Today — Sunday, 29 November 2026

A newspaper-style infographic summing up the world news of Sunday
29 November 2026 in six verified stories. Built for the make.fun bounty
[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
($100, 50 places: 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20).

## The six stories

1. **Spain** — Spaniards vote in a snap election dominated by housing;
   the far right stands closer to power than in half a century. (Reuters)
2. **Ukraine** — Russia strikes a Philip Morris factory in Kharkiv,
   injuring 11 including two children; a fire in Vinnytsia kills two.
   (Reuters)
3. **Peru** — Rivers overflow in Peru and Ecuador as a powerful El Niño
   drenches the region, flooding cities and swamping towns.
   (Associated Press)
4. **United States** — Hackers got into the Air Force's flagship Cloud One
   computing platform; the military says no mission-critical systems
   were hit. (Associated Press)
5. **Middle East** — Pakistan sends army troops to Saudi Arabia a day
   after a Mecca Alliance defence meeting, following Houthi attacks.
   (Reuters)
6. **Space** — China's Shenzhou-23 undocks from Tiangong with Zeeshan
   Ali, the first Pakistani in orbit, after five days aboard the station.
   (Reuters)

## How it works

- `render.py` draws `entry.png` (1024×1024) with Pillow from the
  verified stories above. Run it to re-render the image.
- `main.py` (Python 3.13, stdlib only, no network) copies `entry.png`
  to `/output/entry.png`, first checking the competition gate: whole
  PNG, ≤1 MiB, ≤1024×1024, every chunk's CRC32 valid; then it reads
  the written bytes back and confirms they match the source exactly.
  Both runs write identical bytes.

## Validation

- `entry.png`: 1024×1024 PNG, 131,435 bytes (under the 1,048,576 cap),
  sha256 `47fb1bf922a727f5bf1665d17f124ca318eb6077d2a955e3a04a0d9958959925`.
- `main.py` run twice to two scratch dirs: outputs byte-identical,
  and identical to the source image.
- Negative test: one byte flipped inside IDAT is rejected by the CRC
  check (`PNG chunk b'IDAT' has a bad CRC`).
- The rendered image was visually reviewed: header names
  "SUNDAY, 29 NOVEMBER 2026", all six headlines, summaries and sources
  are legible at full size and at ~300 px.
