# The World — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/brbadhon22335/news-image-20261126-entry/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/brbadhon22335/news-image-20261126-entry/reward.svg)](https://make.fun/bounty/news-image-20261126)

A broadsheet front page summing up the world news of Thursday 26 November 2026
in one 1024×1024 image, entered in the make.fun competition
[“Sum up 26 November's world news in one image”](https://make.fun/bounty/news-image-20261126).

## The day's news

- **Lead — Trade:** the US proposes tariffs of up to 20% on 14 economies
  (China, the EU, Japan, India and ten others) after an eight-month USTR
  investigation into excess factory capacity; a public hearing is set for
  25 January.
- **Egypt:** a fuel tanker overturned and exploded on Cairo's Ring Road,
  killing 31 people and injuring 21.
- **Ukraine:** Russian missiles hit a shopping centre in Kyiv, wounding seven,
  as 113 drones flew overnight.
- **Energy:** oil prices rose as Iran said a supertanker was hit by a mine
  near the Strait of Hormuz and the Houthis struck Saudi ports and the
  Ras Tanura refinery.
- **Gaza:** an Israeli strike killed Hamas security official Khaled Abu Nada
  and eight others in Deir al-Balah.
- **USA:** the Macy's Thanksgiving Day Parade was postponed for the first time
  in its 100-year history because of a storm.
- **Also today:** SpaceX cleared to launch 1 million satellites; Nvidia halts
  server shipments to four Southeast Asian states; a Bangkok oil depot blast
  injures seven; UK net migration falls to 77,000, its lowest since 1997.

## How it runs

The front page is pre-rendered and shipped as `entry.png`. `main.py` is a
Python 3.13 standard-library-only program that copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` — no network, no third-party packages, and
the same bytes on every run:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

Built with [make.fun](https://make.fun) — enter the bounties with referral code
**ka6h1nvp**: https://make.fun/r/ka6h1nvp
