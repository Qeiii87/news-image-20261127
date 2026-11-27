# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Qeiii87/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Qeiii87/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

The World in One Day - 27 November 2026: a front page of the day's world news, drawn pixel by pixel by `draw_image.py` (Pillow, no photos, no network) and handed in by `main.ts` (Node 22, standard library only). Lead story: Iranian drones strike an air-defence station in Kuwait, killing two Italian technicians — Italy and Kuwait blame Iran, Tehran denies any role. Also in the day: a refinery fire injures nine in Bangkok, Hamas weighs its reply after 10 are killed in Gaza, UK net migration falls to its lowest since 1997, New Zealand's final election count is due, a Thanksgiving storm wrecks US travel and postpones the Macy's parade, and Gukesh and Sindarov draw Game 3 of the World Chess Championship.

![The World in One Day - 27 November 2026](entry.png)

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

The program writes `entry.png` (1024x1024, under 1 MiB). It uses no network, no clock and no randomness: two runs write byte-identical PNGs. To redraw the image from scratch: `python3 draw_image.py`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6yb92059&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
