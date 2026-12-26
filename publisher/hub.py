#!/usr/bin/env python3
"""Stats hub (2026-12-25): ONE page for how @nicksdadhax is doing. Stdlib only.

    python publisher/hub.py            # rebuild queue-hub-4e9d2c.html from stats/ (no network)
    python publisher/hub.py --refresh  # also read YouTube/TikTok view counts with yt-dlp, if installed

Feeds (all already collected): stats/retention.json (weekly laptop dump, per-reel), stats/insights.jsonl
(nightly, reels under 15 days: fresher views + shares), queue.json (re-cut parents), stats/crossposts.json
(cross-post ledger, public URLs) -> stats/crossplatform.json (cached counts). Public view counts only; the
page is noindex and unlisted, like queue-b7f3a91c.html. Nothing private belongs in here.
"""
import html, json, subprocess, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "queue-hub-4e9d2c.html"
CT = timezone(timedelta(hours=-6))


def load(p, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return default


def refresh_cross():
    rows, cache = load(REPO / "stats/crossposts.json", []), load(REPO / "stats/crossplatform.json", {})
    for r in rows:
        try:
            out = subprocess.run(["yt-dlp", "--no-warnings", "--print", "%(view_count)s|%(like_count)s", r["url"]],
                                 capture_output=True, text=True, timeout=90).stdout.strip().splitlines()[-1]
            v, l = out.split("|")
            cache[r["url"]] = {"views": int(v), "likes": int(l) if l.isdigit() else None,
                               "read": datetime.now(CT).strftime("%Y-%m-%d")}
        except Exception as e:  # keep the last good number; never fail the nightly job
            print("cross-platform read failed:", r["url"], type(e).__name__)
    (REPO / "stats/crossplatform.json").write_text(json.dumps(cache, indent=1), encoding="utf-8")


def verdict(c, p):
    if not c or not p:
        return ""
    d, v = c["ratio_pct"] - p["ratio_pct"], c["views"] / max(p["views"], 1)
    return "WIN" if d >= 5 and v >= 0.8 else "LOSS" if d <= -5 or v < 0.5 else "TIE"


def main():
    if "--refresh" in sys.argv:
        refresh_cross()
    ret = load(REPO / "stats/retention.json", {"reels": [], "written": "?"})
    reels = {r["permalink"]: dict(r) for r in ret["reels"] if r.get("permalink")}
    items = load(REPO / "queue.json", {"items": []})["items"]
    shares, fresh = {}, ""
    for line in (REPO / "stats/insights.jsonl").read_text(encoding="utf-8").splitlines():
        try:
            i = json.loads(line)
        except Exception:
            continue
        pl = i.get("permalink")
        if pl and pl not in reels:  # posted since the weekly dump: build the row from the queue + nightly numbers
            q = next((x for x in items if x.get("permalink") == pl and x.get("posted_at")), None)
            if q:
                reels[pl] = {"permalink": pl, "file": i["file"], "title": q.get("title") or i["file"], "posted_at": q["posted_at"],
                             "views": 0, "reach": 0, "saves": 0, "awt_s": 0, "ratio_pct": 0}
        if pl in reels and i["day"] >= reels[pl].get("_day", ""):  # newest nightly row wins
            r = reels[pl]
            r["_day"] = i["day"]
            fresh = max(fresh, i["day"])
            for k_src, k in (("views", "views"), ("reach", "reach"), ("saves", "saves"), ("awt_s", "awt_s")):
                if i.get(k_src) is not None:
                    r[k] = i[k_src]
            shares[pl] = i.get("shares")
            if i.get("dur_s") and r["awt_s"]:
                r["ratio_pct"] = round(r["awt_s"] / i["dur_s"] * 100, 1)
    rows = sorted(reels.values(), key=lambda r: r["posted_at"], reverse=True)

    by_file = {}
    for r in sorted(ret["reels"], key=lambda r: r["posted_at"]):
        by_file.setdefault(r["file"], r)
    win = {}
    for it in items:
        if it.get("status") == "posted" and it.get("recut_of") and it.get("permalink"):
            win[it["permalink"]] = verdict(reels.get(it["permalink"]), by_file.get(it["recut_of"]))

    now = datetime.now(CT)
    day = lambda r: r["posted_at"][:10]
    today = now.date()
    def views_between(a, b):
        return sum(r["views"] for r in rows if a <= datetime.fromisoformat(day(r)).date() < b)
    w1 = views_between(today - timedelta(days=7), today + timedelta(days=1))
    w0 = views_between(today - timedelta(days=14), today - timedelta(days=7))
    delta = f"{(w1 - w0) / w0 * 100:+.0f}% vs the 7 days before ({w0:,})" if w0 else "no prior week to compare"
    days = [(today - timedelta(days=n)) for n in range(29, -1, -1)]
    per = [sum(r["views"] for r in rows if day(r) == d.isoformat()) for d in days]
    top, bw = max(per + [1]), 10
    bars = "".join(f'<rect x="{k*bw}" y="{100-int(v/top*96)}" width="{bw-2}" height="{int(v/top*96)}" fill="#c2410c">'
                   f'<title>{d:%b %d}: {v:,} views</title></rect>' for k, (d, v) in enumerate(zip(days, per)))
    n30 = sum(1 for r in rows if day(r) >= days[0].isoformat())
    top_week = max((r for r in rows if day(r) >= (today - timedelta(days=7)).isoformat()), key=lambda r: r["views"], default=None)

    esc = html.escape
    trs = []
    for r in rows:
        pl = r["permalink"]
        sh = shares.get(pl)
        v = win.get(pl, "")
        trs.append(f'<tr><td data-v="{day(r)}">{day(r)[5:]}</td><td><a href="{esc(pl)}">{esc(r["title"][:60])}</a></td>'
                   f'<td data-v="{r["views"]}">{r["views"]:,}</td><td data-v="{r["reach"]}">{r["reach"]:,}</td>'
                   f'<td data-v="{r["awt_s"] or 0}">{r["awt_s"] or 0}s</td><td data-v="{r["ratio_pct"]}">{r["ratio_pct"]}%</td>'
                   f'<td data-v="{r["saves"]}">{r["saves"]}</td><td data-v="{sh if sh is not None else -1}">{"" if sh is None else sh}</td>'
                   f'<td>{v}</td></tr>')
    cache, cross = load(REPO / "stats/crossplatform.json", {}), load(REPO / "stats/crossposts.json", [])
    crows = "".join(f'<tr><td>{esc(c["platform"])}</td><td><a href="{esc(c["url"])}">{esc(c["file"])}</a></td><td>{c["date"][5:]}</td>'
                    f'<td>{cache.get(c["url"], {}).get("views", "?"):,}</td><td>{cache.get(c["url"], {}).get("read", "not read yet")}</td></tr>'
                    if isinstance(cache.get(c["url"], {}).get("views"), int) else
                    f'<tr><td>{esc(c["platform"])}</td><td><a href="{esc(c["url"])}">{esc(c["file"])}</a></td><td>{c["date"][5:]}</td><td>?</td><td>not read yet</td></tr>'
                    for c in cross)
    tw = f'{esc(top_week["title"][:50])} ({top_week["views"]:,})' if top_week else "none"
    page = f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Stats hub — @nicksdadhax</title>
<style>:root{{color-scheme:light dark;--bg:#faf9f7;--fg:#1a1a1a;--mut:#6b6b6b;--card:#fff;--line:#e3e0da;--ac:#c2410c}}
@media(prefers-color-scheme:dark){{:root{{--bg:#16161a;--fg:#ececec;--mut:#9a9a9a;--card:#1f1f24;--line:#33333a;--ac:#fb923c}}}}
body{{margin:0;padding:18px;background:var(--bg);color:var(--fg);font:15px/1.5 -apple-system,Segoe UI,system-ui,sans-serif}}
main{{max-width:760px;margin:0 auto}}h1{{font-size:20px;margin:0}}h2{{font-size:15px;margin:26px 0 6px}}.mut{{color:var(--mut);font-size:13px}}
.big{{font-size:44px;font-weight:700;color:var(--ac);line-height:1.1}}.card{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;margin-top:12px}}
.sc{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:13px}}th,td{{padding:6px 7px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}}
th{{cursor:pointer;color:var(--mut)}}td:nth-child(2){{white-space:normal;min-width:180px}}a{{color:var(--ac)}}.slot{{border:2px dashed var(--line);border-radius:10px;padding:14px;color:var(--mut)}}</style>
<main><h1>@nicksdadhax stats hub</h1><div class="mut">Built {now:%Y-%m-%d %H:%M} Central · per-reel dump {esc(str(ret.get("written")))} · nightly rows through {fresh or "?"}</div>
<div class="card"><div class="mut">Views on reels posted in the last 7 days</div><div class="big">{w1:,}</div><div class="mut">{delta} (newest reels are still counting). Best this week: {tw}.</div></div>
<h2>Views by post day, last 30 days ({n30} reels)</h2><div class="card"><svg viewBox="0 0 300 100" width="100%" preserveAspectRatio="none" style="height:120px">{bars}</svg></div>
<h2>Every reel (tap a header to sort)</h2><div class="card sc"><table id="t"><thead><tr><th>Date</th><th>Reel</th><th>Views</th><th>Reach</th><th>Avg watch</th><th>% watched</th><th>Saves</th><th>Shares</th><th>Re-cut</th></tr></thead><tbody>{"".join(trs)}</tbody></table></div>
<div class="mut">Shares appear only for reels under 15 days old (nightly pull). Views and reach older than that come from the weekly dump. Re-cut = WIN / TIE / LOSS against the parent reel (% watched up 5+ points and views 80%+ of the parent = win).</div>
<h2>Other platforms</h2><div class="card sc"><table><thead><tr><th>Platform</th><th>Cross-post</th><th>Posted</th><th>Views</th><th>Read</th></tr></thead><tbody>{crows}</tbody></table></div>
<div class="mut">Only reels in stats/crossposts.json. Add a row there each time a reel is cross-posted.</div>
<h2>Retention curve</h2><div class="slot">Retention curve (needs Nick's tap in Muse). Second-by-second drop-off is the one number the Instagram API does not give us. Follows per reel also live only in Meta Business Suite.</div></main>
<script>document.querySelectorAll("#t th").forEach((h,i)=>h.onclick=()=>{{const b=document.querySelector("#t tbody"),d=h.d=-(h.d||-1);
[...b.rows].sort((x,y)=>{{const a=x.cells[i].dataset.v??x.cells[i].textContent,c=y.cells[i].dataset.v??y.cells[i].textContent;
return (isNaN(a)||isNaN(c)?String(a).localeCompare(c):a-c)*d}}).forEach(r=>b.appendChild(r))}})</script>"""
    OUT.write_text(page, encoding="utf-8")
    print("wrote", OUT.name, len(rows), "reels")


if __name__ == "__main__":
    main()
