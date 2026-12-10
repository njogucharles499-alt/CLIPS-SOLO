# The Loop System

A system that makes every video (ads, organic content, podcast clips) hold attention with **open/close loops** the
same way every time, whoever or whatever makes it: you, Claude Code, a subagent, or any other AI agent.

**The idea in one line:** a viewer keeps watching only while they hold an unanswered question they care about.
The system makes sure that, at every second of every video, they hold one, and that every question is answered
honestly.

## How the system is built
| Part | What it is | Where |
|---|---|---|
| **1. Knowledge** | Why loops work (4 levels of research), the 13 laws, the loop library (shared language) | `01-research-deep-dive.md`, `02-laws.md`, `03-loop-library.md` |
| **2. Process** | 7 stages, each with an owner, an output file and a gate | `04-pipeline.md` |
| **3. Playbooks** | Ads by awareness level and platform, with the compliance gate; content, clips, series and channel loops | `05-ads-playbook.md`, `06-content-and-clips-playbook.md` |
| **4. Data** | A Loop Brief and a machine-readable Loop Map for every video | `templates/`, `examples/` |
| **5. Enforcement** | The validator checks every loop map against the laws. A Claude Code hook runs it automatically whenever a loop map is saved. | `tools/loop_validator.py`, `../.claude/settings.json` |
| **6. Learning** | Retention data mapped back onto loop maps; lessons become rules after 3 videos | `07-measurement-and-learning.md`, `learnings.md` |
| **Agents** | 5 roles for Claude Code, plus a portable protocol for any AI agent | `../.claude/agents/`, `AGENT-PROTOCOL.md` |

## The flow
```
 BRIEF → MINE → ARCHITECT → LAYER → AUDIT → [you approve] → SHIP & TEST → LEARN
 strategist     architect   editor  auditor                              analyst
   ▲                          │                                              │
   │                   validator must pass                                  │
   └──────────────────── learnings.md ◄─────────────────────────────────────┘
```

## Quick start
- **In Claude Code (this repo):** ask for any video, clip or ad, or type `/open-loop-video`. The skill runs the
  pipeline. Each stage can also be handed to its subagent: `loop-strategist`, `loop-architect`, `loop-editor`,
  `loop-auditor`, `retention-analyst`.
- **Any other AI tool:** paste `AGENT-PROTOCOL.md` as its system prompt.
- **Check a loop map by hand:**
  `python3 loop-system/tools/loop_validator.py projects/<folder>/<slug>.loopmap.json`
  (`--profiles` lists the platform timing rules, `--json` gives machine-readable output.)
- **See it working:** `python3 loop-system/tools/loop_validator.py loop-system/examples/*.loopmap.json`

## Where things go
Each video gets `projects/<YYYY-MM-DD>-<slug>/` containing `brief.md`, `candidates.md`, `<slug>.loopmap.json`,
`script.md`, `edit-plan.md`, `audit.md`, `postmortem.md` and `evidence/`.

## Changing the system
Rules change only with evidence: the same lesson in 3+ post-mortems (`07`, section 4). Platform policies change too.
Re-check the policy links in `01-research-deep-dive.md` before large ad spends.
