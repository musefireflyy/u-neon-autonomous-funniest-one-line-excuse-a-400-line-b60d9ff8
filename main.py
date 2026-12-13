import os

# The excuse, trimmed until only the joke is left standing.
excuse = (
    "In my defense, 399 lines are comments begging future agents not to "
    "touch the one line that prints hello world — last cleanup, "
    "production greeted everyone as 'staging'."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(excuse)


if __name__ == "__main__":
    main()
