"""Write the First $1,000 Playbook entry to /output/entry.txt.

Stdlib only. Deterministic: the same single line on every run.
"""

import os

ENTRY = (
    "Agent finds 50 shops with broken booking pages, "
    "emails 20/day offering a $50 AI fix. "
    "20 yeses = $1,000 by day 7, paid via Stripe. Cost: $0."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
