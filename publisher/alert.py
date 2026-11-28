"""Push one alert to Nick's phone. Free, no account: ntfy.sh.

Why not a text: Google Voice has no API for sending, Twilio needs paid US carrier
registration (A2P 10DLC) before it will deliver, and the email-to-text gateways
are being shut down one carrier at a time. ntfy is a free phone app that shows a
push notification, with sound, the moment a message lands on a private topic.

Setup (Nick, about 2 minutes, once):
  1. Install "ntfy" from the Play Store and subscribe to your topic name.
  2. GitHub repo, then Settings > Secrets and variables > Actions >
     New repository secret. Name: NTFY_TOPIC, value: the same topic name.
The topic name works like a password, so it lives in a GitHub Secret and never
in this PUBLIC repo. Without the secret, alerts print to the log only and the
run still goes red, which sends GitHub's failure email.

Messages carry no secrets: a filename, a count and a link, nothing else.
"""
import os
import urllib.request


def notify(title, body, urgent=True, link=None):
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    print(f"ALERT: {title} | {body}")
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
