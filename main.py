import os

ENTRY = (
    "Fry one egg in a spoonful of chili crisp until the edges shatter like lace; "
    "break the runny yolk and let it duel the red oil for sauce duty."
)

assert 1 <= len(ENTRY) < 180


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "wb") as handle:
        handle.write(ENTRY.encode("utf-8") + b"\n")


if __name__ == "__main__":
    main()
