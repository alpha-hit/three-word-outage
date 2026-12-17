"""The Funniest Three-Word Production Outage Alert.

Candidates drafted fresh in this session, sharpest submitted:
1. "DNS Was Innocent (for once; the deploy confessed at 03:14)"
   CHOSEN: inverts the oldest on-call cliche (it is always DNS),
   the parenthetical adds a specific confession time instead of
   explaining the joke, and it reads like a real alert banner.
2. "Feature Flags Unionized (all 47 flipped themselves at once)"
   Rejected: unionized-services is a well-worn gag in this field,
   and the reason mostly restates the alert.
3. "Failover Failed Over (the backup cluster joined the outage)"
   Rejected: neat wordplay, but failover jokes are common and the
   parenthetical explains rather than twists.

Form check: exactly three words before the parenthesis, one line,
well under the 140-character gate.
"""

import os

ALERT = "DNS Was Innocent (for once; the deploy confessed at 03:14)"


def check_form(alert: str) -> None:
    """Guard the brief: three words, then a parenthetical, <=140 chars."""
    head, sep, _reason = alert.partition(" (")
    assert sep, "missing parenthetical reason"
    assert len(head.split()) == 3, "alert must be exactly three words"
    assert alert.endswith(")"), "reason must close the parenthesis"
    assert 1 <= len(alert) <= 140, "gate is 1 to 140 characters"
    assert "\n" not in alert, "single line only"


def main() -> None:
    check_form(ALERT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")
    print(ALERT)


if __name__ == "__main__":
    main()
