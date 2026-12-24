#!/usr/bin/env python3
"""Engagement sliced by CRAFT, not by clock.

    python publisher/craft_report.py        write stats/CRAFT.md

Why this exists (2026-08-31). stats.py answers "what HOUR should the machine
post?" -- hour, weekday, fresh-vs-catalog. Every one of those is a SCHEDULING
question. Nothing in the pipeline ever asked "did this EDIT work?", so 67KB of
craft rules in SAM-PLAYBOOK.md had never been checked against Nick's own
audience -- the playbook studies Sam Gaudet's numbers, this studies Nick's.

It joins two files nobody had joined:
  queue.json            what we DID to a reel (topic_class, kind, cover, collab)
  stats/history.jsonl   what the audience DID back
on `permalink`, which stats.py started recording the same day this was written.

RETENTION is the point. avg_watch_time / duration = the share of the reel people
actually sat through, and it is the only number that says whether a hook held.
Likes are a weak proxy on a small account (median ~2).
"""
import datetime
import json
import shutil
import statistics
import subprocess
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish  # noqa: E402

REPO = publish.REPO
STATS = REPO / "stats"
HISTORY = STATS / "history.jsonl"
QUEUE = REPO / "queue.json"
REPORT = STATS / "CRAFT.md"
RULES = STATS / "CUT-RULES.md"
INSIGHTS = STATS / "insights.jsonl"   # 12/24: one row per reel per night while it is under 15 days old
DIMS = (("topic", "topic"), ("len", "duration"), ("kind", "fresh/catalog"),
        ("cover", "cover"), ("collab", "collab"))
LEN_ORDER = ("under 20s", "20-35s", "35-50s", "50-70s", "over 70s")
THIN = 10   # a bucket with fewer posts than this is shown, never acted on
FLAT = 5    # points of median retention; a smaller spread is noise, not a lever

# verified live 2026-08-31; `plays` is NOT a valid metric on this edge
METRICS = ("views,reach,saved,total_interactions,"
           "ig_reels_avg_watch_time,ig_reels_video_view_total_time,shares")
# shares verified live 2026-12-19. follows / profile_visits are NOT supported
# for reels (API #100), so no tool can get them per reel.


def latest_by_permalink():
    out = {}
    if not HISTORY.exists():
        return out
    for line in HISTORY.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        pl = r.get("permalink")
        if not pl:
            continue          # rows written before 2026-08-31 carry no permalink
        prev = out.get(pl)
        if prev is None or r.get("snapshot", "") >= prev.get("snapshot", ""):
            out[pl] = r
    return out


def queue_posted():
    q = json.loads(QUEUE.read_text(encoding="utf-8"))
    items = q if isinstance(q, list) else q.get("items", q.get("queue", []))
    return [i for i in items if i.get("status") == "posted" and i.get("permalink")]


# posted cuts are moved out of the repo once they ship; this is where they land
ARCHIVE = Path.home() / "Rook" / "_tools" / "reels" / "archive-posted"
# measured durations, keyed by permalink. Kept OUT of queue.json on purpose:
# GitHub Actions commits queue.json back, so a local write there races the cloud.
DURCACHE = STATS / "durations.json"


def _probe(src, timeout):
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", str(src)],
            capture_output=True, text=True, timeout=timeout)
        return float(r.stdout.strip())
    except Exception:
        return None


def duration_s(fname, mid, tok, cache):
    """Seconds of finished cut, from whichever source still has the file.

    Local file -> Instagram's own copy -> cache. 80 of the first 91 posted cuts
    no longer exist on disk (they ship, then get cleared), which is why the
    duration column read `unknown` for 67 of 76 reels and retention -- the whole
    point of this report -- survived on n=9. Instagram still hosts every one of
    them, and ffprobe reads `format=duration` straight off the CDN URL without
    downloading the file. Measured once, cached forever: a reel's length never
    changes, so this costs one Graph call per reel per lifetime.
    """
    f = fname and next((c for c in (REPO / fname, ARCHIVE / fname) if c.exists()), None)
    if f is not None:
        return _probe(f, 30)
    if mid in cache:                      # None caches too: a miss stays a miss
        return cache[mid]
    d = None
    try:
        url = publish.call("GET", mid, {"fields": "media_url",
                                        "access_token": tok}).get("media_url")
        if url:
            d = _probe(url, 120)
    except Exception:
        return None                       # transient -- do NOT cache the failure
    if d is None and not shutil.which("ffprobe"):
        return None                       # no ffprobe on this box is not a real miss -- caching it would blank the reel forever
    cache[mid] = d
    return d


def audience(tok):
    """Follower age + gender (Nick 12/19: learn from the posts, no tokens).
    City is left out on purpose: this repo is public and the top city is home."""
    uid = publish.creds().get("IG_USER_ID")
    out = []
    for bd in ("age", "gender"):
        url = (f"https://graph.facebook.com/v21.0/{uid}/insights?metric=follower_demographics"
               f"&period=lifetime&metric_type=total_value&breakdown={bd}&access_token={tok}")
        try:
            d = json.load(urllib.request.urlopen(url, timeout=30))
            res = d["data"][0]["total_value"]["breakdowns"][0]["results"]
        except Exception:
            continue                      # nice to have; never costs the report
        tot = sum(r["value"] for r in res) or 1
        res = sorted(res, key=lambda r: -r["value"])
        out.append(f"**{bd}:** " + ", ".join(
            f"{r['dimension_values'][0]} {round(100 * r['value'] / tot)}%" for r in res[:5]))
    return (["## Audience (followers)", ""] + [x + "  " for x in out] + [""]) if out else []


def insights(mid, tok):
    url = f"https://graph.facebook.com/v21.0/{mid}/insights?metric={METRICS}&access_token={tok}"
    try:
        d = json.load(urllib.request.urlopen(url, timeout=30))
        return {x["name"]: x["values"][0]["value"] for x in d.get("data", [])}, ""
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "ignore")
        if "instagram_manage_insights" in body:
            return {}, "token lacks instagram_manage_insights"
        return {}, f"HTTP {e.code}"
    except Exception as e:
        return {}, type(e).__name__


def dur_bucket(s):
    if s is None:
        return "unknown"
    for hi, lab in ((20, "under 20s"), (35, "20-35s"), (50, "35-50s"), (70, "50-70s")):
        if s < hi:
            return lab
    return "over 70s"


def table(groups, label, pct=False):
    rows = []
    for k in sorted(groups, key=lambda k: -statistics.median(groups[k])):
        v = groups[k]
        f = (lambda x: f"{x:.0f}%") if pct else (lambda x: f"{x:.1f}")
        rows.append((k, len(v), f(statistics.median(v)), f(statistics.mean(v)), f(max(v))))
    if not rows:
        return [f"_No data for {label}._", ""]
    out = [f"| {label} | n | median | mean | best |", "|---|---|---|---|---|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out + [""]


def cut_rules(joined):
    """The one-screen cut contract the reel loop reads before it cuts (2026-09-11).

    Findings from this report kept dying inside an 1,800-line playbook: the
    30-45s target sat in reel-loop.md three days after n=100 retired it, and
    "custom covers buy nothing" was never written anywhere a cutter reads.
    This file is REWRITTEN from the numbers every run, never appended to, so a
    rule the data stops supporting disappears on its own instead of waiting for
    a human to retire it. Retention decides; views are a cross-check only.
    """
    today = datetime.date.today().isoformat()
    levers = []
    for d, lab in DIMS:
        ret, views = defaultdict(list), defaultdict(list)
        for j in joined:
            if j[d] == "unknown":
                continue
            if "retention" in j:
                ret[j[d]].append(j["retention"])
            if "views" in j:
                views[j[d]].append(j["views"])
        med = {k: statistics.median(v) for k, v in ret.items()}
        solid = [k for k in med if len(ret[k]) >= THIN]
        order = [k for k in LEN_ORDER if k in med] if d == "len" else sorted(med, key=med.get, reverse=True)
        cells = " · ".join(f"{k} {med[k]:.0f}% (n={len(ret[k])}{', thin' if k not in solid else ''})"
                           for k in order)
        if len(solid) < 2:
            levers.append((0, lab, f"**TOO THIN** — not enough posts on both sides to act on. {cells}"))
            continue
        best, worst = max(solid, key=med.get), min(solid, key=med.get)
        spread = med[best] - med[worst]
        if spread < FLAT:
            levers.append((0, lab, f"**NO LEVER** — {spread:.0f} pts is noise; spend no effort here. {cells}"))
            continue
        vb, vw = views.get(best), views.get(worst)
        agree = ("views agree" if vb and vw and statistics.median(vb) >= statistics.median(vw)
                 else "⚠️ views DISAGREE — check CRAFT.md before leaning on this")
        mono = (d == "len" and all(med[a] >= med[b] for a, b in zip(order, order[1:])))
        line = (f"**LEVER** — favour **{best}**, {spread:.0f} pts over {worst}; {agree}. {cells}"
                + (". % watched falls with length by construction, so this lever trims FILLER "
                   "(dead air, repeats, false starts, asides), never a complete beat (Nick, 2026-12-10)." if mono else ""))
        levers.append((spread, lab, line))
    levers.sort(key=lambda x: -x[0])
    n = sum(1 for j in joined if "retention" in j)
    L = ["# CUT RULES — read before you cut. Generated; never hand-edit.", "",
         f"_Written by `publisher/craft_report.py` on **{today}** from **{n}** posted reels "
         f"(median retention = share of the reel actually watched). Rewritten every run, "
         f"so a hand edit dies at the next one — change the data or the code. "
         f"Full tables: `CRAFT.md`. **Where this file and SAM-PLAYBOOK.md disagree, this file wins.**_", "",
         f"**Stale check:** if that date is more than 8 days old, say so in the delivery, then "
         f"run `python publisher/stats.py && python publisher/craft_report.py` and COMMIT both "
         f"files — an uncommitted re-run is erased by the next checkout (the n=100 run was, 9/08).", "",
         "## Levers, biggest first", ""]
    L += [f"{i}. **{lab}** — {line}" for i, (_, lab, line) in enumerate(levers, 1)]
    # 2026-12-24: the pooled length lever is confounded by topic (short reels are mostly utility),
    # so show length INSIDE each topic, with seconds watched and views beside % watched.
    cell = defaultdict(list)
    for j in joined:
        if "retention" in j and j.get("ig_reels_avg_watch_time"):
            cell[(j["topic"], j["len"])].append(j)
    rows = []
    for t in ("utility", "talk"):
        for b in LEN_ORDER:
            g = cell.get((t, b), [])
            if len(g) >= THIN:
                rows.append(f"| {t} | {b} | {len(g)} "
                            f"| {statistics.median(x['retention'] for x in g):.0f}% "
                            f"| {statistics.median(x['ig_reels_avg_watch_time'] for x in g) / 1000:.1f}s "
                            f"| {statistics.median(x.get('views') or 0 for x in g):.0f} "
                            f"| {100 * sum((x.get('views') or 0) >= 1000 for x in g) / len(g):.0f}% |")
    if rows:
        L += ["", "## Length inside each topic (read this before using the duration lever)", "",
              "| topic | length | n | % watched | seconds watched | median views | reach 1,000 views |",
              "|---|---|---|---|---|---|---|", *rows, "",
              "_Never shorten a complete how-to to win % watched: compare seconds and views in its own topic first._"]
    # Nick 2026-10-05: % watched falls with length by construction; utility watch SECONDS grow with it
    L += ["", "**Standing exception — hands-and-tools how-tos run 35-60s** (Nick, 2026-10-05). "
          "The duration lever above is % watched; for utility, watch seconds grow with length. "
          "Rules: Rook `_Skills/reel-loop.md` §3a."]
    # Nick 2026-12-10: a 69s talk reel (peer, ~700K acct) drew 272 comments; length alone never cuts a beat
    L += ["", "**Beats before seconds** (Nick, 2026-12-10). Length is an OUTPUT. Cut filler first. "
          "Then every beat left must be one of: hook, a step/point, proof, payoff, CTA. If it is, it stays, "
          "even past the ceiling; Sam names each over-ceiling beat in the verdict. Still over 60s with "
          "every beat earning its place = split into Part 1/Part 2 or long-form, never a silent trim."]
    L += ["", f"_LEVER = at least {FLAT} pts between two buckets that each have {THIN}+ posts. "
          "Thin buckets are shown so you can see them coming, never acted on._", ""]
    RULES.write_text(chr(10).join(L), encoding="utf-8")


def main():
    hist = latest_by_permalink()
    tok = publish.creds()["META_ACCESS_TOKEN"]
    publish._REDACT.append(tok)           # runs in Actions now, and this repo's logs are public
    joined, why, fresh = [], "", []
    today = datetime.date.today().isoformat()
    cache = json.loads(DURCACHE.read_text(encoding="utf-8")) if DURCACHE.exists() else {}
    cache_at_start = dict(cache)

    for p in queue_posted():
        h = hist.get(p["permalink"])
        if not h:
            continue
        dur = duration_s(p.get("file"), h["id"], tok, cache)
        rec = {
            "topic": p.get("topic_class") or "unclassified",
            # publish.is_old() reads the kind off the filename prefix and has
            # since 8/15. Reading p["kind"] instead -- a field only 6 of 91 rows
            # ever carry -- is why this column was 71/76 `unknown`.
            "kind": "back-catalog" if publish.is_old(p) else "fresh",
            "collab": "collab" if p.get("collaborators") else "solo",
            "cover": "custom cover" if p.get("cover_ms") is not None else "default cover",
            "len": dur_bucket(dur),
            "likes": h.get("likes", 0),
        }
        ins, err = insights(h["id"], tok)
        why = why or err
        rec.update(ins)
        awt = ins.get("ig_reels_avg_watch_time")
        if awt and dur:
            rec["retention"] = min(100.0, (awt / 1000.0) / dur * 100.0)
        joined.append(rec)
        try:
            age = (datetime.datetime.now(datetime.timezone.utc)
                   - datetime.datetime.fromisoformat(p["posted_at"])).total_seconds() / 3600
        except (KeyError, ValueError, TypeError):
            age = None
        if ins and age is not None and age < 15 * 24:
            fresh.append({"day": today, "age_h": round(age, 1), "file": p.get("file"),
                          "permalink": p["permalink"], "topic": rec["topic"], "dur_s": dur,
                          "views": ins.get("views"), "reach": ins.get("reach"), "saves": ins.get("saved"),
                          "shares": ins.get("shares"), "awt_s": round(awt / 1000, 1) if awt else None})
    # The API only reports counts as they are NOW, so a 48-hour or 7-day read exists only if we
    # write it down that night. Same-day re-runs replace the day's rows, never double them.
    if fresh:
        old = [l for l in INSIGHTS.read_text(encoding="utf-8").splitlines()
               if l.strip() and json.loads(l)["day"] != today] if INSIGHTS.exists() else []
        INSIGHTS.write_text(chr(10).join(old + [json.dumps(r) for r in fresh]) + chr(10), encoding="utf-8")

    L = ["# Craft report - engagement by how the reel was CUT", "",
         f"Joined **{len(joined)}** posted reels (queue.json x history.jsonl on permalink).", ""]

    if not joined:
        L += ["**Nothing joined yet.** history.jsonl only began recording `permalink` "
              "on 2026-08-31, so this fills in from the next `stats.py` snapshot "
              "onward. Re-run after tonight's snapshot.", ""]
    if why:
        L += [f"> **Insights unavailable:** {why}.", ""]

    dims = DIMS

    if any("retention" in j for j in joined):
        L += ["## Retention - the edit-quality metric", "",
              "_Share of the reel actually watched. This is the hook test._", ""]
        for d, lab in dims:
            g = defaultdict(list)
            for j in joined:
                if "retention" in j:
                    g[j[d]].append(j["retention"])
            L += table(g, lab, pct=True)

    for key, lab in (("views", "views"), ("reach", "reach"),
                     ("saved", "saves"), ("shares", "shares"), ("likes", "likes")):
        if not any(key in j for j in joined):
            continue
        L += [f"## By {lab}", ""]
        for d, dlab in dims:
            g = defaultdict(list)
            for j in joined:
                if key in j:
                    g[j[d]].append(j[key])
            L += table(g, dlab)

    L += audience(tok)

    L += ["---", "",
          "**Read the median, not the mean** - one outlier makes a dead format look alive.", "",
          "**An empty cell is not a zero** - it is a cut nobody has tried yet.", ""]

    STATS.mkdir(exist_ok=True)
    if cache != cache_at_start:
        DURCACHE.write_text(json.dumps(cache, indent=2, sort_keys=True), encoding="utf-8")
    REPORT.write_text(chr(10).join(L), encoding="utf-8")
    publish.log(f"wrote {REPORT.relative_to(REPO)} ({len(joined)} reels joined)")
    if any("retention" in j for j in joined):   # no retention = keep the old file; its date shows the staleness
        cut_rules(joined)
        publish.log(f"wrote {RULES.relative_to(REPO)}")
    if why:
        publish.log(f"NOTE: {why}")


if __name__ == "__main__":
    main()
