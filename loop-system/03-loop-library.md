# 03. Loop library: the shared language

Every person and agent describes loops with the same words. These words are also the fields of the loop map
(`*.loopmap.json`), so the validator can read them.

---

## 1. The three engines (`engine`)
| Engine | The viewer... | How to build it | Example |
|---|---|---|---|
| **curiosity** | knows something is missing | Show the outcome or a hint first, hide how or why. Name a thing without explaining it. | "He built it in a weekend. Then it sat unused for 8 months." |
| **suspense** | knows what's at stake, the outcome is pending | Show the setup and the risk, hold back the result | "If this demo crashes, the deal is off. He hits enter." |
| **desire** (ads) | wants the result for themselves | Show the result vividly and make it feel reachable | "I'd forgotten what sleeping straight through felt like." |

**Surprise is not a loop.** The viewer doesn't know there's a gap. Use it as a **closing move** (a twist) that
resets attention and opens the next loop.

## 2. Ranks (`rank`)
- **mega**: the one question that frames the whole video. Exactly one per video.
- **major**: carries a section (5-20s in short-form).
- **mini**: a quick tease and payoff (2-8s). Keeps the rhythm between majors.

## 3. Scales: loops at four sizes
| Scale | Lives in | Example | Where it's designed |
|---|---|---|---|
| **Micro** | one sentence or cut (under 3s) | "It wasn't the code. **But**...", cutting right before the answer | Stage 3 script, Stage 4 edit |
| **Video** | the loop chain of one video | mega + majors + minis | Stage 3 loop map |
| **Series / channel** | across videos (`layer: series`) | "Part 2 tomorrow", "Day 12/30", recurring formats, running questions | `06-content-and-clips-playbook.md` section 4 |
| **Funnel** (ads) | ad → landing page → product | The page's headline continues and closes the ad's exact promise | `05-ads-playbook.md` section 5 |

## 4. Loop types (`type`)
| Type | Engine | What it is | Template | Best layers | Watch out |
|---|---|---|---|---|---|
| `contradiction` | curiosity | Two facts that shouldn't both be true | "I sleep 8 hours. I'm still exhausted." | words, text | Both facts must be true |
| `withheld_noun` | curiosity | Name something without saying what it is | "...because of **one setting** nobody changes." | words | Reveal within ~20s on short-form |
| `mystery` | curiosity | An unexplained event or result | "Most of these apps never launch. Why?" | words, visual | Must be specific |
| `flash_forward` | curiosity | Show the ending first, then rewind | "This is him crying at the airport. 72 hours earlier..." | visual, edit | The ending shown must really happen |
| `stakes` | suspense | Something can be won or lost | "If Dad finds out, he loses everything." | words | Real stakes, not fake drama |
| `countdown` | curiosity | A list or count with the best last | "Three changes. The third surprised me." | text, words | Deliver the best one last |
| `promise` | curiosity | Explicitly promise a payoff | "Stay for the last one, it's the one that worked." | words | Use rarely. Must over-deliver. |
| `visual_tease` | curiosity/suspense | Hidden, blurred, half-shown, slow push-in, music riser | Covered "after" photo, music thinning before a reveal | visual, audio, edit | Before/after rules for weight loss and health ads |
| `character` | curiosity | A person appears and isn't explained | "...that's when the guy in the red jacket showed up." | words, visual | Pay it off |
| `question_caption` | curiosity | The question written on screen | Top caption: "Why did this almost fail?" | text | Prefer statements with a missing piece |
| `progress` | suspense | Visible unfinished sequence | "1/3", "Night 1 ... Night 21", progress bar | text, visual | Uses the urge to finish |
| `problem` | suspense | A problem the viewer recognizes | Ads: "For two years I woke up at 3am." | words | Ads: first person or general, never "Are you..." |
| `wrong_cause` | curiosity | Rule out what the viewer assumes | "It wasn't coffee. Or screens. Or melatonin." | words | Each ruled-out cause must be true for the speaker |
| `mechanism` | curiosity | Why/how it really works, name held back | "It came down to one thing my evenings were missing." | words | The mechanism must be substantiated |
| `demo` | suspense | Show it working, result last | "Watch. I paste the link..." | visual, edit | Never a faked or sped-up-to-mislead demo |
| `proof` | suspense | Evidence revealed in steps | "Week before... and week three." | visual, text | Real data only, typical results |
| `objection` | curiosity | Voice the doubt, then answer it | "'Won't it make me groggy?'" | words | Answer honestly |
| `price` | curiosity | Value before price | "It costs less than you'd think." | words, text | Real price on publish day |
| `offer` | desire | Deal, bonus, guarantee, deadline | "30-day money-back guarantee." | text, words | Only real deadlines and real terms |
| `identity` | desire/curiosity | "People like us..." | Content: "If you build with AI..." | words | Ads: no personal attributes (health, finances...) |
| `desire` | desire | The result, with only the product closing it | "I'd forgotten what a full night felt like." | words, visual | The only loop an ad may leave open |
| `rewatch` | curiosity | Last line flows into the first | Ends "...and that's exactly why" → starts "He quit his job" | words, edit | Must make sense on the second watch |
| `series` | curiosity | Opens the next video | "Part 2: what happened on launch day." | series | Post part 2 on time |

## 5. Closing moves (`close_type`)
- `answer`: a clean, direct answer.
- `twist`: the answer reveals something unexpected and opens the next loop (surprise used as a close).
- `partial`: answers part of it and deepens the rest.
- `callback`: pays off a detail planted earlier (rewards attention, invites rewatching).
- `product`: ads only. The product is revealed as the answer.
- `reveal`: a visual or audio resolution (the cover comes off, the beat drops).

## 6. Micro devices (sentence- and cut-level)
- **BUT / SO, never "and then".** "But" opens a loop, "so" moves to the consequence.
- **Cut before the answer.** End a shot on the question, start the next shot on the answer.
- **J-cut.** Let the next line start under the current shot.
- **The held breath.** A short real pause before the reveal (never fake it in clips).
- **Pronoun withholding.** "She" / "it" / "this" before the name. Reveal within seconds.
- **The "here's the thing" pivot.** It tells the viewer an answer is coming.

## 7. Loop map fields (`*.loopmap.json`)
| Field | Required | Meaning |
|---|---|---|
| `id` | yes | L1, A1... unique |
| `rank` | yes | mega / major / mini |
| `engine` | yes | curiosity / suspense / desire |
| `type` | yes | one of the types above |
| `layer` | yes | words / visual / audio / edit / text / packaging / series |
| `question` | yes | The viewer's question, in their words |
| `open` | yes | Second it opens (final edit time) |
| `close` | yes | Second it closes, or `null` if still open at the end (desire, rewatch, series) |
| `close_type` | if closed | answer / twist / partial / callback / product / reveal |
| `promise` | yes | 1-5: how much it promises |
| `payoff` | if closed | 1-5: how good the answer is (must be ≥ promise) |
| `stakes` | yes | 1-5: how much it matters (should rise) |
| `source` | clips, spoken loops | Timestamp in the original ("SRC 14:02-14:06") |
| `claim` | if it states a fact or result | `{"text": "...", "evidence": "where the proof is"}` |

Video-level `meta`: `title`, `mode` (clip/content/ad), `profile`, `duration`, `audience`, `desire`,
and for ads `awareness`, `brand_first_at`, `product_reveal_at`. Optional `copy` (caption, headline) gets checked
for risky wording. `beats` list the lines and shots. Template: `templates/loopmap.template.json`.

## 8. Loop Strength Score (for mining candidates in Stage 2)
Score each candidate moment or idea from 1 to 5 on:
- **R, Relevance**: does this viewer care?
- **S, Specificity**: is exactly one clear detail held back?
- **C, Credibility**: will they believe the payoff, and is it true?
- **P, Payoff exists**: yes or no. Do we actually have the answer (in the source, or as a real proof asset)?

**LS = (R + S + C) / 1.5 if P = yes, else 0** (a 0-10 scale).
- 8-10: mega candidate
- 6-7.9: major
- 4-5.9: mini
- under 4: drop it
