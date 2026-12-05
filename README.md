# The World in One Day — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Eric-cc345/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Eric-cc345/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Local entry prepared for the make.fun bounty
"Sum up 4 December's world news in one image"
(https://make.fun/bounty/news-image-20261204, $100, ends
2026-12-06 08:00 Asia/Shanghai / 2026-12-06 00:00 UTC).
**Not submitted.** Prepared locally for the owner's confirmation first.

## Design

A broadsheet-style front page, 1024×1024 PNG:

- Masthead with the date (Friday 4 December 2026), story and region counts.
- Three lead panels with the day's biggest numbers: 62 dead in Papua,
  a Gaza international force in 30–60 days, 5 killed at Sarov.
- Fifteen further story cards grouped/coloured by region (Europe,
  Middle East, Asia-Pacific, Americas, Africa, United States, Global),
  each with a headline and a 2–4 line factual summary — 18 stories total.
- A "day in numbers" strip and a source line at the foot.

Every fact on the image was checked against reporting published on
4 December 2026 (some events occurred late on 3 December and were the
4 December news). No invented figures; disputed claims are labelled
as disputed (e.g. the Saudi-base deaths, the alleged transcript).

## Files

- `main.py` — the entry program (Python 3, standard library only).
  Copies the bundled `entry.png` to `/output/entry.png`
  (locally, if `/output` does not exist, to `./output/entry.png`).
  No network, no randomness: repeated runs write identical bytes.
- `entry.png` — the 1024×1024 image (under the 1 MiB limit).
- `make_image.py` — authoring script that rendered `entry.png`
  (Pillow + DejaVu fonts on the authoring machine; not needed to run
  the entry).
- `LICENSE` — MIT (OSI-approved).

## Run and verify

```sh
python3 main.py
sha256sum output/entry.png   # local run
python3 main.py
sha256sum output/entry.png   # must be identical
python3 -c "from PIL import Image; im=Image.open('output/entry.png'); print(im.size, im.format)"
ls -l output/entry.png       # must be <= 1048576 bytes
```

## Sources (checked 2026-12-06, reporting dated 4 December 2026)

- Papua unrest, 62 dead / 69 injured / 11,111 displaced (AP/Reuters):
  https://www.aljazeera.com/news/2026/12/4/indonesian-police-report-at-least-62-people-killed-in-papua-unrest
  https://asia.nikkei.com/spotlight/society/at-least-62-killed-in-indonesia-s-papua-riots-police-say
- Gaza international force in 30–60 days, up to 500 troops (AP):
  https://www.arabnews.com/middle-east/board-of-peace-head-international-force-could-enter-gaza-in-a-month-3015275
  https://www.dawn.com/news/2048905
- Sarov blast, 5 killed, no radiation leak (AP, via world-news roundup):
  https://www.justsecurity.org/166927/early-edition-december-4-2026/
- Alleged Macron–Burnham transcript, ambassadors summoned (AFP):
  https://www.aljazeera.com/news/2026/12/4/uk-france-ambassadors-summoned-by-russia-after-fake-call-what-we-know
  https://www.arabnews.com/world/uk-top-diplomat-slams-desperate-russia-tactics-over-burnham-macron-call-nonsense-3015189
- Eisenkot coalition deadline (Times of Israel / Jerusalem Post):
  https://www.timesofisrael.com/eisenkot-im-trying-for-broad-coalition-will-set-up-emergency-government-if-needed/
  https://www.jpost.com/israel-news/politics-and-diplomacy/article-917138
- Syrian officers killed at Saudi base, cause disputed (AP/Reuters):
  https://www.channelnewsasia.com/world/saudi-arabia-yemen-houthis-strike-navy-commander-6603426
- Philippines VP Duterte impeachment testimony (Philstar / Al Jazeera):
  https://www.philstar.com/headlines/2026/12/04/2574399/vp-sara-duterte-testifies-own-impeachment-trial
  https://www.aljazeera.com/amp/news/2026/12/4/philippine-vp-duterte-blasts-persecution-at-impeachment-trial
- Strongest El Niño on record (Reuters / WMO):
  https://www.reuters.com/business/environment/supersized-el-nio-persist-into-2027-prolonging-extreme-weather-risk-wmo-says-2026-12-03/
- González returns to Venezuela from exile (AP):
  https://www.whro.org/2026-12-04/edmundo-gonzalez-venezuelas-election-winner-returns-from-exile-in-spain
- Haiti / Salvadoran forces retake Carrefour sites (Reuters):
  https://www.aljazeera.com/news/2026/12/4/salvadoran-troops-in-haiti-seize-critical-infrastructure-from-gangs
- Canada to miss climate target (AP):
  https://www.scmp.com/news/world/united-states-canada/article/3376788/carney-concedes-canada-will-miss-climate-targets-shifts-investment-led-plan
- Congo fighting a year after peace deal (AP):
  https://dailyfoxnews.com/news/100530/congo-conflict-persists-after-failed-us-led-peace-deal
- France returns 'human zoo' remains after 134 years (AP/Guardian):
  https://www.scmp.com/news/world/americas/article/3376812/after-134-years-france-returns-remains-people-kept-animals-paris-human-zoo
- EU preliminary finding on Meta scam ads:
  https://www.medianama.com/2026/12/223-meta-eu-regulator-preliminary-finding/
- Nvidia Huang Senate hearing / chip smuggling admission (Reuters):
  https://www.channelnewsasia.com/world/five-takeaways-nvidia-jensen-huang-us-senate-hearing-6603681
- Bolton sentenced to six months (CNN):
  https://www.cnn.com/2026/12/04/politics/john-bolton-sentencing?cid=external-feeds_iluminar_meta
- Billionaires 3,302 / $19.7tn (UBS via AP):
  https://phys.org/news/2026-12-billionaires-surges-wealth-trillion.html
- UN nuclear-ban review, human control over AI (AP):
  https://www.timesofisrael.com/un-conference-urges-nuclear-nations-to-ensure-human-control-of-weapons-warns-of-ai-use/

## Before any submission (not done here)

- Owner confirmation.
- A public GitHub repository owned by the owner's account (created
  after the competition opened) or a source bundle, containing
  `main.py` + `entry.png` + `LICENSE`.
- The AI coding-agent transcripts of the sessions that built it,
  uploaded with the submission (not fabricated; to be supplied from
  the real session records at submission time).
