# 07. Measurement and learning: how the system improves itself

The loop map says where every question opens and closes. The retention curve says where people left. Put them on
the same time axis and every drop has a cause you can fix.

## 1. The metrics
| Metric | Definition | Judges |
|---|---|---|
| **Hook rate** | Meta: 3s plays / impressions. TikTok: 2s views / impressions | The opening loop + first frame + packaging |
| **Hold rate** | Meta: ThruPlays (15s or complete) / 3s plays. TikTok: 6s views / 2s views | The loop chain after the hook |
| **Retention curve** | % still watching at each second | Every loop event |
| **Average watch % / AVD** | Average share / length watched | The whole chain |
| **Completion + rewatch** | Finished / replayed. Shorts counts every replay as a view (monetization uses engaged views) | Ending and rewatch loops |
| **CTR, conversion** (ads) | Clicks / impressions; purchases / clicks | Desire loop + funnel continuity |
| **Loop comments** | Comments that ask or answer a loop's question ("wait, what was the second change?") | Which loops people held |

Hook rate and hold rate are industry conventions, not native platform metrics, and vendor benchmarks vary (one
large sample put the average Meta hook rate around 25%). **Build your own baseline** from your first 10 videos and
compare against that.

## 2. Reading the curve against the loop map
Export the retention curve. Mark every loop open and close from the loop map on the same timeline. Then classify:

| What the curve does | Look at the loop map | Diagnosis | Fix |
|---|---|---|---|
| Steep drop in 0-3s | First loop, first frame, packaging | Hook loop not specific or not relevant, or the packaging promised something else | Rewrite the hook (Law 3, 5, 6); match packaging |
| Drop right after a close | Was another loop open? | Handoff failure: a closed loop with nothing waiting | Open the next loop before or in the answer (Law 2) |
| Slow slide during one long loop | Time since the last new loop | The loop overstayed; cadence too slow | Add a mini loop or pattern interrupt (Law 11) |
| Drop at the product reveal (ads) | Was a problem/mechanism loop open and closed by the reveal? | The product came in as an interruption | Move the reveal later, or set it up as the answer (Law 12) |
| Drop at a busy section | Loops open at that time | Overload: too many open questions | Close one first (Law 9) |
| Drop after the mega loop closes | Time left after it | Mega answered too early | Close the mega loop later, or hand it to a new loop |
| Spike (replays) | What's on screen | A strong reveal, or confusion | Check comments: copy it if strong, fix it if confusing |
| Many "clickbait" comments | Promise vs payoff scores | Payoff below promise | Raise the payoff or tone down the promise (Law 8) |

## 3. Testing protocol (ads and series)
1. **One variable at a time.** Name variants `<slug>_v1_hookA`, `<slug>_v1_hookB`.
2. **Order:** hooks first (3-5 openings on the same body) → body/chain → offer → ending.
3. **Judge each with the metric it controls:** hooks by hook rate *and* hold rate (a hook that stops the scroll but
   doesn't lead into the chain loses), bodies by hold rate and average watch %, offers by CTR and conversion.
4. **Wait for enough data** before calling a winner: a variant needs enough impressions that the difference isn't
   noise (as a rough floor, a few thousand impressions each for hook tests). Don't crown a winner on hook rate alone.
5. **Write the result down**, winner or not, in `learnings.md`.

## 4. The learning loop: from one video to a rule
```
post → 48-72h → postmortem.md → one row in learnings.md
                                   │
                 same lesson in 3+ videos?
                                   │ yes
                                   ▼
        propose a change to 02-laws.md, 03-loop-library.md, a playbook,
        or a validator profile threshold (tools/loop_validator.py PROFILES),
        with the evidence (links to the post-mortems), as a commit
```
- One video is an anecdote. **Three is a pattern.** Only patterns change rules.
- Thresholds (hook window, dead zone, cadence) are starting points from platform research. Your own data should
  tune them: if your audience holds 5s of silence before a reveal, that's evidence, not an exception.
- Every new video's Stage 1 reads `learnings.md` first, so what was learned shapes what comes next.

## 5. What to keep in `learnings.md`
One row per video: date, video, mode/platform, the loop that worked or failed, the evidence (metric + timestamp),
the lesson, and whether it was promoted to a rule.
