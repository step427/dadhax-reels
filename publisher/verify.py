#!/usr/bin/env python3
"""Did the posts actually go up? Asks Instagram, not the queue.

Nick, 2026-11-28: "I need to set up some type of verification system to make
sure it goes up ... shoot me a text message if the post doesn't go up."

The publisher can only report on runs that happen. GitHub drops congested
scheduled runs outright (seen 8/14), and a dropped run writes no log, sends no
failure email and leaves nothing to notice. This check runs on its OWN schedule
and counts what is really on the account today, so it catches every failure the
same way: an empty queue, a bad token, a Meta outage, a run that never fired.

    python publisher/verify.py           check now, alert if behind
    python publisher/verify.py --quiet   same, no alert (print only)

Expected posts by Central clock time, with about 3 hours of grace after each
slot, because GitHub has been running the schedule 2-3 hours late:
    before 1pm: no check · 1pm: 1 · 6pm: 2 · 11pm: 3
    00:00-03:59 checks YESTERDAY for the full 3, so the run that lands just
    past midnight in summer (CDT) still grades the right day.
"""
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alert                                   # noqa: E402
from publish import TZ, POSTS_PER_DAY, call, creds   # noqa: E402

PROFILE = "https://www.instagram.com/nicksdadhax/"


def expected(now):
    """(day being graded, posts that should be live by now)."""
    if now.hour < 4:
        return (now - timedelta(days=1)).date(), POSTS_PER_DAY
    if now.hour < 13:
        return now.date(), 0
    if now.hour < 18:
        return now.date(), 1
    if now.hour < 23:
        return now.date(), 2
    return now.date(), POSTS_PER_DAY


def live_on(day, c):
    r = call("GET", f"{c['IG_USER_ID']}/media",
             {"fields": "timestamp,permalink", "limit": 25,
              "access_token": c["META_ACCESS_TOKEN"]})
    out = []
    for m in r.get("data", []):
        t = datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(TZ)
        if t.date() == day:
            out.append((t, m.get("permalink", "")))
    return sorted(out)


def main():
    quiet = "--quiet" in sys.argv
    now = datetime.now(TZ)
    day, want = expected(now)
    if not want:
        print(f"{now:%H:%M} Central: too early to grade {day}, nothing expected yet")
        return
    say = (lambda *a, **k: None) if quiet else alert.notify
    c = creds()
    try:
        live = live_on(day, c)
    except Exception as e:
        # a dead token is the likeliest cause, and it kills every slot after it
        say("DadHax: can't check Instagram",
            f"The post check couldn't read the account ({type(e).__name__}). "
            "The Meta token may have expired, which also stops posting.")
        print(f"CHECK FAILED: {e}")
        sys.exit(1)
    got = len(live)
    for t, link in live:
        print(f"  live {t:%H:%M}  {link}")
    print(f"{day}: {got} live, {want} expected by {now:%H:%M} Central")
    if got >= want:
        return
    short = want - got
    say(f"DadHax: {short} post{'s' if short > 1 else ''} missing",
        f"{day:%a %m/%d}: {got} of {want} posts are live on Instagram"
        f" as of {now:%I:%M %p} Central. Floor is {POSTS_PER_DAY}/day.",
        link=PROFILE)
    print(f"::error title=Posts missing::{got} of {want} live for {day}")
    sys.exit(1)


if __name__ == "__main__":
    main()
