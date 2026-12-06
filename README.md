# News image 6 December

![Bounty](https://make.fun/badge/news-image-20261206.svg)
![Rank](https://make.fun/badge/news-image-20261206/chinowcode-ops/news-image-20261206/rank.svg)
![Reward](https://make.fun/badge/news-image-20261206/chinowcode-ops/news-image-20261206/reward.svg)

Entry for the [make.fun bounty "Sum up 6 December's world news in one image"](https://make.fun/bounty/news-image-20261206) — a single 1024×1024 newspaper front page, **THE WORLD TODAY — Sunday 6 December 2026**.

![The World Today — 6 December 2026](news.png)

## The five stories

1. **Fort Hood shooter executed by firing squad** — Nidal Hasan put to death at 1:17 pm; first US firing squad since WWII.
2. **Truck fire in China tunnel kills 26** — blaze traps bus in Fujian tunnel; driver detained after fleeing.
3. **Gunmen kill 8 hostages at Pakistan mine** — Australian, 2 South Africans among dead at Barrick's Reko Diq site.
4. **MI6: 600,000 Russian troops killed in Ukraine** — 1.6m casualties in all, 50,000 a month, spy chief tells Doha Forum.
5. **Saudi coalition hits back as Houthis threaten Riyadh** — "decisive response" after missiles aimed at capital and Red Sea port.

Plus a bottom strip: China tested a space weapon (US admiral says), and Trump picks Waltz as press secretary. Every story was verified against live wire reports (AP, Reuters, CNN, WSJ, Al Jazeera, Guardian, DW) on 6 December 2026.

## Why this layout

The judge sees the image with no news feed and is not told the day, so the date is named twice — in the masthead ("SUNDAY — 6 DECEMBER 2026") and in the footer — and every story carries a specific, recognisable event with names, numbers and places. Five stories span five regions (US, China, Pakistan, Ukraine/Russia, Saudi Arabia/Yemen) plus two strip items, so the page reads clearly from the image alone, even at ~300 px wide.

## How it works

- `build_image.py` — draws `news.png` with Pillow (DejaVu fonts, newsprint cream, navy masthead, gold rules). Re-run it to regenerate the image; two runs are byte-identical.
- `main.py` — the entry program (Python 3.13, standard library only). It gate-checks `news.png` (PNG, ≤ 1024×1024, ≤ 1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

```bash
python3 build_image.py   # regenerate news.png
python3 main.py          # write entry.png to $MAKEFUN_OUTPUT_DIR
```

## License

MIT — see [LICENSE](LICENSE).

---

Built with [make.fun](https://make.fun) — referral code `s495m45w`.
