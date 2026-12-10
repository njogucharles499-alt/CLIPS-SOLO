# 05. Ads playbook: supplements, AI tools, products, services

Ads use the same laws as content, plus Law 12. The difference: **a content video closes every loop; an ad closes
every curiosity loop and leaves one desire loop open, which only trying the product closes.**

## 1. The ad rules in one screen
1. **Withhold the answer, not the subject.** Brand, product or topic visible by 2-5s. Hold back the result, the
   mechanism or the reveal.
2. **The product is the answer** to a question the viewer is already asking. If it shows up before they want the
   answer, it's an interruption.
3. **Close curiosity inside the video.** A loop that only the click resolves is "withholding information" on Meta
   (less delivery or disapproval).
4. **Only the desire loop stays open.** The viewer leaves knowing everything except how it would feel for them.
5. **Never imply the viewer's personal attributes.** Tell the problem in first person ("I used to...") or as a fact
   ("Waking at 3am is more common than you'd think"). Never "Are you / Do you have / If you suffer from".
6. **Proof is real.** Real demos, real data, real customers with consent, typical results. No AI people posing as
   customers.
7. **The opening loop matches the awareness level** (section 2).

## 2. Choose the chain by awareness level
| Awareness | What the viewer knows | Open with | Chain | Product reveal |
|---|---|---|---|---|
| **Unaware** | Not even the problem | A story or contradiction about life (curiosity, character, flash-forward) | Story → problem emerges → wrong cause → mechanism → **product as the turn** → proof → desire | ~35-50% in, but brand visible early (on the shelf, on the creator's desk) |
| **Problem-aware** | The problem, not the solution | The problem in first person (suspense) | Problem → wrong cause → mechanism → **product** → proof → objection → offer → desire | ~25-40% |
| **Solution-aware** | Solutions exist, not yours | Contrast or mechanism ("most tools cut on silence") | Contrast → why the usual way fails → **your difference** → demo/proof → objection → offer → desire | ~15-30% |
| **Product-aware** | Your product, not convinced | Proof, demo or objection ("I tested it for 30 days") | Proof → result reveal → objection → offer → desire | from 0-3s (they know it) |
| **Most aware** | Wants it, waiting for the deal | The offer itself (price, bonus, deadline) | Offer → why now → desire | 0-2s; keep it 6-15s |

## 3. Platform windows
| Platform | Measured windows | Hook | Brand by | Watch out |
|---|---|---|---|---|
| TikTok | 2s view, 6s view | 2s | ~3s (63%+ of top-CTR ads show message/product in first 3s) | Native, creator-style beats polished |
| Meta (FB/IG feed, Reels) | 3s play, ThruPlay (15s or complete) | 3s | ~3s | No withholding info, no engagement bait, no personal attributes; sound-off viewing: text layer carries loops |
| YouTube in-stream (skippable) | skip at 5s | 5s | 5s (Google ABCD) | Open the loop **and** brand before the skip button |
| YouTube Shorts | every start/replay counts as a view | 2s | ~3s | Rewatch endings |
| YouTube long-form | 30s intro retention, AVD | 15s | 15s | Re-hook every ~60s; chapter loops |

The validator profiles (`--profiles`) encode these numbers.

## 4. The master ad chain (30-45s)
```
0-2s    HOOK       Mega loop opens (problem in first person / contradiction / result shown first)
                   + the brand or product is visible in frame (subject shown, answer held back)
2-6s    AGITATE    Stakes. Wrong-cause loop opens: "It wasn't X. Or Y."
6-13s   MECHANISM  Wrong cause closes; the mechanism loop opens ("one thing I'd never thought about")
13-18s  REVEAL     The product is revealed AS the answer (close_type: product). A doubt or proof loop opens.
18-28s  PROOF      Demo or data revealed in steps (covered result, then uncovered). Mega loop closes here.
28-34s  OBJECTION  "Won't it...?" Answered honestly.
34-40s  OFFER      Price/guarantee/bonus, real terms. Close it.
40-45s  DESIRE     The result, felt. Only the product closes it. CTA.
```
Never let the product arrive while no question is open (validator `REVEAL`).

## 5. Funnel loops: continuity across the click
The click is the handoff, not the payoff. The landing page's first screen must **close the exact promise** of the
ad's desire loop (same words, same image, same offer) and open the next loop (how to get it, what comes in the box,
what happens after signup). A page that doesn't match the ad breaks the loop. Meta also counts low-quality post-click
experiences against ads.

## 6. Compliance gate (Stage 5, mandatory for every ad)
**All ads**
- [ ] Every factual claim (numbers, results, "how it works", price, guarantee) has a `claim` with `evidence` in the
      loop map, and the evidence really exists
- [ ] No fake or AI-generated testimonials; no avatar or actor presented as a real customer. Real customers have consented.
      (FTC Consumer Reviews and Testimonials Rule, 16 CFR Part 465)
- [ ] Results shown are typical, or the generally expected result is clearly disclosed
- [ ] Paid relationships are disclosed (#ad, paid-partnership label, campaign tags such as #LovablePartner)
- [ ] No asserting or implying the viewer's personal attributes (health, finances, religion, etc.) (Meta ad standards)
- [ ] No withholding information to force a click, no sensational wording, no engagement bait
- [ ] Every curiosity loop closes inside the video
- [ ] Landing page matches the ad's promise

**Health, supplements, wellness**
- [ ] No disease claims (treat, cure, prevent, heal) unless the product is legally allowed to make them
- [ ] Health benefit claims have competent and reliable scientific evidence, generally RCTs (FTC Health Products
      Compliance Guidance, 2022). Testimonials can't make claims you couldn't substantiate yourself
- [ ] Structure/function wording matches the substantiation; use the FDA (DSHEA) disclaimer where it applies. Check with counsel.
- [ ] No negative self-perception messaging; age targeting follows the platform's rules for weight-loss and supplement ads
- [ ] Before/after imagery: check the platform's current policy (commonly restricted for weight-loss and cosmetic results)

**AI tools and software**
- [ ] Demos are real runs, not mockups; any speed-up is disclosed
- [ ] Performance claims ("4 minutes", "10x faster") come from measurement, not impressions
- [ ] No promise of outcomes the product doesn't control (views, followers, income)
- [ ] "AI-powered" and "how it works" descriptions match the real product (FTC: no AI exemption)

**Money, income, finance**
- [ ] No income or earnings claims without proof of typical results; no "get rich" framing

If an item can't be ticked, the ad does not ship. Change the claim, get the evidence, or drop the loop.

## 7. Worked examples
Full loop maps (validated, 0 errors): `examples/ad-supplement.loopmap.json`, `examples/ad-ai-tool.loopmap.json`.

**A. Supplement, problem-aware, Meta (fictional brand "Driftwell")**
| Time | Line | Loop event |
|---|---|---|
| 0s | "For two years I woke up at 3am. Every single night." (bottle visible on the nightstand) | OPEN A1 mega (problem, 1st person) + A2 (what's the bottle?) |
| 4s | "I cut coffee... no screens... melatonin. Still 3am." | OPEN A3 wrong cause |
| 9s | "Turns out my evening routine was missing something I'd never thought about." | CLOSE A3 (partial) → OPEN A4 mechanism |
| 13s | "This. Magnesium glycinate, an hour before bed." | CLOSE A4 + A2 with the **product** |
| 15-25s | "My tracker the week before... and week three." (covered, then revealed) | OPEN/CLOSE A5 progress, A6 proof (real data, claim + evidence) |
| 26s | "My biggest worry was feeling groggy. Mornings felt normal." | CLOSE A1 → OPEN/CLOSE A7 objection |
| 30s | "About 90 cents a night, 30-day money-back guarantee." | A8 price (claim + evidence) |
| 33s+ | "I'd forgotten what sleeping straight through felt like. Link's below." | OPEN A9 desire, left open |

Corrected from the first version: the hook used to be "If you wake up at 3am, this is for you", which implies the
viewer's health condition (Meta). Now it's first person.

**B. AI tool, solution-aware, TikTok (fictional "LoopClip")**: result first ("20 clips in 4 minutes, one hit
1.2M"), contrast ("most tools cut on silence"), product as the difference, demo with the result held back, callback
to the 1.2M clip, objection, desire ("what's hiding in your old uploads?"). The numbers must be real, provable and
not promised to the viewer.

**C. Physical product, unaware → problem (non-stick pan)**
"Day 1 vs day 400 of cooking eggs in this pan, no oil" (flash-forward; day 400 covered) → "Most non-stick dies in a
year. Here's why" (mechanism, held back) → "It's not the coating, it's what's under it" (wrong cause → mechanism) →
reveal day 400, the egg slides off (proof, real footage) → "But can it go in the dishwasher?" (objection) →
offer → desire ("the last pan I'll buy").

## 8. Testing ads
Test the **hook** first: 3-5 different first 3-6 seconds on the same body. Judge with hook rate, then hold rate. Then
test bodies (the chain), then offers. Details and the decision rules: `07-measurement-and-learning.md` section 3.
