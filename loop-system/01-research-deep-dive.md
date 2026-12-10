# 01. Research deep dive: four levels down

The surface version of open/close loops is "ask a question, answer it later, keep doing that."
This file goes four levels below that. Each level ends with **what it changes in the system**.
The laws (`02-laws.md`) and the validator (`tools/loop_validator.py`) are built on these findings.

Researched December 2026. Platform rules change; re-check the policy links before a big ad spend.

---

## Level 1: The mind. Why a loop pulls at all

**1. Curiosity is a feeling of deprivation from a gap you notice.**
Loewenstein's information-gap account: when people notice a specific gap between what they know and what they want to know, they feel a mild deprivation and want to close it ([review, 2019](https://link.springer.com/article/10.1007/s10648-019-09497-x)).
In brain scans, curiosity about trivia activated reward-related regions, and answers to high-curiosity questions were remembered better weeks later ([Kang et al., 2009](https://pubmed.ncbi.nlm.nih.gov/19619181/)).
The same review notes that curiosity fades when the uncertainty is too high: if viewers have no idea at all, the gap doesn't pull.

**2. The famous "Zeigarnik effect" is weaker than people say. The urge to finish is the real force.**
A 2025 meta-analysis of 59 publications found no general memory advantage for unfinished tasks (the Zeigarnik effect lacks universal validity), but a general **tendency to resume interrupted tasks** (the Ovsiankina effect). Involvement and motivation moderate it ([Ghibellini & Meier, 2025](https://ideas.repec.org/a/pal/palcom/v12y2025i1d10.1057_s41599-025-05000-w.html); [Ovsiankina effect](https://en.wikipedia.org/wiki/Ovsiankina_effect)).

**3. Story order creates three different kinds of tension.**
Brewer and Lichtenstein's structural-affect theory: the *order* in which events are told creates the feeling
([summary](https://sites.ualberta.ca/~dmiall/694Empirical/Brewer_Lichtenstein_1981.htm); [1982 report](https://www.ideals.illinois.edu/items/17648/bitstreams/63415/data.pdf)):
- **Suspense**: the setup is shown and the outcome is held back. The viewer knows what's at stake.
- **Curiosity**: the outcome (or a hint of it) is shown first, and the events that led there come later. The viewer knows something is missing.
- **Surprise**: key information is hidden without the viewer knowing, then revealed.
Later studies found real stories usually produce suspense and curiosity together, so the engines can be combined.

**4. Vague clickbait doesn't create more curiosity, and it costs trust.**
- Clickbait headlines did not generate more curiosity than normal ones ([CHI 2021](https://pike.psu.edu/publications/chi21.pdf)).
- Clickbait leads people to infer manipulative intent, and it is liked and shared less ([experiment + field study of 19,386 articles](https://par.nsf.gov/servlets/purl/10257092)).
- Question-style headlines got the most negative reactions. Forward-reference headlines ("This is the...") performed about the same as normal ones ([Engaging News Project](https://engagingnewsproject.org/research/clickbait-headlines/)).

**5. Stories lower resistance.**
A meta-analysis of 132 effect sizes: being absorbed in a story ("narrative transportation") makes people more persuaded, in part because they argue back less ([Van Laer et al., 2014](https://openaccess.city.ac.uk/id/eprint/6755/)).

**What Level 1 changes in the system**
- A loop pulls through the **urge to finish**, and that urge depends on **involvement**. Loops must be about the viewer's world. (Law 6: relevance)
- The gap must be **specific**: hold back one detail, not everything. "You won't believe..." is a weak loop, not a strong one. (Law 5)
- There are three engines: **curiosity, suspense, and (for ads) desire.** Surprise isn't a loop, because the viewer doesn't know there's a gap. It's a **closing move** (the twist) that resets attention.
- Show progress ("2/3", "Night 1 ... Night 21"). A visibly unfinished sequence uses the urge to resume.
- In ads, the product belongs **inside** a story, where the viewer argues back less.

---

## Level 2: The platforms. Where attention is measured

**1. The first 2-3 seconds carry most of the weight.**
TikTok's own research: over 63% of the highest-CTR ads show the key message or product in the first 3 seconds ([TikTok Auction Ads Creative Tips](https://ads.tiktok.com/business/library/Auction_Ads_Creative_Tips.pdf)). Half of an ad's recall and awareness impact happens in the first 2-2.5 seconds, and brand recognition in the first 2 seconds came with 19% less attention decay ([TikTok creative effectiveness](https://ads.tiktok.com/business/en-US/blog/creative-effectiveness)). This is TikTok's own data, so treat it as directional.

**2. Google says: brand early.**
Google's ABCD framework (Attention, Branding, Connection, Direction) recommends showing the brand or product in the first 5 seconds. Ads following the ABCDs showed up to a 30% lift in short-term sales likelihood (Google/Kantar, 2021, correlational) ([Google Ads Help](https://support.google.com/google-ads/answer/14783551); [ABCDs article](https://business.google.com/ca-en/resources/articles/abcds-of-effective-video-ads/)). Skippable YouTube ads can be skipped at 5 seconds.

**3. Meta punishes loops that only the click can close.**
Meta treats ads that **withhold information** (so you must click to understand), **sensationalized language** and **engagement bait** as low-quality ad content, with reduced delivery or disapproval ([Meta: low-quality or disruptive experiences](https://transparency.meta.com/policies/ad-standards/objectionable-content/low-quality-or-disruptive-experiences); [Jon Loomer](https://www.jonloomer.com/low-quality-ad-content-and-post-click-experiences/); [MarTech](https://martech.org/facebook-cracking-down-on-ads-with-clickbait-headlines-sensationalized-language/)).

**4. Platforms measure attention in fixed windows.**
- Meta hook rate = 3-second plays / impressions; hold rate = ThruPlays (15s or complete) / 3-second plays.
- TikTok: 2-second views / impressions, and 6-second / 2-second views.
- These are industry conventions, not native platform metrics. Vendor benchmarks (for example a Meta hook rate around 25-30%) are directional only; build your own baseline ([Motion](https://motionapp.com/library/glossary/hold-rate); [Billo](https://billo.app/blog/hook-rate/)).

**5. Replays now count as views on YouTube Shorts.**
Since 31 March 2025, a Shorts view counts every time a Short starts or replays. Monetization still uses "engaged views" ([TechCrunch](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted)).

**What Level 2 changes in the system**
- **Withhold the answer, not the subject.** Show the brand, product or topic early (by 2-5s), and hold back the result, the mechanism or the reveal. (Law 12; validator `BRAND`)
- **In ads, every curiosity loop closes inside the video.** Only the *desire* loop (wanting the result) may stay open for the click. (validator `UNCLOSED`, `WITHHOLD`)
- Design for the measurement windows: a loop opens by **2s/3s**, a second loop or a mini payoff by **~6s**, and a reason to stay past **15s**. (profiles in the validator)
- **Rewatch endings** are worth more on Shorts, where replays count as views. Check how a campaign counts views before relying on it.

---

## Level 3: The buyer and the law. What an ad loop may and may not do

**1. The opening loop depends on what the viewer already knows.**
Eugene Schwartz's five awareness levels (*Breakthrough Advertising*, 1966): unaware, problem-aware, solution-aware, product-aware, most aware ([Copyblogger](https://www.copyblogger.com/stages-of-awareness)). An unaware viewer won't open a loop about your product. A most-aware viewer only needs the deal.

**2. Meta prohibits asserting or implying the viewer's personal attributes.**
Health, medical conditions, finances, religion and similar can't be asserted or implied about the viewer. "Do you have diabetes?" is disallowed; "New diabetes treatment available" is allowed ([Meta: personal attributes](https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/)). The health and wellness policy adds age targeting rules for weight-loss and supplement ads and prohibits content that creates negative self-perception ([Meta: health and wellness](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness)).

**3. Fake testimonials are illegal in the US, including AI-generated ones.**
The FTC's Consumer Reviews and Testimonials Rule (16 CFR Part 465, in force 21 October 2024) bans fake reviews and testimonials, explicitly including AI-generated ones and people who don't exist or have no real experience with the product. Undisclosed insider testimonials are also covered. Civil penalties apply for knowing violations; recent FTC letters cite up to about $53,000 per violation ([FTC press release](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials); [FTC Q&A](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)).

**4. Health claims need real science.**
The FTC's Health Products Compliance Guidance (December 2022) requires "competent and reliable scientific evidence" for health benefit claims, generally randomized controlled human trials. You can't make claims through testimonials that you couldn't substantiate yourself ([FTC guidance PDF](https://www.ftc.gov/system/files/ftc_gov/pdf/Health-Products-Compliance-Guidance.pdf)).

**5. There is no "AI exemption", and the people who make the ads can be liable.**
The FTC's Operation AI Comply (from September 2024) targets deceptive AI claims under existing law ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes)). By 2026 enforcement continued. Cases flagged productivity claims based on user perception instead of measurement, and charged **vendors who supplied deceptive marketing materials**, not only the sellers ([Holland & Knight, 2026](https://www.hklaw.com/en/insights/publications/2026/08/operation-ai-comply-2-years-later-continued-enforcement)).

**What Level 3 changes in the system**
- Ad chains are chosen by **awareness level** (`05-ads-playbook.md`, section 2).
- **Problem and identity loops in ads are told in first person** ("I used to wake up at 3am") or as general statements, never "Do you have / Are you...". (validator `PERSONAL_ATTR`)
- **Proof loops need real proof.** Every claim in a loop map carries `evidence`. No real customers or AI people posing as customers. (validator `CLAIM`, `CLAIM_LANG`)
- An AI agent that writes ads is the "vendor" here. The **compliance gate is mandatory** (Stage 5 of `04-pipeline.md`).

---

## Level 4: The system. How to make any agent follow it, every time

**1. A technique becomes a system when it has a shared language, a process, checkable outputs, and feedback.**
- **Shared language**: a loop is a data object (engine, type, layer, open, close, promise, payoff, stakes, claim). Every person and agent describes videos the same way (`03-loop-library.md`).
- **Process with gates**: fixed stages that each produce a file and must pass a check before the next stage (`04-pipeline.md`).
- **Machine-checkable output**: the loop map (`*.loopmap.json`) can be validated automatically. Rules don't depend on memory or mood.
- **Feedback**: retention data is mapped back onto the loop map, so lessons become rules (`07-measurement-and-learning.md`).

**2. Claude Code can enforce it.**
- **Subagents**: Markdown files with YAML frontmatter in `.claude/agents/` (`name` and `description` required; `tools` and `model` optional) ([docs](https://code.claude.com/docs/en/sub-agents)). Each stage gets a role.
- **Hooks**: a `PostToolUse` hook with matcher `Edit|Write` runs after a file is written. Exit code 2 shows the hook's message to Claude, so a failing loop map is reported back immediately ([docs](https://code.claude.com/docs/en/hooks)).
- **Portable protocol**: for agents outside Claude Code, `AGENT-PROTOCOL.md` is a self-contained system prompt with the same rules and output contract.

**3. Test one variable at a time, and don't trust one metric.**
Hook rate judges the opening loop; hold rate judges the chain. Don't crown a winner on hook rate alone ([Billo](https://billo.app/blog/hook-rate/)).

---

## What the deep research overturned

| Surface belief | What the research says | System rule |
|---|---|---|
| "We remember unfinished things, so leave loops open" | The memory effect doesn't hold in general. The urge to finish does, when people care. | Make it relevant (Law 6). Show progress. Always pay off. |
| "Hold back as much as possible" | TikTok and Google data favour showing the product or message in the first 2-5s | Withhold the answer, not the subject (Law 12) |
| "Vaguer = more curious" | Clickbait didn't add curiosity and reads as manipulative | One specific withheld detail (Law 5) |
| "Ask the viewer: Are you struggling with X?" | Meta prohibits implying the viewer's personal attributes | First person or general framing in ads |
| "The CTA can hold back a bonus to force the click" | Meta: withholding information = low-quality ad | Only the desire loop stays open |
| "Generate UGC testimonials with AI avatars" | FTC rule bans fake and AI-generated testimonials | Real people, real experience, typical results |
| "Rewatch endings are a gimmick" | Shorts counts every replay as a view | Design rewatch endings for Shorts |
| "Loops are a scripting trick" | Attention is measured in 2/3/6/15s windows, on visuals and audio too | Loops on every layer, timed to the windows |
