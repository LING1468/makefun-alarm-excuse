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
