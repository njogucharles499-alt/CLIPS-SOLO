# 02. The laws of loops

Every video, clip and ad follows these laws. Each law has a **check**. Most are enforced automatically by
`tools/loop_validator.py` (the code in brackets). The rest are checked by the auditor in Stage 5.
Why each law exists: `01-research-deep-dive.md`.

A **loop** is a question the viewer holds and wants answered. It **opens** when the viewer starts wanting to
know, and **closes** when they get the answer.

---

### Law 0: Trust. Every loop is a promise.
A loop is a promise that the answer is coming and is worth it. Broken promises (fake hooks, weak payoffs,
false claims) make the next loop weaker, for this video and for the whole channel.
**Check:** Laws 8 and 13, and the auditor's "watch as a stranger" test.

### Law 1: Always open
From the first loop to the final payoff, at least one loop is open at every moment. A stretch with nothing open
is a **dead zone**, and that's where viewers scroll.
**Check:** no dead zone longer than the profile's limit (3s short-form, 20s long-form) `[DEAD_ZONE]`.

### Law 2: Open before you close
Never close a loop unless another loop is already open, or opens in the same line. Strongest form: the answer
*is* the next question ("It wasn't the code... it was something nobody wanted to admit").
**Check:** every close (except the final one) has another loop open within 0.5s `[HANDOFF]`.

### Law 3: Open fast, in words and pictures
The first specific loop opens inside the hook window: **2s** short-form, **3s** Meta ads, **5s** YouTube
pre-roll, **15s** long-form. It must be in the **first line and the first frame** (cover, caption, image).
**Check:** `[HOOK]`; first frame checked by the auditor.

### Law 4: One mega loop
One question frames the whole video. It opens in the hook. In content and clips it closes in the last 30%.
In ads it can close earlier, when the desire loop takes over.
**Check:** `[MEGA]`.

### Law 5: Specific beats vague
Hold back **one** detail, not everything. Name the situation, the person, the number, and hide just the answer.
A statement with a missing piece ("The one mineral my evenings were missing") beats a literal question
("Want better sleep?") and beats sensational filler ("You won't believe this").
**Check:** `[VAGUE]` lint + auditor.

### Law 6: Relevance
A loop only pulls if the viewer cares: their goal, their frustration, their world, their curiosity. The urge to
finish depends on involvement.
**Check:** Loop Brief section 3 must name why the viewer cares (Gate G1).

### Law 7: Escalate
Each new major loop raises the stakes or the strangeness. If a later loop matters less than an earlier one,
attention drops there.
**Check:** stakes rise across the spoken loops `[ESCALATION]`.

### Law 8: Payoff ≥ promise, and true
Every loop closes with an answer at least as good as what it promised. The answer must be true.
**Check:** `payoff >= promise` `[PAYOFF]`; loops that are never closed `[UNCLOSED]`; claims carry evidence `[CLAIM]`, `[CLAIM_LANG]`.

### Law 9: Capacity
Viewers can hold only a few questions at once. **3 open is ideal, 4 is the maximum** on short-form (5 long-form),
counting visual and audio loops.
**Check:** `[OVERLOAD]`.

### Law 10: Stack the layers
Loops don't only live in the words. They also run on visuals, audio, editing, on-screen text, packaging and
across a series. When the words close a loop, another layer should still hold tension.
**Check:** at least two layers used `[LAYERS]`; layer plan in Stage 4.

### Law 11: Re-hook rhythm
Open a new loop at least every **8s** short-form (10s pre-roll, 60s long-form). Long stretches with the same open
question feel like waiting.
**Check:** `[CADENCE]`.

### Law 12: Ads: withhold the answer, not the subject
1. Brand, product or topic is visible early (by 2-5s) `[BRAND]`.
2. The product arrives **as the answer** to an open problem or mechanism question, never as an interruption `[REVEAL]`.
3. Every curiosity loop closes **inside the video**. Only the **desire loop** (the result the viewer wants) stays open for the click `[UNCLOSED]`, `[DESIRE]`, `[WITHHOLD]`.
4. Never assert or imply the viewer's personal attributes (health, finances, etc.). Tell problems in first person or as general facts `[PERSONAL_ATTR]`.
5. No engagement bait in ads ("comment YES") `[ENGAGEMENT_BAIT]`.
6. The opening loop matches the viewer's awareness level `[AWARENESS]` (`05-ads-playbook.md`).

### Law 13: Honesty for real people's words
In clips, every spoken loop points to its source timestamp. Trim and reorder only if the meaning stays exactly
the same. Never stitch lines into a claim the speaker didn't make.
**Check:** `[SOURCE]` + auditor compares against the source.

---

## Severity
- **ERROR** (validator) = the video may not go to review. Fix it.
- **WARNING** = fix it, or write one line in `audit.md` explaining why it's fine for this video.
- Auditor checks (first frame, relevance, honesty, compliance) are pass/fail in Stage 5.

## Changing a law
Laws and thresholds change only with evidence: the same lesson in **3 or more** post-mortems
(`07-measurement-and-learning.md`, section 4). Note the change and the evidence in `learnings.md`.
