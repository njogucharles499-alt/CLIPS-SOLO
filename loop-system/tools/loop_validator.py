#!/usr/bin/env python3
"""
Loop map validator - part of the Loop System (see loop-system/README.md).

Checks a *.loopmap.json file against the laws in loop-system/02-laws.md,
draws a timeline of every loop, and lists ERRORS (must fix before review)
and WARNINGS (should fix, or justify in the audit).

Usage:
  python3 loop-system/tools/loop_validator.py FILE.loopmap.json [--profile NAME] [--json]
  python3 loop-system/tools/loop_validator.py --profiles
  python3 loop-system/tools/loop_validator.py --hook   # Claude Code PostToolUse hook (reads hook JSON on stdin)

Exit codes: 0 = no errors (warnings allowed), 1 = errors or unreadable file,
2 = errors found in hook mode (Claude Code shows the report to Claude).

Standard library only. Python 3.8+.
"""
import json
import os
import re
import sys

# ---------------------------------------------------------------------------
# Profiles: timing rules per platform/format (see 02-laws.md and 05-ads-playbook.md)
#   hook     = first loop must open by this second
#   max_gap  = longest allowed stretch with no open loop (dead zone)
#   max_open = most loops open at once before viewers lose track
#   cadence  = longest allowed time between two new loops (re-hook rhythm)
#   tail     = seconds at the end allowed after the final close (tag / CTA)
#   brand    = ads: brand or product should be visible by this second
# ---------------------------------------------------------------------------
PROFILES = {
    "short": {"label": "TikTok / Reels / Shorts / podcast clips (15-90s)",
              "hook": 2.0, "max_gap": 3.0, "max_open": 4, "cadence": 8.0, "tail": 3.0, "brand": 3.0},
    "meta_ad": {"label": "Meta (Facebook / Instagram) feed or Reels ad",
                "hook": 3.0, "max_gap": 3.0, "max_open": 4, "cadence": 8.0, "tail": 4.0, "brand": 3.0},
    "youtube_instream": {"label": "YouTube skippable in-stream ad (skip button at 5s)",
                         "hook": 5.0, "max_gap": 4.0, "max_open": 4, "cadence": 10.0, "tail": 4.0, "brand": 5.0},
    "youtube_long": {"label": "YouTube long-form video (3 min+)",
                     "hook": 15.0, "max_gap": 20.0, "max_open": 5, "cadence": 60.0, "tail": 15.0, "brand": 15.0},
}

MODES = ("ad", "content", "clip")
RANKS = ("mega", "major", "mini")
ENGINES = ("curiosity", "suspense", "desire")
LAYERS = ("words", "visual", "audio", "edit", "text", "packaging", "series")
CLOSE_TYPES = ("answer", "twist", "partial", "callback", "product", "reveal")
AWARENESS = ("unaware", "problem_aware", "solution_aware", "product_aware", "most_aware")
TYPES = (
    "contradiction", "withheld_noun", "mystery", "flash_forward", "stakes", "countdown",
    "promise", "visual_tease", "character", "question_caption", "progress",
    "problem", "wrong_cause", "mechanism", "demo", "proof", "objection", "price", "offer",
    "identity", "desire", "rewatch", "series",
)
# Loops that may still be open when the video ends, per mode.
ALLOWED_OPEN_AT_END = {
    "ad": ("desire", "series", "rewatch"),
    "content": ("series", "rewatch"),
    "clip": ("series", "rewatch"),
}
SUPPORT_TYPES = ("rewatch", "series")
HANDOFF_TOLERANCE = 0.5   # a new loop may open up to 0.5s after a close ("close + open in one line")
REVEAL_TOLERANCE = 2.0    # product reveal counts as "the answer" if a loop closes within 2s of it

# Copy lint: (code, modes, regex, advice). Warnings only - a human/auditor decides.
LINT_RULES = [
    ("PERSONAL_ATTR", ("ad",),
     r"\b(are you|do you (have|suffer|struggle|feel)|if you('re| are| have| suffer| struggle)|is your|tired of being)\b"
     r"[^.?!\n]{0,40}\b(diabet\w*|depress\w*|anxi\w*|insomni\w*|sleep\w*|obes\w*|overweight|fat|acne|bald\w*|"
     r"hair loss|debt|broke|bankrupt\w*|adhd|pain|arthritis|erectile|infertil\w*|lonely|single|sick)\b",
     "Ad copy may assert or imply the viewer's personal attributes (health, finances, etc.). Meta's ad standards "
     "prohibit this (e.g. 'Do you have diabetes?'). Use first person ('I used to...') or describe the product."),
    ("WITHHOLD", ("ad",),
     r"(\b(click|tap|link|swipe)\b[^.?!\n]{0,40}\b(find out|to see|discover|reveal|learn which|learn what)\b)"
     r"|you won'?t believe",
     "Looks like a curiosity loop that only the click can close. Meta treats 'withholding information' and "
     "sensationalized language as low-quality ad content (reduced delivery or disapproval). Close curiosity "
     "loops inside the video; leave only the desire loop open."),
    ("ENGAGEMENT_BAIT", ("ad",),
     r"\b(comment|type|like|share|tag|react)\b[^.?!\n]{0,25}\b(yes|below|if you|a friend|this post)\b",
     "Possible engagement bait (asking for comments/likes/shares in an unnatural way). Meta penalizes this in ads."),
    ("VAGUE", MODES,
     r"\b(something crazy|you won'?t believe|this changes everything|mind[- ]?blowing|insane|"
     r"nobody is talking about|secret they don'?t want)\b",
     "Vague or sensational wording. Clickbait research: vague teasers don't add curiosity and read as "
     "manipulative. Name the specific situation and hold back ONE detail."),
]
CLAIM_PATTERN = re.compile(
    r"\b(cure[sd]?|heals?|prevents?|treatment for|guarantee[sd]?|clinically|proven|doctor[- ]recommended|"
    r"lose \d+|burns? fat|no side effects|100% (safe|natural)|overnight results|"
    r"\d+(\.\d+)?\s?(k|m|million|thousand)?\s?(views|followers|subscribers|sales|customers)|"
    r"(make|earn|made|earned) \$?\d+)", re.I)


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def is_score(x):
    return isinstance(x, int) and not isinstance(x, bool) and 1 <= x <= 5


def fmt(t):
    return "%.1fs" % t


def end_of(loop, dur):
    return loop["close"] if loop.get("close") is not None else dur


def valid_claim(c):
    return isinstance(c, dict) and str(c.get("text") or "").strip() and str(c.get("evidence") or "").strip()


def validate(doc, profile_name=None):
    errors, warnings = [], []

    def err(code, msg):
        errors.append({"code": code, "msg": msg})

    def warn(code, msg):
        warnings.append({"code": code, "msg": msg})

    def finish(loops, meta, pname, dur, stats):
        health = max(0, 100 - 15 * len(errors) - 5 * len(warnings))
        return {"ok": not errors, "errors": errors, "warnings": warnings, "loops": loops,
                "meta": meta, "profile": pname, "duration": dur, "stats": stats, "health": health}

    if not isinstance(doc, dict):
        err("SCHEMA", "The loop map must be a JSON object with 'meta' and 'loops'.")
        return finish([], {}, None, 0, {})
    meta = doc.get("meta") or {}
    mode = meta.get("mode")
    if mode not in MODES:
        err("SCHEMA", "meta.mode must be one of: %s." % ", ".join(MODES))
        mode = "content"
    pname = profile_name or meta.get("profile") or "short"
    if pname not in PROFILES:
        err("SCHEMA", "Unknown profile '%s'. Use one of: %s." % (pname, ", ".join(PROFILES)))
        pname = "short"
    P = PROFILES[pname]
    dur = meta.get("duration")
    if not is_num(dur) or dur <= 0:
        err("SCHEMA", "meta.duration must be the video length in seconds (a positive number).")
        return finish([], meta, pname, 0, {})
    raw = doc.get("loops")
    if not isinstance(raw, list) or not raw:
        err("SCHEMA", "'loops' must be a non-empty list. A video with no loops has nothing holding the viewer.")
        return finish([], meta, pname, dur, {})

    # ---- 1. Schema of each loop -------------------------------------------
    loops, seen = [], set()
    for i, lp in enumerate(raw):
        if not isinstance(lp, dict):
            err("SCHEMA", "Loop #%d is not an object." % (i + 1))
            continue
        lid = str(lp.get("id") or "loop#%d" % (i + 1))
        if lid in seen:
            err("SCHEMA", "Duplicate loop id '%s'." % lid)
        seen.add(lid)
        bad = []
        for field, allowed in (("rank", RANKS), ("engine", ENGINES), ("type", TYPES), ("layer", LAYERS)):
            if lp.get(field) not in allowed:
                bad.append("%s must be one of [%s]" % (field, ", ".join(allowed)))
        if not str(lp.get("question") or "").strip():
            bad.append("question is empty (write the viewer's question in their own words)")
        o, c = lp.get("open"), lp.get("close")
        if not is_num(o) or o < 0 or o > dur:
            bad.append("open must be a time in seconds between 0 and the duration")
        if c is not None and (not is_num(c) or (is_num(o) and c <= o) or c > dur + 0.01):
            bad.append("close must be null (still open at the end) or a time after open, within the duration")
        for f in ("promise", "stakes"):
            if not is_score(lp.get(f)):
                bad.append("%s must be a whole number from 1 to 5" % f)
        if c is not None:
            if not is_score(lp.get("payoff")):
                bad.append("payoff must be a whole number from 1 to 5 for a loop that closes")
            if lp.get("close_type") not in CLOSE_TYPES:
                bad.append("close_type must be one of [%s]" % ", ".join(CLOSE_TYPES))
        if bad:
            err("SCHEMA", "Loop %s: %s." % (lid, "; ".join(bad)))
        else:
            item = dict(lp)
            item["id"] = lid
            loops.append(item)
    if errors:
        return finish(loops, meta, pname, dur, {})

    # ---- helpers on the time axis -----------------------------------------
    step = 0.1
    samples = [round(k * step, 2) for k in range(int(round(dur / step)))]

    def open_at(t, exclude_support=False):
        return [lp for lp in loops if lp["open"] <= t < end_of(lp, dur)
                and not (exclude_support and lp["type"] in SUPPORT_TYPES)]

    covered = [bool(open_at(t)) for t in samples]
    coverage = 100.0 * sum(covered) / len(covered)
    first_open = min(lp["open"] for lp in loops)
    last_needed = dur - P["tail"]

    # ---- 2. Hook: a loop opens inside the hook window (Law 3) -------------
    if first_open > P["hook"]:
        err("HOOK", "First loop opens at %s. On %s the first specific loop must open by %s - in the first line "
                    "AND the first frame." % (fmt(first_open), P["label"], fmt(P["hook"])))

    # ---- 3. Mega loop (Law 4) ----------------------------------------------
    megas = [lp for lp in loops if lp["rank"] == "mega"]
    if not megas:
        err("MEGA", "No mega loop. One question must frame the whole video (rank: \"mega\").")
    else:
        if min(m["open"] for m in megas) > P["hook"]:
            warn("MEGA", "The mega loop opens at %s. Open the main question inside the hook window (%s)."
                 % (fmt(min(m["open"] for m in megas)), fmt(P["hook"])))
        if mode in ("content", "clip"):
            for m in megas:
                if m.get("close") is not None and m["close"] < 0.7 * dur:
                    warn("MEGA", "Mega loop %s is answered at %s (%d%% of the video). When the main question is "
                                 "answered early, viewers leave - close it in the last 30%%."
                         % (m["id"], fmt(m["close"]), int(100 * m["close"] / dur)))

    # ---- 4. Dead zones: always at least one loop open (Law 1) -------------
    gap_start = None
    for t, cov in zip(samples, covered):
        inside = first_open <= t <= last_needed
        if inside and not cov:
            if gap_start is None:
                gap_start = t
        elif gap_start is not None:
            length = t - gap_start
            if length > P["max_gap"]:
                err("DEAD_ZONE", "%s to %s: %s with no open loop (max %s). Viewers scroll here - open a loop "
                                 "before the previous one closes." % (fmt(gap_start), fmt(t), fmt(length), fmt(P["max_gap"])))
            gap_start = None
    if gap_start is not None and last_needed - gap_start > P["max_gap"]:
        err("DEAD_ZONE", "%s to %s: no open loop before the ending." % (fmt(gap_start), fmt(last_needed)))

    # ---- 5. Handoff: open before close (Law 2) ----------------------------
    for lp in loops:
        c = lp.get("close")
        if c is None or c >= last_needed:
            continue
        others = [m for m in loops if m is not lp and m["open"] <= c + HANDOFF_TOLERANCE and end_of(m, dur) > c]
        if not others:
            err("HANDOFF", "Loop %s closes at %s while no other loop is open. Open the next question before (or in "
                           "the same line as) this answer." % (lp["id"], fmt(c)))

    # ---- 6. Capacity (Law 9) ------------------------------------------------
    peak, peak_t = 0, 0.0
    for t in samples:
        n = len(open_at(t, exclude_support=True))
        if n > peak:
            peak, peak_t = n, t
    if peak > P["max_open"]:
        warn("OVERLOAD", "%d loops open at %s (max %d). Too many open questions confuse - close one first."
             % (peak, fmt(peak_t), P["max_open"]))

    # ---- 7. Unclosed loops (Law 8, Law 12, trust) --------------------------
    allowed = ALLOWED_OPEN_AT_END[mode]
    for lp in loops:
        if lp.get("close") is None and lp["type"] not in allowed:
            extra = ""
            if mode == "ad":
                extra = (" In ads only the desire loop may stay open: Meta treats withholding information to force "
                         "a click as low-quality ad content.")
            elif mode == "clip":
                extra = " A hook that the clip never pays off is a fake hook (and fails the campaign's payoff check)."
            err("UNCLOSED", "Loop %s (%s) is never closed.%s" % (lp["id"], lp["type"], extra))

    # ---- 8. Payoff >= promise (Law 8) ---------------------------------------
    for lp in loops:
        if lp.get("close") is not None and lp["payoff"] < lp["promise"]:
            err("PAYOFF", "Loop %s promises %d/5 but pays off %d/5. Raise the payoff or tone down the promise - "
                          "a weak payoff reads as clickbait and costs trust." % (lp["id"], lp["promise"], lp["payoff"]))

    # ---- 9. Escalation (Law 7) ------------------------------------------------
    spoken = sorted([lp for lp in loops if lp["layer"] == "words" and lp["rank"] in ("major", "mini")
                     and lp["type"] not in SUPPORT_TYPES], key=lambda x: x["open"])
    if len(spoken) >= 3:
        k = max(1, len(spoken) // 3)
        first = sum(lp["stakes"] for lp in spoken[:k]) / float(k)
        last = sum(lp["stakes"] for lp in spoken[-k:]) / float(k)
        if last < first:
            warn("ESCALATION", "Stakes fall from %.1f to %.1f across the video. Each new loop should raise the "
                               "stakes or the strangeness." % (first, last))

    # ---- 10. Layer stacking (Law 10) ----------------------------------------
    used = set(lp["layer"] for lp in loops) - {"series"}
    if len(used) < 2:
        warn("LAYERS", "All loops are on the '%s' layer. Stack at least one visual, audio, text or edit loop so "
                       "tension survives when the words close a loop." % (sorted(used)[0] if used else "?"))

    # ---- 11. Re-hook cadence (Law 11) ------------------------------------------
    opens = sorted(lp["open"] for lp in loops if lp["open"] <= last_needed)
    checkpoints = opens + [last_needed]
    for a, b in zip(checkpoints, checkpoints[1:]):
        if b - a > P["cadence"]:
            warn("CADENCE", "No new loop between %s and %s (%s). Add a mini loop or pattern interrupt at least "
                            "every %s." % (fmt(a), fmt(b), fmt(b - a), fmt(P["cadence"])))

    # ---- 12. Ads: subject early, answer late, desire open (Law 12) ----------
    if mode == "ad":
        if meta.get("awareness") not in AWARENESS:
            warn("AWARENESS", "Set meta.awareness (%s). The opening loop depends on what the viewer already knows."
                 % ", ".join(AWARENESS))
        b = meta.get("brand_first_at")
        if not is_num(b):
            warn("BRAND", "Set meta.brand_first_at (second the brand/product is first visible or named).")
        elif b > P["brand"]:
            warn("BRAND", "Brand/product first appears at %s. TikTok and Google data favour showing it within the "
                          "first ~2-5s. Withhold the answer, not the subject." % fmt(b))
        r = meta.get("product_reveal_at")
        if not is_num(r):
            warn("REVEAL", "Set meta.product_reveal_at (second the product is presented as the answer).")
        else:
            answers = [lp for lp in loops if lp.get("close") is not None and
                       (lp.get("close_type") == "product" or abs(lp["close"] - r) <= REVEAL_TOLERANCE)]
            if not answers:
                warn("REVEAL", "No loop is answered at the product reveal (%s). Reveal the product as the answer "
                               "to an open problem/mechanism question, or it feels like an interruption." % fmt(r))
        if not [lp for lp in loops if lp["type"] == "desire"]:
            warn("DESIRE", "No desire loop. End ads with the result the viewer wants still open - closed only by "
                           "trying the product.")

    # ---- 13. Clips: every spoken loop traceable to the source ----------------
    if mode == "clip":
        for lp in loops:
            if lp["layer"] == "words" and not str(lp.get("source") or "").strip():
                err("SOURCE", "Loop %s has no 'source' timestamp. Every spoken loop in a clip must point to the "
                              "original moment so nobody's words are taken out of context." % lp["id"])

    # ---- 14. Claims need evidence ------------------------------------------------
    for lp in loops:
        if lp.get("claim") is not None and not valid_claim(lp.get("claim")):
            err("CLAIM", "Loop %s has a claim without 'text' and 'evidence'. No evidence, no claim." % lp["id"])

    # ---- 15. Copy lint ---------------------------------------------------------------
    texts = []
    beats = doc.get("beats")
    if not isinstance(beats, list) or not beats:
        warn("BEATS", "No beats listed, so spoken lines and on-screen text were not checked for risky wording.")
        beats = []
    for bt in beats:
        if not isinstance(bt, dict):
            continue
        t0 = bt.get("t") if is_num(bt.get("t")) else None
        t1 = bt.get("end") if is_num(bt.get("end")) else t0
        for field in ("say", "text"):
            s = str(bt.get(field) or "")
            if s:
                texts.append((t0, t1, s))
    copy = meta.get("copy") or {}
    if isinstance(copy, dict):
        for field, s in copy.items():
            if isinstance(s, str) and s.strip():
                texts.append((None, None, s))
    for code, modes, pattern, advice in LINT_RULES:
        if mode not in modes:
            continue
        hits = []
        for t0, t1, s in texts:
            m = re.search(pattern, s, re.I)
            if m:
                where = ("at " + fmt(t0)) if t0 is not None else "in the copy"
                hits.append("'%s' %s" % (m.group(0).strip(), where))
        if hits:
            warn(code, "%s -> %s" % ("; ".join(hits[:3]), advice))
    claimed = [lp for lp in loops if valid_claim(lp.get("claim"))]
    claim_hits = []
    for t0, t1, s in texts:
        m = CLAIM_PATTERN.search(s)
        if not m:
            continue
        if t0 is None:
            covered_by_claim = bool(claimed)
        else:
            covered_by_claim = any(lp["open"] <= t1 and end_of(lp, dur) >= t0 for lp in claimed)
        if not covered_by_claim:
            claim_hits.append("'%s' %s" % (m.group(0), ("at " + fmt(t0)) if t0 is not None else "in the copy"))
    if claim_hits:
        warn("CLAIM_LANG", "%s -> claim-like wording with no loop 'claim' + 'evidence' covering it. Results, "
                           "health, money and guarantee claims must be true and provable." % "; ".join(claim_hits[:3]))

    stats = {"coverage_pct": round(coverage, 1), "loops": len(loops), "peak_open": peak,
             "first_open": first_open, "mega": [m["id"] for m in megas],
             "open_at_end": [lp["id"] for lp in loops if lp.get("close") is None]}
    return finish(loops, meta, pname, dur, stats)


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------
def render_timeline(loops, dur, width=60):
    scale = width / float(dur)

    def col(t):
        return min(width, max(0, int(round(t * scale))))

    labels = [" "] * (width + 8)
    for pos in range(0, width + 1, 10):
        lab = "%ds" % int(round(pos / scale))
        for k, ch in enumerate(lab):
            if pos + k < len(labels):
                labels[pos + k] = ch
    out = [" " * 11 + "".join(labels).rstrip(),
           " " * 11 + "".join("|" if p % 10 == 0 else "-" for p in range(width + 1))]
    for lp in sorted(loops, key=lambda x: (x["open"], x["id"])):
        a = col(lp["open"])
        if lp.get("close") is None:
            bar = " " * a + "[" + "=" * max(0, width - a - 1) + ">"
        else:
            b = max(col(lp["close"]), a + 1)
            bar = " " * a + "[" + "=" * max(0, b - a - 1) + "]"
        name = ("%s %s" % (lp["id"], lp["rank"]))[:10].ljust(10)
        q = lp["question"] if len(lp["question"]) <= 50 else lp["question"][:47] + "..."
        out.append("%s %s %s/%s: %s" % (name, bar.ljust(width + 1), lp["type"], lp["layer"], q))
    cov = []
    for p in range(width):
        t = (p + 0.5) / scale
        cov.append("#" if any(lp["open"] <= t < end_of(lp, dur) for lp in loops) else ".")
    out.append("%s %s  (# = a loop is open, . = nothing holding the viewer)" % ("coverage".ljust(10), "".join(cov)))
    return "\n".join(out)


def render(result, path=""):
    meta = result.get("meta") or {}
    lines = []
    title = meta.get("title") or os.path.basename(path) or "loop map"
    prof = PROFILES.get(result.get("profile") or "", {}).get("label", "?")
    lines.append("LOOP MAP: %s" % title)
    lines.append("mode=%s | profile=%s (%s) | duration=%s" % (meta.get("mode"), result.get("profile"), prof,
                                                              fmt(result.get("duration") or 0)))
    if result.get("loops") and result.get("duration"):
        lines.append("")
        lines.append(render_timeline(result["loops"], result["duration"]))
    if result["errors"] or result["warnings"]:
        lines.append("")
    if result["errors"]:
        lines.append("ERRORS - must fix before review (%d):" % len(result["errors"]))
        for e in result["errors"]:
            lines.append("  [%s] %s" % (e["code"], e["msg"]))
    if result["warnings"]:
        lines.append("WARNINGS - fix or justify in the audit (%d):" % len(result["warnings"]))
        for w in result["warnings"]:
            lines.append("  [%s] %s" % (w["code"], w["msg"]))
    s = result.get("stats") or {}
    lines.append("")
    lines.append("RESULT: %s | loop health %d/100 | coverage %s%% | peak open loops %s | loops %s | open at end: %s"
                 % ("PASS" if result["ok"] else "FAIL", result["health"], s.get("coverage_pct", "-"),
                    s.get("peak_open", "-"), s.get("loops", "-"), ", ".join(s.get("open_at_end") or []) or "none"))
    return "\n".join(lines)


def load(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def hook_main():
    """PostToolUse hook: validate *.loopmap.json files right after Claude writes or edits them."""
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    path = str((data.get("tool_input") or {}).get("file_path") or "")
    if not path.endswith(".loopmap.json"):
        return 0
    if not os.path.isabs(path):
        path = os.path.join(data.get("cwd") or os.getcwd(), path)
    try:
        doc = load(path)
    except Exception as exc:
        sys.stderr.write("Loop map %s is not valid JSON: %s\n" % (path, exc))
        return 2
    result = validate(doc)
    report = render(result, path)
    if not result["ok"]:
        sys.stderr.write(report + "\n\nFix the ERRORS above in %s (Loop System, 02-laws.md).\n" % path)
        return 2
    if result["warnings"]:
        msg = "Loop validator: PASS with %d warning(s) for %s:\n%s" % (
            len(result["warnings"]), path,
            "\n".join("[%s] %s" % (w["code"], w["msg"]) for w in result["warnings"]))
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}}))
    return 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except Exception:
            pass
    if "--hook" in argv:
        return hook_main()
    if "--profiles" in argv:
        for name, p in PROFILES.items():
            print("%-17s %s | hook %s, max dead zone %s, max open %d, new loop every %s, brand by %s"
                  % (name, p["label"], fmt(p["hook"]), fmt(p["max_gap"]), p["max_open"], fmt(p["cadence"]),
                     fmt(p["brand"])))
        return 0
    args = [a for a in argv if not a.startswith("--")]
    profile = None
    if "--profile" in argv:
        i = argv.index("--profile")
        if i + 1 < len(argv):
            profile = argv[i + 1]
            args = [a for a in args if a != profile]
    if not args:
        print(__doc__)
        return 1
    worst = 0
    for path in args:
        try:
            doc = load(path)
        except Exception as exc:
            print("Cannot read %s: %s" % (path, exc))
            worst = 1
            continue
        result = validate(doc, profile)
        if "--json" in argv:
            out = dict(result)
            out.pop("loops", None)
            print(json.dumps(out, indent=2))
        else:
            print(render(result, path))
            if len(args) > 1:
                print("\n" + "-" * 72 + "\n")
        if not result["ok"]:
            worst = 1
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
