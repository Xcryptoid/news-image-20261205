[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Xcryptoid/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Xcryptoid/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# News Image, 5 December 2026

One image that sums up the world's news of Saturday 5 December 2026: a
one-page newspaper with a masthead naming the day, a drawn world map with
numbered markers, and six drawn-scene panels for the day's biggest stories.

The stories, all of which happened or were first reported on 5 December 2026:

1. **Bitcoin in freefall** — Bitcoin crashes to about $41,500, its lowest
   since January 2024, down 30% in 45 hours as $3.7bn of bets are wiped out.
2. **Fire at Hormuz** — Two tankers burn off the UAE after attacks near the
   Strait of Hormuz; a US F-16 crashes and its pilot is rescued.
3. **Mine hostages in Pakistan** — Militants storm the Reko Diq copper-gold
   mine in Balochistan: five killed and about 30 hostages taken.
4. **Tunnel fire kills 26** — A truck fire in a Fujian expressway tunnel
   kills 26 people, Chinese state media report.
5. **Blast at Sarov** — An explosion at Russia's nuclear research centre
   kills five; officials say no radiation leaked.
6. **Gambia votes** — Gambians vote for president as Barrow seeks a third
   term, ballots cast with marbles.

Also today: US employers cut 6,000 jobs in November; Russian strikes kill
four in Kyiv; the UN says this El Niño is the strongest on record; the Fort
Hood gunman faces execution; John Bolton is jailed for six months; 23
migrants die off Tunisia; Gaza camps flood.

Sources checked on 5 December 2026: AP, Reuters, The Wall Street Journal,
CNN, BBC, Euronews, BitKan, CoinDesk.

## How it runs

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` beside it to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`
outside the grader):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The image is 1024 by 1024 pixels and under 1 MiB, within the gate's limits.
