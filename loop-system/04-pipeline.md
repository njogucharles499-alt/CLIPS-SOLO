# 04. The pipeline: seven stages, seven gates

Every video, clip and ad goes through the same stages, in order. Each stage has an **owner role** (a subagent in
`.claude/agents/`, or any agent following `AGENT-PROTOCOL.md`), produces a **file**, and must pass a **gate**
before the next stage starts.

```
 0 INTAKE ─► 1 BRIEF ─► 2 MINE ─► 3 ARCHITECT ─► 4 LAYER ─► 5 AUDIT ─► [user review] ─► 6 SHIP & TEST ─► 7 LEARN
                │          │           │             │          │                                         │
            strategist  strategist  architect     editor    auditor                                   analyst
                                                                                                          │
                learnings.md  ◄──────────────────────────────────────────────────────────────────────────┘
                (read in Stage 1 of every new video)
```

## Project folder
Every video gets one folder: `projects/<YYYY-MM-DD>-<slug>/`

| File | Stage | Owner |
|---|---|---|
| `brief.md` | 1 | loop-strategist |
| `candidates.md` | 2 | loop-strategist |
| `<slug>.loopmap.json` (one per version: `<slug>-v2.loopmap.json`...) | 3-4 | loop-architect, loop-editor |
| `script.md` (beat table: time, line, shot, text, audio, loops open) | 3 | loop-architect |
| `edit-plan.md` (layers, captions, cover, OpusClip instructions) | 4 | loop-editor |
| `audit.md` | 5 | loop-auditor |
| `postmortem.md` | 7 | retention-analyst |
| `evidence/` (proof for every claim) | 1-5 | whoever adds the claim |

---

## Stage 0: Intake
Decide the **mode**: `clip` (cut from someone else's long video), `content` (your own organic video) or `ad` (paid
or sponsored, sells something). Decide the **platform** and **profile** (`short`, `meta_ad`, `youtube_instream`,
`youtube_long`).
In this repo, clips also go through the campaign intake in `CLAUDE.md` (Steps 1-2: source, speaker, language,
transcript).

## Stage 1: Brief (loop-strategist)
**Input:** the request, source material, `learnings.md`, `templates/loop-brief.md`.
**Do:** name the viewer, their awareness level (ads), what they care about, the **mega question**, the **true
payoff**, the one detail to hold back, the desire (ads), proof assets and claims, and the constraints.
**Output:** `brief.md`
**Gate G1:** the mega question is specific and relevant, a true payoff exists, and every planned claim has evidence.

## Stage 2: Mine (loop-strategist)
**Input:** brief + source.
- **Clips:** scan the transcript for openers (questions, "the thing nobody...", contradictions, numbers before
  explanations, stories with stakes, lists) and their payoffs, with source timestamps (`CLAUDE.md` Step 3).
- **Ads:** product facts, real customer language (reviews, comments, support tickets), objections, proof assets,
  offer terms.
- **Content:** the story beats, the result, the surprising facts.

**Do:** list 10-20 candidate loops. Score each with the **Loop Strength Score** (`03-loop-library.md` section 8).
**Output:** `candidates.md` (candidate, type, engine, LS score, payoff, source/evidence)
**Gate G2:** at least 1 mega candidate (LS 8+), at least 3 major/mini candidates (LS 4+), every one with a real
payoff.

## Stage 3: Architect (loop-architect)
**Input:** brief + candidates.
**Do:**
1. Choose the chain: ads by awareness level (`05-ads-playbook.md` section 2), clips and content by arc and
   format (`06-content-and-clips-playbook.md`; for clips also `vault/vault-arcs.md`).
2. Place the mega loop in the hook (first line + first frame), then majors and minis, applying the laws.
3. Write the beat-by-beat script (exact words; for clips, exact source timestamps).
4. Write `<slug>.loopmap.json` (template: `templates/loopmap.template.json`).
5. Run `python3 loop-system/tools/loop_validator.py projects/<folder>/<slug>.loopmap.json`.

**Output:** `script.md`, `<slug>.loopmap.json`
**Gate G3:** validator: **0 errors**.

## Stage 4: Layer (loop-editor)
**Input:** script + loop map.
**Do:**
1. Stack loops on the other layers: visual (covered reveals, push-ins, flash-forward shots), audio (risers,
   drop-outs, beat on the reveal), edit (cut before the answer, J-cuts), text (question captions, counters),
   packaging (cover/thumbnail and caption that open the mega loop without closing it).
2. Make sure each close in the words has another layer still holding tension (Law 10).
3. Add the layer loops to the loop map; re-run the validator.
4. Plan versions (`vault/vault-multi-version-strategy.md` for clips). Each version gets its own loop map. Hook
   variants share the body and change only the first 3-6s.
5. Write the edit plan (for clips: OpusClip edit instructions, styles from `vault/vault-editing-styles.md`).

**Output:** updated loop map(s), `edit-plan.md`
**Gate G4:** validator **0 errors** on every version; every warning fixed or justified.

## Stage 5: Audit (loop-auditor)
**Input:** everything above + the cut (or the script, if not edited yet).
**Do:**
1. Run the validator on every loop map; copy the result into `audit.md`.
2. **Stranger test:** watch or read it as a first-time viewer. At each 3-second mark, write the question you're
   holding. Any mark with no question = dead zone, even if the map says otherwise.
3. **First-frame test:** does the first frame (and the cover) open the same loop as the first line?
4. **Payoff test:** does every payoff deliver what was promised? Would a viewer comment "clickbait"?
5. **Honesty test (clips):** compare every reordered or trimmed moment with the source; the meaning must be unchanged.
6. **Compliance test (ads):** the checklist in `05-ads-playbook.md` section 6, line by line.
7. Verdict: **PASS** or **FAIL** with specific fixes (time, loop id, what to change).

**Output:** `audit.md`
**Gate G5:** PASS. Then the user reviews and approves (`CLAUDE.md` Step 8). Nothing is exported or posted without approval.

## Stage 6: Ship and test
**Do:** export and post (for clips, `CLAUDE.md` Step 9 and the campaign's posting rules). For ads and series,
test **one variable at a time**: hooks first (same body), then bodies, then offers (`07`, section 3).
Name variants `<slug>_v1_hookA`. Write down the post links and the date in `audit.md`.

## Stage 7: Learn (retention-analyst)
**When:** 48-72 hours after posting (ads: once each variant has enough impressions).
**Do:** map the retention curve and metrics onto the loop map, diagnose each drop and spike
(`07-measurement-and-learning.md` section 2), and write `postmortem.md` (template in `templates/`). Add one row to
`learnings.md`. If a lesson has shown up in 3+ videos, propose a rule or threshold change.
**Output:** `postmortem.md`, a new row in `learnings.md`.

---

## Fast path (when time is short)
You may shorten Stages 1-2 to a 5-line brief inside `script.md` (viewer, mega question, payoff, held-back detail,
claims + evidence). **You may never skip** the loop map, the validator (Gate G3), the compliance and honesty
checks (Stage 5), or the user's approval.

## How this maps to the clip workflow in CLAUDE.md
| CLAUDE.md step | Loop System stage |
|---|---|
| 1-2 Intake, transcription | 0 Intake |
| 3 Moment scoring | 2 Mine (hook scores + loop roles + LS) |
| 4 Arc selection | 1 Brief (mega question) + 3 Architect (loop map) |
| 5 Style + versions | 4 Layer (versions) |
| 6 Editing | 4 Layer (edit plan) |
| 7 Compliance | 5 Audit |
| 8 User review | Gate after Stage 5 |
| 9 Export | 6 Ship |
| (new) | 7 Learn |
