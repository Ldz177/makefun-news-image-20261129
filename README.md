[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Ldz177/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Ldz177/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# Sum up 29 November's world news in one image

make.fun bounty: https://make.fun/bounty/news-image-20261129
$100 total · 50 places paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
Deadline: Tue 1 Dec 2026, 00:00 UTC (= 08:00 Beijing).

## The image

`news.png` — 1024×1024 PNG, 139,613 bytes (under the 1 MiB limit).
A newspaper-style front page: header "Sunday, 29 November 2026" plus
six numbered stories in a 2×3 grid, each with a topic tag, a headline
and a 2–4 line summary, with sources in the footer. The AI judge has
no news feed, so the image is fully self-contained — date, headlines
and facts are all printed on it.

The six stories (all reported on Sunday 29 Nov 2026):

1. **Spain votes** — People's Party wins the most seats but falls short
   of a majority; far-right Vox eyes a coalition as Sánchez's rule ends.
2. **Ukraine** — Zelensky says Kyiv is willing to halt fighting along
   the contact line to open talks with Russia, a "very large compromise".
3. **Gulf on edge** — Iran says the Strait of Hormuz stays closed; a US
   drone hit an Iranian fishing boat. Saudi Arabia intercepts a missile
   aimed at Riyadh; Pakistan sends troops to the kingdom.
4. **Gaza** — Israeli strikes kill Palestinians in Gaza, among them two
   Médecins Sans Frontières staff. Eight nations urge Palestinian
   elections in early 2027.
5. **US economy** — United Fidelity Bank seized, the biggest US bank
   failure since 2024; 22 branches taken over by First Citizens Bank.
6. **Disaster** — Magnitude 6.2 earthquake strikes Russia's Kamchatka
   Peninsula.

Sources checked: Anadolu Agency, SCMP, NDTV, Interfax-Ukraine
(via TIMAB daily). Why these six: they cover the day's biggest
election, the biggest war-diplomacy move, the sharpest regional
escalation, the Gaza toll, the biggest US business story and the
day's major natural disaster — six different regions and topics,
so the judge can see the whole day at a glance.

## Files

- `main.py` — the submitted program (Python 3, stdlib only). Copies
  the bundled `news.png` to `/output/entry.png`. No network, no clock,
  no randomness: two runs write identical bytes (verified by sha256).
- `news.png` — the final image (the deliverable).
- `generate.py` — the build-time generator (needs Pillow). Rebuilds
  `news.png` from the fixed story list; run it to regenerate.
- `output/entry.png` — only if `/output` is not writable locally; in
  the make.fun sandbox `main.py` writes to `/output/entry.png`.

## Run

```sh
python3 generate.py   # rebuild news.png (needs Pillow)
python3 main.py       # writes output/entry.png (or /output/entry.png)
```

## Still needed to submit (not done here)

1. A **public GitHub repo** owned by the submitter's GitHub account,
   created after the competition opened, under an OSI-approved
   license (MIT `LICENSE` included), with `main.py`, `news.png`,
   `generate.py` and this README at its root.
2. The **AI coding-agent transcripts** of the sessions that built it,
   uploaded with the submission (make.fun requires the bundle).
3. Submit on make.fun before **1 Dec 2026 00:00 UTC / 08:00 Beijing** —
   a make.fun account + Solana payout wallet are needed for that step,
   and the submitter must claim any winnings from the escrow.
4. Nothing was submitted, no account was created, no money was paid
   while building this.
