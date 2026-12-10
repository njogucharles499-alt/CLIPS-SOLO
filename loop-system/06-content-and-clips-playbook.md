# 06. Content and clips playbook

Organic content and clips follow every law. The difference from ads: **every loop the video opens, it closes**,
except a rewatch or series loop at the end.

## 1. Podcast and documentary clips (this repo's main job)
The clip-specific detail lives in `vault/vault-open-loops.md`. The essentials:
- **Start on the question, not the intro.** The host's question or the guest's contradiction is the hook. Cut the
  "so, um, great question" lead-in.
- **Find loops in the transcript** (Stage 2): questions answered later, "the thing nobody talks about", a number
  before its explanation, a story with stakes, a list ("three things"). Every candidate needs its **payoff in the
  same episode**.
- **Honesty (Law 13):** every spoken loop has a `source` timestamp. Trim and reorder only if the meaning is unchanged.
  Captions and covers can't promise what the clip doesn't contain.
- **Arcs:** short 30-45s = 1 mega + 2 minis; mid 45-60s = problem → wrong cause → real cause → proof; long 60-90s = a
  mini loop every 8-12s (see `vault/vault-arcs.md`).
- **Ending:** clean close + tag line, or a rewatch loop (last line leads into the first question).
- Example map: `examples/clip-podcast.loopmap.json`.

## 2. Loops by format
| Format | Where the loops live | Mega loop | Typical trap |
|---|---|---|---|
| Talking head | Words + captions + punch-in zooms | A contradiction or result-first statement | All loops on one layer: add text and visual loops |
| Storytime | Story order (flash-forward), characters, stakes | "How did this end?" | Telling it in order (no curiosity) |
| Tutorial / how-to | Show the finished result first; "step 3 is where everyone goes wrong" | "How do I get that result?" | Steps with no stakes: name the mistake each step avoids |
| Listicle / ranking | Count on screen, best last, tease #1 early | "What's number one?" | Weakest item last |
| Faceless / AI voiceover | Visual loops carry it: covered reveals, maps, counters, timelines | A visual mystery | Voice with stock footage that doesn't hide anything |
| Product review / demo | Result held back, verdict last | "Is it worth it?" | Verdict in the first 5 seconds of a review |
| Podcast clip | The host's question, the guest's pause | The question that opened the clip | Starting on context instead of the question |
| Long-form YouTube | Title + thumbnail = loop 1; intro = flash-forward; each chapter opens the next | The title's promise | Intro that summarises everything |
| Carousel / static | Cover slide opens, slide 2 answers, last slide holds the CTA | The cover headline | Answering on the cover |

## 3. Packaging continuity
The cover, thumbnail, title and caption **open the mega loop**. The first 2 seconds **confirm and deepen** it, and
never fully close it in the first 5 seconds. If the packaging promises A and the video opens on B, the viewer feels
tricked and leaves (a big drop in the first 3 seconds).

## 4. Series and channel loops (the "identity loop" system)
Loops work across videos too. A channel that keeps a loop open between posts gives people a reason to follow,
not just to watch.

| Channel loop | How it works | Example |
|---|---|---|
| **Running question** | A question the channel is answering over many videos | "Can a non-coder ship a real app in 30 days?" |
| **Progress series** | Visible count toward a goal (uses the urge to finish) | "Day 12/30" |
| **Part 2** | A video ends on an open but satisfying cliff; the next one closes it | "Part 2: what happened on launch day" |
| **Recurring format** | Same structure every time, so viewers know a payoff is coming | "Founder vs. AI: who ships faster?" |
| **Recurring character** | A person whose story continues | The same founder checking in every month |
| **Audience identity** | "People like us do things like this": the channel stands for a kind of person | "For builders who ship" |

**Rules for channel loops**
1. Every video still **closes its own mega loop**. A series loop is extra, never a replacement.
2. Pay the series off **on schedule**. A part 2 that never comes breaks Law 0 for the whole channel.
3. Keep a **series ledger** in the project folder or `learnings.md`: open channel loops, when they opened, when they will close.
4. Identity loops are fine in organic content. In **ads**, identity must never imply personal attributes (health, finances...).

## 5. Endings
- **Clean close + tag**: the mega loop's answer, then one line that makes it stick (the takeaway or a laugh).
- **Rewatch loop** (Shorts, TikTok, Reels): the last line flows grammatically into the first line. Write the first
  line, then write a last line that ends with the words that lead into it. Test: read the last line followed by the
  first line out loud; it should sound like one sentence. On YouTube Shorts every replay counts as a view.
- **Series cliff**: close the mega loop, then open the next video's question in the last 2-3 seconds.
- Never end on a closed loop with dead air (logo + music for 4 seconds). Viewers leave before the end, and
  completion drops.
