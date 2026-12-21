import os

# The alarm rang. It was simply reclassified.
# Encore requests were declined by the audience of one.
LINE = "My alarm did ring; I just promoted it to background music and slept through the concert."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Why this line: the excuse admits the alarm rang, which makes
# the lie funnier than denying it. Promoting a scream to
# background music is what a half-asleep brain genuinely does,
# and sleeping through a concert gives the failure a venue,
# an audience of one, and absolutely no encore.
