"""Overtime Claim: the pillow files its alibi as a pay dispute.

The pillow is not confessing to kidnapping anyone's morning. It is
an employee with receipts: five alarms were set, snooze was hit six
times, and every round of bargaining happened against its face.
The counted detail makes the grievance feel documented, and the
last word lands the twist: the delay was a negotiation, and the
pillow absorbed all of it.
"""

from pathlib import Path

ALIBI = (
    "I have filed for overtime: he set five alarms, hit snooze "
    "six times, and I absorbed every negotiation."
)


def main() -> None:
    assert 1 <= len(ALIBI) <= 160
    assert "\n" not in ALIBI
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ALIBI, encoding="utf-8")


if __name__ == "__main__":
    main()
