# Vault: Open/Close Loop System for Clips

A viewer stays only while they have an **unanswered question they care about**.
An **open loop** is that question. A **closed loop** is its answer.

**Master rule: never close a loop unless a new (or bigger) loop is already open.**
Any 3-second window of the clip with zero open loops is a drop-off point.

This vault file is the clipping quick reference of the **Loop System** (`loop-system/README.md`), which holds the
research, the 13 laws, the loop library, the 7-stage pipeline, the ads playbook, the validator and the agents.
This file is the clipping version:
how to apply loops when cutting a 30–90s clip from a long podcast or documentary.

---

## 1. Anatomy of a loop
1. **Open**: a specific question, with ONE key detail held back.
2. **Hold**: a tease, a clue or raised stakes. Keep it short (3–10s in a clip).
3. **Close**: the answer, at least as strong as the promise, ideally closing with a twist that opens the next loop.

Strongest move: **close + open in one line.**
"It wasn't the engineers that were the bottleneck (close)… it was something nobody on the team wanted to admit (open)."

---

## 2. Finding loops inside a podcast transcript (Step 3: Moment Scoring)
When scanning the transcript, tag these moments as **loop openers**:
- A host question that the guest takes a while to answer → start the clip ON the question.
- "The thing nobody talks about is…", "Here's what surprised me…", "There's one reason…"
- A contradiction: "Everyone thinks X. Actually Y."
- A number or result mentioned before it's explained ("we went from 0 to X in Y months").
- A story that starts with a stake ("we almost shut down…").
- A list announced by the speaker ("three things…").

Tag these as **loop closers / payoffs**:
- The explanation, the reveal, the punchline, the number explained, the end of the story.

Score each moment with the **Loop Strength Score** (`loop-system/03-loop-library.md` §8), next to the hook score:
- **R, Relevance**: does the viewer care about it for their own life or work?
- **S, Specificity**: is one clear detail held back?
- **C, Credibility**: will they believe the payoff, and is it true?
- **LS = (R + S + C) / 1.5** (0-10), or **0 if the payoff isn't in the episode**. 8+ mega, 6-7.9 major, 4-5.9 mini.

A moment with a strong opener but no payoff in the source can't be the main loop. Don't use it as a hook.

---

## 3. Loop chain per arc (Step 4: Arc mapping)
Map loops onto the arcs in `vault-arcs.md`:

**Short (30–45s): 1 mega loop + 2 mini loops**
```
0–3s   OPEN A (mega)  hook question / contradiction
3–15s  OPEN B → CLOSE B   a supporting point that raises the stakes of A
15–30s OPEN C → CLOSE C   the build
30–45s CLOSE A + tag (optional: open D = rewatch or "part 2" loop)
```

**Mid (45–60s): problem → solution**
```
0–5s   OPEN A: the problem stated as a question/stake
5–25s  Conflict: open the "wrong cause" loop ("it's not X…"), close it, open the real cause
25–50s Resolution: close the real cause, open "but does it actually work?" and close it with proof/example
50–60s Insight: close A, leave one forward-looking loop open
```

**Long (60–90s): escalation**
- A mega loop plus a mini loop every 8–12 seconds, each one bigger than the last.
- Check for dead zones every 5 seconds of the timeline.

---

## 4. Loops on every layer (Step 6: Editing)
| Layer | Open | Close |
|---|---|---|
| Words | Start the clip on the question, not the intro. Cut before the answer starts. | Let the answer land fully. Don't cut the payoff line short. |
| Captions / on-screen text | A question caption at the top ("Why did this almost fail?"), counters "1/3" | Answer caption, "3/3" |
| Visuals | Zoom slowly in while the loop opens, hold on the speaker's face before the reveal | A snap zoom or cut on the reveal line |
| Audio | Music rises or thins out under the open | Beat drop or music swell on the close |
| Silence | A short pause *before* the answer (only if it's natural in the source) | The answer right after the pause |
| Editing | J-cut: let the next line start under the current shot | Cut on the payoff |
| Ending | Last line opens a new question, or loops back into the first line (rewatch) | — |

**Stacking rule:** when the words close a loop, keep a caption, visual or music loop still open.

---

## 5. Honesty rules for clipping a real person
These clips show real people (e.g., Anton). Loops must be built **from what they actually said**:
- You may **trim** and **reorder** moments only if the meaning stays the same as in the source.
- Never stitch two sentences into a claim the speaker didn't make.
- Captions and question overlays must not promise something the clip doesn't deliver.
- Every loop opened in the hook or caption **must close inside the clip.** Fake hooks fail the
  PAYOFF check in `vault-editing-framework.md` and hurt approval in the campaign review.
- Product claims (e.g., about Lovable) come only from the speaker's own words.

---

## 6. Loop map (required output for every clip)
Write the loop map for each version as `projects/<YYYY-MM-DD>-<slug>/<slug>.loopmap.json`
(template: `loop-system/templates/loopmap.template.json`, example: `loop-system/examples/clip-podcast.loopmap.json`)
and validate it with `python3 loop-system/tools/loop_validator.py <file>`. **0 errors is required.**
It also runs automatically when the file is saved. Put the human-readable view in `script.md`:
```
TIME | LINE / SHOT | LOOPS OPEN AFTER THIS BEAT | LAYER | OPENS / CLOSES
```
Then run the audit:
- [ ] A specific loop opens in the first 1–3 seconds (first line AND first frame/caption)
- [ ] One mega loop stays open until the last 5 seconds
- [ ] Every close happens with another loop already open; no dead zone longer than ~3s
- [ ] Loops are stacked on ≥2 layers at each close (words + caption/visual/audio)
- [ ] Beats connect with BUT / SO, not "and then"
- [ ] Each loop escalates
- [ ] Every payoff ≥ its promise and true to the source
- [ ] The ending is chosen: clean close + tag, rewatch loop, or part-2 loop

---

## 7. Retention diagnosis (after posting)
- **Big drop in the first 3s**: no specific loop in the hook, or the cover/caption doesn't match the opening.
- **Cliff mid-clip**: a loop closed with nothing else open. Re-cut with an open-before-close there.
- **Slow decline**: loops are too vague or spaced too far apart. Tighten the mini loops.
- **Rewatch spike**: a strong reveal. Reuse that structure.
