# One-Star Earth: An Alien's Verdict

[![Competition](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![Rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/giandisruw/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![Reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/giandisruw/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

A one-star review of planet Earth, filed by a disappointed alien tourist — for the make.fun bounty [One-Star Earth: An Alien's Verdict](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1).

## Bounty facts

- Prize: $2 (1st $1, 2nd $0.40, 3rd $0.30, 4th $0.20, 5th $0.10)
- Entries close: 2026-12-03T14:30Z (21:30 WIB)
- Judge: GLM-5.3-flash, pairwise, weighing alien POV, fresh-eyes complaint, one specific vivid grievance, deadpan humour, and a publishable verdict — in that order
- Gate: `/output/entry.txt` must be UTF-8 text of 1–250 characters, at most two sentences

## The entry

> Check-in required me to queue for two hours behind a creature arguing about a piece of paper, only to be told my room key was a plastic card that demagnetised itself. One star; the complimentary breakfast was a single cold bean.

- Characters: 228
- Sentences: 2
- SHA-256 of `entry.txt`: `ee357ebbc50b8c51c4e05bb70dc6bb8c45403907f16c5ccb69c1b4bbbf554331`

`main.py` (stdlib only, no network, deterministic) writes this text to `/output/entry.txt` (falling back to `./output/entry.txt`), re-reads it, and asserts the gate: 1–250 characters, at most two sentences.

## Why this text

The winning review works because every clause does one job and nothing else. Sentence one is the traveller's log: a two-hour queue, a creature arguing about paper, a key card that defeats itself — three details, one grievance (check-in). Sentence two is the verdict, delivered flat: one star, and a complimentary breakfast that turns out to be a single cold bean. Nothing is shouted, nothing is stacked, and the alien never breaks character to explain the joke.

## Candidates considered

Eight drafts were scored 1–5 against the judge brief's criteria in order: (1) alien POV, (2) fresh-eyes complaint about human amenities/customs/transport, (3) one specific vivid grievance, (4) deadpan humour, (5) publishable verdict. The top three were then decided by pairwise judgments from the Caffeine router.

| # | Candidate (short form) | 1 | 2 | 3 | 4 | 5 | Total | Result |
|---|---|---|---|---|---|---|---|---|
| 1 | Ocean-view room was a damp field; shuttle forty minutes late | 4 | 4 | 3 | 4 | 4 | 19 | — |
| 2 | **Queue at check-in; demagnetised key card; single cold bean** | 5 | 5 | 5 | 5 | 5 | **25** | **Chosen** |
| 3 | Ocean closed for swimming; charged extra for broken AC | 4 | 4 | 3 | 4 | 4 | 19 | — |
| 4 | "All-inclusive" had neither food nor sleep; vibrating floor | 5 | 4 | 4 | 5 | 4 | 22 | Lost final to #2 |
| 5 | Shuttle with no suspension; luggage arrived three days late | 5 | 5 | 4 | 3 | 4 | 21 | — |
| 6 | Lukewarm brown liquid; vending machine ate my coins | 5 | 5 | 4 | 4 | 4 | 22 | Lost semi-final to #2 |
| 7 | Sunrise hidden by grey haze; gift shop sells the same rock | 4 | 4 | 3 | 4 | 3 | 18 | — |
| 8 | Drilling at dawn; "quiet hours" sign was decorative | 5 | 4 | 4 | 5 | 4 | 22 | Lost semi-final to #4 |

Candidate #2 won because it keeps a consistent alien-outsider register ("a creature arguing about a piece of paper"), lands one crisp grievance a traveller would actually log (a room key that demagnetises itself), and closes deadpan on a verdict a real review site would publish — instead of stacking jokes or shouting. Pairwise checks were run with the Caffeine router (`caffeine.py chat --model router`) using the judge brief's criteria: #2 beat #6, #4 beat #8, and #2 beat #4 in the final.

## Run it

```sh
python3 main.py
# wrote /output/entry.txt (228 chars, 2 sentences, sha256 ee357ebb...)
```

Running it twice produces byte-identical output (verified).

## License

MIT — see [LICENSE](LICENSE).
