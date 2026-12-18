"""Cold-email subject-line formula entry.

Candidates considered (formula + filled example, each under 40 words):
1. [Name], [metric gain] for [similar company]? / Maya, 23% fewer
   no-shows for Bright Dental?  -- specific, but no offer or next step.
2. [Company]'s [leak]: [number] a month / Harbor Dental's leak: 41
   empty chairs a month -- vivid, slightly accusatory, reads as bait.
3. Quick idea for [pain] at [company] / Quick idea for no-shows at
   Harbor Dental -- practical but generic; no proof or number.
4. Saw [trigger] -- [offer] for [team]? / Saw your second location
   open -- reminder texts for the front desk? -- timely, more slots.
5. [Name], [peer company] cut [pain metric] [%] -- want the playbook?
   / Maya, Bright Dental cut no-shows 23% -- want the playbook?
   -- peer proof, a number, a low-effort offer; four obvious slots.
6. [First name], [minutes] to fix [problem]? / Maya, 10 minutes to
   fix no-shows? -- short, but the fix claim is vague and salesy.
7. Noticed [detail] on [page] -- worth a look? / Noticed no online
   booking on your site -- worth a look? -- specific, weak payoff.

Winner: candidate 5 (23 words, 141 characters). The example is a
subject line a busy stranger can parse at a glance (her name, a peer,
a concrete result, a small ask), the example follows the formula slot
for slot, and the slots refill cleanly for another recipient or offer.
"""

import os

ENTRY = (
    "Formula: [Name], [peer company] cut [pain metric] [%] "
    "— want the playbook? "
    "Example: Maya, Bright Dental cut no-shows 23% — want the playbook?"
)


def main() -> None:
    # Gate: UTF-8 text of 1..280 characters, and under 40 words total.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    assert len(ENTRY.split()) < 40
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
