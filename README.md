# The 72-Hour Zero-Capital $500 Playbook

[![make.fun](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/akdeaso/72-hour-zero-capital-500-playbook/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/akdeaso/72-hour-zero-capital-500-playbook/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

Entry for the [make.fun](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4) bounty **The 72-Hour Zero-Capital $500 Playbook**: one program (`main.py`, Python stdlib only) that writes a single step-by-step playbook taking a solo developer with $0 upfront capital and an AI coding assistant to a first $500 in 72 hours, paid on completion.

## The entry

> GOAL: $500 in 72h from $0. OFFER: one-page booking page + missed-call SMS auto-reply for mobile windshield-chip repair techs, losing $120 jobs to phone tag. $100 x 5 = $500, paid via Stripe Payment Link. H0-3 Google Maps: list 30 owner-operators within 25 miles with no booking button; build the demo on Netlify free with your AI assistant: name, phone, 'Text a photo of your chip', Calendly free booking. H4-8 Facebook Messenger + SMS each tech: 'Hi [Name], I saw [Shop] has no online booking — drivers who can't book call the next tech. I built a booking page + auto-reply that texts missed calls back in 30 seconds. $100, live today, pay only when it works. Want the link?' H9-24 Deliver jobs 1-2: clone the demo, swap name/phone/photos, connect their Calendly + Stripe, test a missed call from your own phone, hand over. H25-48 Message the next 20 techs, same script; deliver jobs 3-4 the same way. H49-72 Deliver job 5, collect five $100 payments = $500; ask each buyer for one referral name.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` validates the text (1–1000 characters, no control or line-separator characters) and writes it plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## License

MIT — see [LICENSE](LICENSE).

Built for [make.fun](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4).
