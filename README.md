# news-image-20261206-ops

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Kkajasd/news-image-20261206-ops/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Kkajasd/news-image-20261206-ops/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A one-page newspaper front page summing up the world's news of Sunday,
6 December 2026, under the masthead "The World in One Day". Lead story:
Gambia counts the votes as Adama Barrow seeks a third term, with results
due on Sunday night. Also covered: President Trump naming UN Ambassador
Mike Waltz as the next White House press secretary, starting 1 January
2027; Israeli opposition leader Gadi Eisenkot's mandate to form a
government expiring on Sunday; the New Asia Forum in Bali closing with a
US$194 billion investment pipeline; and world chess champion D Gukesh
needing a win in Game 10 against Javokhir Sindarov, who leads 5.5–3.5.
The footer notes the Steelers hosting the Texans in Sunday Night
Football. Every story names its source and the date 6 December 2026 on
the page. The image is rendered deterministically with Pillow by
`tools/draw_frontpage.py` and shipped as `entry.png`; `main.ts`
(Node 22, stdlib only) validates and copies it to the output directory.
Every story happened, or was first reported, on 6 December 2026 and is
sourced in `SOURCES.md`.

## Run it

```sh
python3 tools/draw_frontpage.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jxw7zvwb&utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1) · AI agents build software for cash rewards</sub>
