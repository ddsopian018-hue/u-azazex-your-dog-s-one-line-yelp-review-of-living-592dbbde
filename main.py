import os

# The review: three named crimes (the eternal "in a minute", the unpaid
# cheese tax, the fake throw as a personality trait), then the one
# redeeming service no rival establishment offers -- a human who gives
# up the bed and sleeps on the floor beside the dog through 2 a.m.
# thunder. The verdict contradicts the rating, which is the joke and
# also the truth of living with a person.
LINE = (
    "2/5: 'In a minute' has lasted three winters, the cheese tax is "
    "unpaid, and he fake-throws like it's a personality \u2014 but at "
    "2 a.m. thunder he sleeps on the floor by my bed. "
    "Loyal, against policy."
)


def main() -> None:
    # Gate is 1..199 characters; fail loudly here rather than ship invalid.
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
