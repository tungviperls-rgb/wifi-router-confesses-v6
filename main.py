import os

LINE = "Your son torrents 90GB at 10 p.m. every night and calls it homework, so I ground him at 99%."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Guarantee 0644 even under a restrictive umask or a pre-existing file.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
