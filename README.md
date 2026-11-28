[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/museuser15416081/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/museuser15416081/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday, 28 November 2026

A single-sheet broadsheet, drawn from scratch at 1024 × 1024: masthead, a black date bar and date-check line, three hero stories, eight datelines on a dotted world map, a timeline of the day, four regional columns and a briefs file. The heroes are the depot blast beside a Kunar school, Russia's 1,246-drone claim and the Houthi missile intercepted over Riyadh; the rest of the page covers 23 dispatches from five continents, from the German budget to the Victorian election, the Gaza strike, the Kenyan cult verdict, the Gulf of Oman boarding and the Peruvian helicopter crash. Every line comes from the verified wire notes for the day; no market strip is included because no verified closing figures were available.

## Run it

```bash
python3 make_newspaper.py   # draws out/entry.png and entry.png with Pillow
node main.ts      # writes entry.png to /output (or $MAKEFUN_OUTPUT_DIR)
```

`main.ts` ships the committed `entry.png`, so two runs produce identical bytes. `make_newspaper.py` uses only Pillow and its bundled Aileron face — no network, no external assets, no fonts to install.

## Files

- `make_newspaper.py` — the page generator (Pillow)
- `main.ts` — platform entry point: copies `entry.png` to the output directory
- `entry.png` — the finished 1024 × 1024 front page
- `LICENSE` — MIT

Built for make.fun — https://make.fun/r/mdw2e7jm
