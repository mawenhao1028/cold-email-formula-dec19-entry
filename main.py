#!/usr/bin/env python3
"""Write a reusable cold-email subject-line formula plus one filled example."""

FORMULA = "[Name]: [measurable win] for [team], no [dreaded ask]"
EXAMPLE = "Dana: 3 fewer churn calls weekly, no demo"


def main():
    text = "{}\n{}\n".format(FORMULA, EXAMPLE)
    try:
        import os

        try:
            os.makedirs("/output", exist_ok=True)
        except Exception:
            pass
        with open("/output/entry.txt", "w", encoding="ascii") as f:
            f.write(text)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    raise SystemExit(0)
