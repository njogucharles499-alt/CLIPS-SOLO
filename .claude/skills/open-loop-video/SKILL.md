---
name: open-loop-video
description: The Loop System orchestrator. Use for ANY video work - writing, planning, editing, clipping, auditing or reviewing a video, ad (supplements, AI tools, products, services, courses), Short/Reel/TikTok, YouTube video, podcast clip, UGC ad, product demo, hook, thumbnail, caption or storyboard - and to diagnose retention after posting. Runs the 7-stage open/close loop pipeline with quality gates and the loop map validator.
---

# Loop System orchestrator

Every video in this repo goes through the Loop System: `loop-system/README.md`. This skill runs it.

**The one idea:** a viewer keeps watching only while they hold an unanswered question they care about. At every
second, at least one loop is open, and every loop is closed honestly. In ads, every curiosity loop closes inside the
video and only the desire loop (wanting the result) stays open.

## Pick the mode
- **Create** (new video, clip or ad): run Stages 0-5 below, then stop for the user's approval.
- **Audit** (an existing script, cut or ad): write or reconstruct its loop map, then run Stage 5.
- **Post-mortem** (metrics or a retention curve provided): run Stage 7.

## Stages (details: `loop-system/04-pipeline.md`)
Work in `projects/<YYYY-MM-DD>-<slug>/`. Do the stages inline by default. When the user asks for it, or for parallel
versions, hand a stage to its subagent.

| Stage | Owner (subagent) | Output | Gate |
|---|---|---|---|
| 0 Intake: mode (clip/content/ad), platform, profile | you | - | clips: `CLAUDE.md` Steps 1-2 pass |
| 1 Brief | `loop-strategist` | `brief.md` | G1: specific + relevant mega question, true payoff, evidence for claims |
| 2 Mine | `loop-strategist` | `candidates.md` | G2: 1 mega (LS 8+) + 3 others with real payoffs |
| 3 Architect | `loop-architect` | `script.md`, `<slug>.loopmap.json` | G3: validator 0 errors |
| 4 Layer | `loop-editor` | updated loop maps, `edit-plan.md` | G4: 0 errors on every version; warnings fixed or justified |
| 5 Audit | `loop-auditor` | `audit.md` | G5: PASS → **user approval** (nothing ships without it) |
| 6 Ship and test | user + you | post links in `audit.md` | one variable per test |
| 7 Learn | `retention-analyst` | `postmortem.md`, row in `loop-system/learnings.md` | 3+ repeats → propose a rule change |

Validator: `python3 loop-system/tools/loop_validator.py <file>.loopmap.json` (`--profiles` lists the timing rules).
It also runs automatically after any `*.loopmap.json` is written (hook in `.claude/settings.json`). An error report
from the hook means: fix the loop map before going on.

## The laws, short (full: `loop-system/02-laws.md`)
0. Trust: every loop is a promise. 1. Always open (no dead zone > 3s short-form). 2. Open before you close.
3. First loop by 2s/3s/5s/15s, in the first line AND the first frame. 4. One mega loop. 5. Specific: hold back ONE
detail. 6. Relevant to this viewer. 7. Stakes rise. 8. Payoff ≥ promise, and true. 9. Max 4 open. 10. Stack layers
(words, visual, audio, edit, text, packaging, series). 11. New loop every ≤8s short-form. 12. Ads: show the subject,
hold back the answer; product = the answer; close curiosity in the video; only desire stays open; never "Are you / Do
you have..."; match the awareness level. 13. Clips: source timestamps, meaning unchanged.

## Where to look
- Loop types, engines, closing moves, the loop map fields, Loop Strength Score: `loop-system/03-loop-library.md`
- Ads (awareness chains, platform windows, compliance gate, worked examples): `loop-system/05-ads-playbook.md`
- Clips, formats, packaging, series/channel loops, endings: `loop-system/06-content-and-clips-playbook.md`, `vault/vault-open-loops.md`
- Metrics, diagnosis, testing, the learning loop: `loop-system/07-measurement-and-learning.md`
- Why it all works (with sources): `loop-system/01-research-deep-dive.md`
- Examples that pass: `loop-system/examples/`

## Hard stops
Never write fake or AI-generated testimonials, invented results or unsubstantiated health, income or performance
claims. Never imply the viewer's personal attributes in ads. Never change a real person's meaning in a clip. If the
brief needs any of these, stop and tell the user what's missing.
