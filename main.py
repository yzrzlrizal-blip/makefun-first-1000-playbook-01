"""The First $1,000 Playbook.

Writes one short plan (at most 900 characters) to /output/entry.txt:
how someone with no audience and no capital makes $1,000 in the first
week with an AI agent -- the specific work, who pays, what it costs to
start, and how the money lands inside seven days.
"""

import os

PLAN = (
    "Day 1: pick one job -- AI missed-call text-back for local plumbers "
    "and dentists. Your agent builds a live demo in an afternoon: it "
    "answers a missed call by text in under a minute, books the job, "
    "and logs it. Cost to start: $0 -- free agent tier, free trial "
    "phone number, no ads. Day 2: the agent lists 100 nearby trades "
    "from Google Maps with slow or no replies, finds each owner's "
    "mobile, and drafts a short personal pitch linking your demo. "
    "Days 3-5: send 30 pitches a day by SMS or WhatsApp. Expect about "
    "10 replies, 5 calls, 2 buyers -- most say no, that is priced in. "
    "Price: $500 setup plus $49 a month, paid by card link before you "
    "install; 2 sales is $1,000. Days 6-7: install both, collect "
    "payment, ask each for one referral. First step today: build the "
    "demo and text it to yourself."
)


def main():
    # The gate is 1 to 900 characters of UTF-8 text; fail loudly
    # rather than submit an over-long plan.
    if not 1 <= len(PLAN) <= 900:
        raise SystemExit(f"plan is {len(PLAN)} characters, gate is 1-900")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
