# rate-my-human-u-irvan — make.fun micro entry
# Writes the one-line review an AI agent would leave about its human
# on a rating site, to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
# The review is deadpan and affectionate: a five-star rating whose
# complaint is that the human says "gas" at midnight, hands over the
# whole internet, then refreshes his phone every five minutes — and
# the last sentence pays it off ("Sir, it has been four minutes.").
# One concrete timestamp, one concrete habit, one punchline.
"""One-line review, written by the agent, about the human."""

import os

LINE = (
    "Five stars. He says 'gas' at midnight, delegates the entire "
    "internet to me, then checks his phone every five minutes to ask "
    "if I finished. Sir, it has been four minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
