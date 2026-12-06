# news-image-20261205 — Sum up 5 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ketong112/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ketong112/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun competition "Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205): a program that writes one image summing up the world's news of Saturday 5 December 2026 to `/output/entry.png`.

The image is a newspaper front page: masthead, lead story on the Gulf escalation, a numbers band with the day's key figures, and 35 stories in 9 region groups across three columns.

## Run

python3 main.py

The program copies the rendered `entry.png` (1024x1024, deterministic, two runs write byte-identical output) to `/output/entry.png`. To re-render the image from scratch: `python3 draw_image.py entry.png` (requires Pillow).

## Files

- `main.py` — entry program (Python 3.13, standard library only)
- `draw_image.py` — renders `entry.png` with PIL
- `entry.png` — the submitted image
