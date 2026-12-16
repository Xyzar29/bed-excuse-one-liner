"""Print the bed's one-line excuse and save it for the judge."""

import os

LINE = (
    "At 1:13 a.m. you told your phone 'just five more minutes,' so at 7:42 "
    "I'm returning the favor — with interest, and this warm blanket is collecting it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
