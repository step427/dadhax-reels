"""Alert Nick's phone two ways: a TEXT from his Google Voice number, and ntfy.

TEXT (Google Voice relay, Verified end to end 2026-11-19, Nick: "just got your
text. Yep, works great"): an email from Nick's Gmail to the GV relay address
goes out as a text from the GV number (ends 4821) to his cell. Only HIS Gmail
can use the relay, so GitHub can't send it directly. It POSTs to the Website
Forms Apps Script (the same `demo-feedback` hook the client tools use), and
that script, running as Nick, does the GmailApp.sendEmail to the relay.
Needs, once:
  - the 3-line `text_nick` branch pasted into that script's doPost
    (client-demos tools/recordings/README.md "Alerts to Nick")
  - GitHub secret GV_HOOK_KEY = the script's FEEDBACK_KEY
Correction 11/28: this file first said "Google Voice has no API for sending".
True of an API, wrong for this brain: the relay above already existed.

ntfy (backup push, free): a phone app that shows a notification the moment a
message lands on a private topic.

Setup (Nick, about 2 minutes, once):
  1. Install "ntfy" from the Play Store and subscribe to your topic name.
  2. GitHub repo, then Settings > Secrets and variables > Actions >
     New repository secret. Name: NTFY_TOPIC, value: the same topic name.
The topic name works like a password, so it lives in a GitHub Secret and never
in this PUBLIC repo. Without the secret, alerts print to the log only and the
run still goes red, which sends GitHub's failure email.

Messages carry no secrets: a filename, a count and a link, nothing else.
"""
import json
import os
import urllib.request
from datetime import datetime, timezone

# Website Forms Apps Script. Already public in client-demos wrangler.toml; the
# key that makes it act is the secret, not this URL.
GV_HOOK_URL = ("https://script.google.com/macros/s/AKfycbzzI0CNMYQmPlhqw5fIgYgqzxS4rWI1-"
               "4dvrXQWmDCaM8tA_AkHS3MkGex3VSRAmX6h/exec")
NOTICE = "[TEXT NICK] [NOTICE ONLY - not a change request, do not apply] "


def text_nick(title, body):
    """Google Voice text via the Apps Script relay. True only if the script said ok."""
    key = os.environ.get("GV_HOOK_KEY", "").strip()
    if not key:
        print("  (no GV_HOOK_KEY secret set: no text)")
        return False
    msg = f"{title}: {body}"[:280]
    payload = {"form": "demo-feedback", "key": key, "client": "dadhax-ig",
               "text": NOTICE + msg, "page": "publisher", "email": "publisher@nicksdadhax.com",
               "sent": datetime.now(timezone.utc).isoformat(), "notice": True, "text_nick": True}
    req = urllib.request.Request(GV_HOOK_URL, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "text/plain;charset=utf-8"},
                                 method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            ok = json.load(r).get("ok") is True
    except Exception as e:                       # an alert must never crash a run
        print(f"  text send failed: {type(e).__name__}: {e}")
        return False
    print("  text: sent" if ok else "  text: script did not say ok")
    return ok


def notify(title, body, urgent=True, link=None):
    print(f"ALERT: {title} | {body}")
    if urgent:                                   # a text for real misses; reposts are push-only
        text_nick(title, body)
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if not topic:
        print("  (no NTFY_TOPIC secret set: log only)")
        return False
    headers = {"Title": title.encode("ascii", "ignore").decode(),
               "Priority": "high" if urgent else "default",
               "Tags": "rotating_light" if urgent else "repeat"}
    if link:
        headers["Click"] = link
    req = urllib.request.Request(f"https://ntfy.sh/{topic}", data=body.encode(),
                                 headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=20):
            return True
    except Exception as e:                       # an alert must never crash a run
        print(f"  ntfy send failed: {type(e).__name__}: {e}")
        return False
