"""Offline test for the not_before fence (BUILD-QUEUE #129). Never touches Instagram.
Run: python publisher/test_fence.py"""
import os, sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish

today = datetime.now(publish.TZ).strftime("%Y-%m-%d")
FUTURE, PAST = "2999-01-01", "2000-01-01"


def row(name, **kw):
    return {"file": name, "status": "pending", "topic_class": "utility", **kw}


def pick(items):
    return publish.claim_next({"items": items}, prefer_old=False)


# a launch reel fenced to a future day is skipped; the next eligible row goes
q = [row("launch.mp4", not_before=FUTURE), row("next.mp4")]
assert pick(q)["file"] == "next.mp4"
# nothing else eligible: the fenced row waits (the main loop reposts a winner instead)
assert pick([row("launch.mp4", not_before=FUTURE)]) is None
# ...but fenced_ok (the never-dark fallback) can still take it
assert publish.claim_next({"items": [row("launch.mp4", not_before=FUTURE)]}, False, fenced_ok=True)["file"] == "launch.mp4"
# a due or past not_before posts normally, in queue order
assert pick([row("a.mp4", not_before=PAST), row("b.mp4")])["file"] == "a.mp4"
assert pick([row("a.mp4", not_before=today), row("b.mp4")])["file"] == "a.mp4"
# rows with no not_before behave as before, and `earliest` is still ignored on purpose
assert pick([row("a.mp4", earliest=FUTURE), row("b.mp4")])["file"] == "a.mp4"
assert pick([row("a.mp4"), row("b.mp4")])["file"] == "a.mp4"
print("OK")
