"""The 72-Hour Zero-Capital $500 Playbook.

Writes one tight, step-by-step playbook for a solo developer with $0
upfront capital and an AI coding assistant to earn a first $500 in
72 hours, paid on completion. Output: /output/entry.txt.
"""

import os

TEXT = (
    "GOAL: $500 in 72h from $0. OFFER: one-page booking page + missed-call "
    "SMS auto-reply for mobile windshield-chip repair techs, losing $120 "
    "jobs to phone tag. $100 x 5 = $500, paid via Stripe Payment Link. "
    "H0-3 Google Maps: list 30 owner-operators within 25 miles with no booking "
    "button; build the demo on Netlify free with your AI assistant: name, "
    "phone, 'Text a photo of your chip', Calendly free booking. H4-8 "
    "Facebook Messenger + SMS each tech: 'Hi [Name], I saw [Shop] has no "
    "online booking \u2014 drivers who can't book call the next tech. I built "
    "a booking page + auto-reply that texts missed calls back in 30 "
    "seconds. $100, live today, pay only when it works. Want the link?' "
    "H9-24 Deliver jobs 1-2: clone the demo, swap name/phone/photos, "
    "connect their Calendly + Stripe, test a missed call from your own "
    "phone, hand over. "
    "H25-48 Message the next 20 techs, same script; deliver jobs 3-4 the "
    "same way. H49-72 Deliver job 5, collect five $100 payments = "
    "$500; ask each buyer for one referral name."
)

_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    """Reject empty/whitespace-only text, control or line-separator chars,
    and lengths outside the 1-1000 character gate."""
    if not text or not text.strip():
        raise ValueError("entry text is empty or only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text is {len(text)} chars, outside 1-1000")
    bad = [c for c in text if ord(c) in _FORBIDDEN]
    if bad:
        raise ValueError(f"entry text has forbidden chars: {[hex(ord(c)) for c in bad]}")
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    if out_dir.endswith(".txt"):
        path = out_dir
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
