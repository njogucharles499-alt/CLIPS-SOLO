# Post-mortem: <title>

Save as `projects/<YYYY-MM-DD>-<slug>/postmortem.md`, 48-72 hours after posting (Stage 7, `07-measurement-and-learning.md`).

## 1. Numbers
| Metric | Value | Our baseline | Note |
|---|---|---|---|
| Views (and engaged views on Shorts) | | | |
| Hook rate (Meta 3s plays / impressions; TikTok 2s views / impressions) | | | |
| Hold rate (Meta ThruPlays / 3s plays; TikTok 6s / 2s views) | | | |
| Average watch % / average view duration | | | |
| Completion / rewatch | | | |
| CTR / conversion (ads) | | | |
| Comments that ask or answer a loop question | | | |

## 2. Retention curve vs loop map
Put the retention drops and spikes next to the loop events in `<slug>.loopmap.json`:

| Time | What the curve does | Loop event at that time | Diagnosis (07, section 2) |
|---|---|---|---|
| 0-3s | | hook loop opens | |
| | | | |

## 3. What worked / what failed
- **Strongest loop** (spike, flat curve, comments):
- **Weakest moment** (biggest drop) and the loop rule it broke:
- **Did every payoff land?** (comments saying "clickbait", "where's the part about...")

## 4. Lesson
One sentence, in the form: "When we <did X> at <moment>, <metric> <changed by Y> because <loop reason>."

## 5. Log it
- [ ] Added a row to `loop-system/learnings.md`
- [ ] If this lesson has now shown up in 3+ videos: propose a rule or threshold change (see `07`, section 4)
