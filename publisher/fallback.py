#!/usr/bin/env python3
"""When the queue is empty: repost a proven winner, and say what to re-cut next.

Nick, 2026-11-28, after four dark days (11/25-11/28):
  "If the queue is empty, you start posting old shit from YouTube or you do
   re-cuts. ... look at the statistics for the cuts in the last week or two that
   did the best or of all time, and then you try to say or show the same exact
   thing but in a slightly different manner."

That is two jobs, and only one of them can run unattended in GitHub Actions:

1. REPOST (automatic, here). An empty queue no longer means a dark slot. The
   publisher picks the best-performing reel that has rested long enough and
   posts it again. Instagram fetches videos by URL, and raw.githubusercontent.com
   serves any old commit, so a pruned mp4 is still one link away. Nothing is
   re-uploaded. Every reel in the bank already went out once, so it already
   cleared every gate (kids, GO, Sam, privacy). This lane never sees an unposted
   or unreviewed frame.

2. RE-CUT (laptop, the reel loop). "Say the same thing in a different way" needs
   the raw footage and the cutting tools, and both live on the laptop.
   `recut_targets()` ranks what to re-cut and writes it to stats/RECUT-NEXT.md
   every run, so the reel loop starts from a list instead of a blank page.

    python publisher/fallback.py            print the repost bank and the re-cut list
    python publisher/fallback.py --write    also rewrite stats/RECUT-NEXT.md

Nick, 2026-12-22, after 33 of 75 posts in a month were reposts and the same
five came back every ~20 days (canoe pads went out on 12/21 in Minnesota):
  "I see posts that I know I saw basically like 2 weeks ago ... a little bit
   more variety ... obviously something pertinent to the current time."
Three changes to the bank, all in bank():
  * PROOF is likes OR reach. Likes run 0-20 here and missed reels Instagram
    showed to thousands. 31 eligible families became ~75.
  * SEASON. A reel whose title names a season only reposts inside it.
  * ROTATION. Longest-rested goes first, so the whole bank turns over before
    anything repeats, and a pick that echoes the last few posts waits.
A timely RE-FRAME of old footage (new hook, new caption) is a re-cut, and
that stays on the laptop with its gates: reel-loop "TIMELY FIRST".

Off switch: create an empty file `publisher/NO_REPOSTS` and push. The publisher
then goes back to failing red on an empty queue.
"""
import json
import re
import statistics
import sys
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
HISTORY = REPO / "stats" / "history.jsonl"
RECUT_OUT = REPO / "stats" / "RECUT-NEXT.md"
OFF_SWITCH = HERE / "NO_REPOSTS"
RAW = "https://raw.githubusercontent.com/step427/dadhax-reels/{sha}/{file}"

MIN_LIKES = 5        # "proven" = cleared 5 likes. 58 of 292 posts as of 11/28.
REST_DAYS = 14       # a reel's whole family (original + recuts + reposts) rests this long.
                     # 30 -> 14 on Nick's go, 2026-12-14: 26 eligible families instead of 17, no short day
RECENT_DAYS = 14     # Nick: "the last week or two"
RETENTION = REPO / "stats" / "retention.json"   # per-reel views; the reel loop rewrites it weekly
TIER_DAYS = 15       # rotation step: rested 60d+ goes before 45d, before 30d, before 15d
WEAK_PCT = 35        # 12/24: a reel that last held under 35% was pushed 1 of 6 times on repost, the rest 21 of 25
ECHO_LOOKBACK = 6    # a pick that shares a subject word with the last 6 posts waits its turn

# Minnesota calendar. Matched on TITLE + FILE only: captions mention canoes and
# mowers in passing inside evergreen lessons (26 false hits on 12/22). A queue
# row's own `season` field ("warm" | "cold" | "holiday" | "any") overrides the guess.
SEASONS = {
    "warm": ({4, 5, 6, 7, 8, 9, 10},
             r"canoe|kayak|\blawn|\bmow(er|ing)?\b|trimmer|weed ?whip|\bhose\b|sprinkler"
             r"|garden|melon|\bgrill|\bbbq|\bcooler\b|\bpool\b(?![ -]?noodle)|\bcamp(ing|fire|site)\b"),
    "cold": ({11, 12, 1, 2, 3},
             r"\bsnow|\bicy\b|\bice\b(?! cube)|shovel|frost|windshield|\bwinter"),
    # a holiday-framed re-cut never comes back in March
    "holiday": ({11, 12}, r"holiday|christmas|xmas|thanksgiving"),
}
_STOP = {"about", "after", "before", "every", "first", "other", "their", "there", "these",
         "those", "three", "under", "where", "which", "while", "without", "repost"}
MATCH_SECONDS = 300  # queue posted_at vs the API timestamp


def _ts(s):
    t = datetime.fromisoformat(s)
    if t.tzinfo is None:          # the first 21 rows (8/07) were written naive, Central
        from publish import TZ
        t = t.replace(tzinfo=TZ)
    return t


def likes_by_post(items):
    """{queue file -> latest like count}, joined on posting time.

    history.jsonl keys rows by IG media id and the queue never stored that id,
    so the join is on timestamp: the publisher writes posted_at seconds after
    Meta stamps the media. All 292 rows matched inside 5 minutes on 11/28.
    """
    if not HISTORY.exists():
        return {}
    last = {}
    for line in HISTORY.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r["id"] not in last or r["snapshot"] >= last[r["id"]]["snapshot"]:
            last[r["id"]] = r
    api = [(datetime.strptime(r["posted"], "%Y-%m-%dT%H:%M:%S%z"), r["likes"])
           for r in last.values()]
    out = {}
    for i in items:
        if i.get("status") != "posted" or not i.get("posted_at") or not api:
            continue
        t = _ts(i["posted_at"])
        when, likes = min(api, key=lambda a: abs((a[0] - t).total_seconds()))
        if abs((when - t).total_seconds()) <= MATCH_SECONDS:
            # key on the ROW, not the file: a repost shares its parent's filename
            out[id(i)] = likes
    return out


def family(item, by_file):
    """The root of a recut/repost chain, so cleatwall and its recuts rest together."""
    seen = set()
    while True:
        parent = item.get("repost_of") or item.get("recut_of")
        if not parent or parent in seen:
            return item["file"]
        seen.add(parent)
        if parent not in by_file:
            return parent
        item = by_file[parent]


def title_family(item):
    """Title key that groups separate source cuts of one lesson.

    family() follows repost_of/recut_of chains, so two different cuts of the
    same lesson (a 10/05 cut and a 10/06 "(10 numbered steps)" cut) were two
    families and reposted 3 days apart (12/08, 12/11). Key = title, lowercased,
    minus a "REPOST:" prefix and any "(...)" note. Same rule as the reel-find
    cooldown. Never raises: an odd title just means no key.
    """
    try:
        k = re.sub(r"\(.*?\)|^repost:\s*", "", str(item.get("title") or "").lower())
        return k.strip(" .?!") or None
    except Exception:
        return None


def _rows(q):
    items = q["items"]
    by_file = {}
    for i in items:
        by_file.setdefault(i["file"], i)    # first row = the original
    likes = likes_by_post(items)
    last_post = {}
    for i in items:
        if i.get("status") == "posted" and i.get("posted_at"):
            f = family(i, by_file)
            t = _ts(i["posted_at"])
            last_post[f] = max(last_post.get(f, t), t)
    return items, by_file, likes, last_post


def season_of(item):
    """'warm' | 'cold' | 'holiday' | None (evergreen)."""
    s = item.get("season")
    if s in SEASONS:
        return s
    if s:
        return None                        # "any", or a typo: evergreen, never silently benched
    text = f"{item.get('title') or ''} {item.get('file') or ''}"
    return next((name for name, (_, rx) in SEASONS.items() if re.search(rx, text, re.I)), None)


def out_of_season(item, now):
    s = season_of(item)
    return bool(s) and now.month not in SEASONS[s][0]


def reach_by_post():
    """({permalink: views}, proven-by-reach bar). Fails open to ({}, None) = likes only.

    The bar is the account's own outlier line (retention_gate.py: 3x median
    views, 555 on 12/21). stats/retention.json is a weekly laptop dump, which is
    fresh enough: nothing under REST_DAYS old can be picked anyway.
    """
    try:
        r = json.loads(RETENTION.read_text(encoding="utf-8"))
        views = {x["permalink"]: x["views"] for x in r["reels"]
                 if x.get("permalink") and x.get("views") is not None}
        bar = (r.get("test") or {}).get("outlier_is_views_at_least") \
            or 3 * statistics.median(views.values())
        return views, bar
    except Exception as e:
        print(f"fallback: no reach data, proof is likes only ({e!r})", file=sys.stderr)
        return {}, None


def _subjects(title):
    """Subject words of a title: 5+ letters, plural folded, no filler."""
    words = re.findall(r"[a-z]{5,}", str(title or "").lower())
    return {w[:-1] if w.endswith("s") else w for w in words} - _STOP


def bank(q, now):
    """Eligible reposts, next pick first. Each entry is (likes, original row, why).

    `why` = {views, rested (days), tier, season, echo}: what put the row where it is.
    """
    items, by_file, likes, last_post = _rows(q)
    views, bar = reach_by_post()
    last_title = {}
    posted = []
    for i in items:
        if i.get("status") == "posted" and i.get("posted_at"):
            posted.append(i)
            k, t = title_family(i), _ts(i["posted_at"])
            if k:
                last_title[k] = max(last_title.get(k, t), t)
    posted.sort(key=lambda i: _ts(i["posted_at"]))
    recent = set().union(*(_subjects(i.get("title")) for i in posted[-ECHO_LOOKBACK:]))
    # A family with a recut waiting in the queue (pending or hold) sits out: the
    # blade lesson posted 3x in 16 hours on 12/03-04 because the rest check only
    # saw what had already posted. Nick's go 2026-12-14. A recut parked on hold
    # forever blocks its family; drop the row to free it.
    recut_waiting = {family(i, by_file) for i in items
                     if i.get("status") != "posted" and i.get("recut_of")}
    out = []
    for i in items:
        if i.get("status") != "posted" or i.get("repost_of"):
            continue                       # originals only; a repost is never a source
        if family(i, by_file) in recut_waiting:
            continue
        if not i.get("src_commit"):
            continue                       # no recoverable video
        if i.get("no_repost") or i.get("collaborators"):
            continue                       # collabs re-invite the partner: never automatic
        n = likes.get(id(i)) or 0
        v = views.get(i.get("permalink")) or 0
        if n < MIN_LIKES and not (bar and v >= bar):
            continue                       # proven = 5+ likes OR reach past the outlier bar
        if out_of_season(i, now):
            continue
        fam_last = last_post[family(i, by_file)]
        rested = now - fam_last
        if rested < timedelta(days=REST_DAYS):
            continue
        # the rotation clock also counts another cut of the same lesson (title family)
        idle = (now - max(fam_last, last_title.get(title_family(i), fam_last))).days
        out.append((n, i, {"views": v, "rested": idle, "tier": min(idle // TIER_DAYS, 4),
                           "season": season_of(i),
                           "echo": bool(_subjects(i.get("title")) & recent)}))
    out = _rest_by_title(out, items, now)
    # Longest-rested tier first, so the bank turns over before anything repeats.
    # Inside a tier: not an echo of the last few posts, in season, utility (it
    # medians 7x talk on this account), then reach, then likes.
    # First of all: a reel people left early waits behind every other pick. Demoted, never
    # dropped, so a slot that would have posted still posts.
    weak = weak_files()
    out.sort(key=lambda x: (x[1]["file"] in weak, -x[2]["tier"], x[2]["echo"], not x[2]["season"],
                            x[1].get("topic_class") != "utility", -x[2]["views"], -x[0]))
    return out


def weak_files():
    """Files whose latest measured run held under WEAK_PCT of the reel. Fails open to none."""
    try:
        rows = json.loads(RETENTION.read_text(encoding="utf-8"))["reels"]
        last = {}
        for r in sorted(rows, key=lambda r: r["posted_at"]):
            if r.get("ratio_pct") is not None:
                last[r["file"]] = r["ratio_pct"]
        return {f for f, pct in last.items() if pct < WEAK_PCT}
    except Exception as e:
        print(f"fallback: hold check skipped ({e!r})", file=sys.stderr)
        return set()


def _rest_by_title(out, items, now):
    """Drop picks whose title family posted inside REST_DAYS (any chain).

    Fails open: any error, or nothing left after the filter, returns `out`
    unchanged (today's behaviour) so a slot that would have posted still posts.
    """
    try:
        last = {}
        for i in items:
            k = title_family(i)
            if k and i.get("status") == "posted" and i.get("posted_at"):
                t = _ts(i["posted_at"])
                last[k] = max(last.get(k, t), t)
        kept = [x for x in out
                if not (title_family(x[1]) in last
                        and now - last[title_family(x[1])] < timedelta(days=REST_DAYS))]
    except Exception as e:
        print(f"fallback: title-family rest skipped ({e!r})", file=sys.stderr)
        return out
    if out and not kept:
        print("fallback: every rested winner repeats a title family posted inside "
              f"{REST_DAYS}d; reposting anyway (old rule)", file=sys.stderr)
        return out
    return kept


def gate_fields(src, by_file=None):
    """The four reel-gate fields for a repost of `src`, honestly stamped.

    Before 12/08 the repost row carried none of them, so every auto-repost
    counted as an ungated post (gate count 1 went 8 -> 17 -> 22 in a week,
    BUILD-QUEUE #170). A repost is frames that already went out, so:
      arc_slot     "repost (empty-queue fallback)" -- it fills no arc slot
      pix          "P" -- the bank only holds 5+ like winners: proven by definition
      value_forms  the parent's, if it has a valid pair; else by topic class
      sam_verdict  the parent's own POST verdict if it had one; else
                   "REPOST <parent's first post date>" -- never an invented Sam POST
    """
    import reel_gate
    root = (by_file or {}).get(src["file"], src)     # the original row, not a repost
    vf = root.get("value_forms")
    if not (isinstance(vf, list) and len(set(vf)) == len(vf) == 2
            and set(vf) <= reel_gate.VALUE_FORMS):
        vf = (["idea", "implementation"] if root.get("topic_class") == "utility"
              else ["entertainment", "idea"])
    verdict = root.get("sam_verdict")
    if not (isinstance(verdict, str) and reel_gate.VERDICT.match(verdict.strip())):
        verdict = f"REPOST {str(root.get('posted_at', ''))[:10]}"
    return {"arc_slot": "repost (empty-queue fallback)", "pix": "P",
            "value_forms": list(vf), "sam_verdict": verdict}


def pick(q, now):
    """A new queue row that reposts the best rested winner, or None."""
    if OFF_SWITCH.exists():
        return None
    b = bank(q, now)
    if not b:
        return None
    likes, src, why = b[0]
    return {
        "file": src["file"],
        "title": f"REPOST: {src.get('title', src['file'])}",
        "status": "pending",
        "caption": src["caption"],
        "kind": "old",
        "topic_class": src.get("topic_class", "unknown"),
        "repost_of": src["file"],
        "video_url": RAW.format(sha=src["src_commit"], file=src["file"]),
        "cover_ms": src.get("cover_ms"),
        **gate_fields(src),
        "_note": (f"Auto-repost: queue was empty. Parent had {likes} likes, {why['views']} views; "
                  f"its lesson had rested {why['rested']} days"
                  + (f"; in season ({why['season']})" if why["season"] else "")
                  + ". Lane: Nick 2026-11-28 ('if the queue is empty, you start posting "
                  "old shit ... or re-cuts'); variety + season rules 2026-12-22."),
    }


def recut_targets(q, now, n=5):
    """What the reel loop should re-cut first: the 'say it differently' list.

    Order: the best of the last two weeks first (Nick's 'last week or two'), then
    the all-time best. A family recut in the last RECENT_DAYS is skipped, since it
    was just re-said. Reposts count for their parent.
    """
    items, by_file, likes, last_post = _rows(q)
    fam_likes = {}
    for i in items:
        n_ = likes.get(id(i))
        if n_ is None:
            continue
        f = family(i, by_file)
        if n_ > fam_likes.get(f, (-1, None))[0]:
            fam_likes[f] = (n_, i)
    recent_cut = {family(i, by_file) for i in items
                  if i.get("recut_of") and i.get("posted_at")
                  and now - _ts(i["posted_at"]) < timedelta(days=RECENT_DAYS)}
    cutoff = now - timedelta(days=RECENT_DAYS)
    recent, alltime = [], []
    for f, (n_, best) in fam_likes.items():
        if f in recent_cut or n_ < MIN_LIKES or out_of_season(best, now):
            continue
        (recent if _ts(best["posted_at"]) >= cutoff else alltime).append((n_, f, best))
    recent.sort(key=lambda x: -x[0])
    alltime.sort(key=lambda x: -x[0])
    return (recent + alltime)[:n]


def write_recut(q, now):
    rows = recut_targets(q, now)
    lines = [
        "# Re-cut next (written by the publisher every run)",
        "",
        "Nick's rule (2026-11-28): take what performed best in the last week or two,",
        "or of all time, and **say or show the same exact thing in a slightly different",
        "way**: new hook line, new opening frame, a different angle from the same raw,",
        "a tighter cut, a different payoff shot. Same lesson, new delivery.",
        "",
        "The reel loop works this list top-down **before** cutting anything new",
        "whenever cover is under 2 days. A re-cut sets `recut_of` to the file below.",
        "",
        "| # | Likes | Reel | Posted | Raw to re-cut from | What it says |",
        "|---|---|---|---|---|---|",
    ]
    for k, (n_, f, best) in enumerate(rows, 1):
        said = best.get("caption", "").split("\n\n")[1:2]
        said = (said[0] if said else best.get("title", "")).replace("|", "/")[:90]
        lines.append(f"| {k} | {n_} | `{f}` | {best['posted_at'][:10]} | "
                     f"`{best.get('source_raw', 'n/a')}` | {said} |")
    if not rows:
        lines.append("| - | - | nothing cleared the bar | - | - | - |")
    lines += ["", f"_Updated {now:%Y-%m-%d %H:%M} Central. Bar: {MIN_LIKES}+ likes; "
              f"recent = last {RECENT_DAYS} days._", ""]
    text = "\n".join(lines)
    old = RECUT_OUT.read_text(encoding="utf-8") if RECUT_OUT.exists() else ""
    # only the timestamp moved? leave the file alone so every run isn't a commit
    if old.split("_Updated")[0] != text.split("_Updated")[0]:
        RECUT_OUT.write_text(text, encoding="utf-8")


def main():
    sys.path.insert(0, str(HERE))
    from publish import TZ, load_queue
    q = load_queue()
    now = datetime.now(TZ)
    b = bank(q, now)
    print(f"repost bank: {len(b)} rested winners ({MIN_LIKES}+ likes or outlier reach, "
          f"{REST_DAYS}d floor, in season for month {now.month})"
          + ("  [OFF: publisher/NO_REPOSTS exists]" if OFF_SWITCH.exists() else ""))
    print("  likes  views  idle  topic    season  file   (next pick first; * = echoes a recent post)")
    for n_, i, w in b[:15]:
        print(f"  {n_:>5} {w['views']:>6} {w['rested']:>4}d  {i.get('topic_class', '?'):<8} "
              f"{w['season'] or '-':<6}  {i['file']}{' *' if w['echo'] else ''}")
    if b:
        print(f"  median likes in bank: {statistics.median(n for n, _, _ in b):.0f}")
    print("\nre-cut next:")
    for n_, f, best in recut_targets(q, now):
        print(f"  {n_:>4}  {f}  (best: {best['file']}, {best['posted_at'][:10]})")
    if "--write" in sys.argv:
        write_recut(q, now)
        print(f"\nwrote {RECUT_OUT.relative_to(REPO)}")


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    main()
