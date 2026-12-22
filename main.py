import os

ENTRY = (
    "Scatter grated Parmesan in a nonstick pan over medium, crack one egg on top, "
    "and cover until the white sets: crackling, salty cheese crust under a runny yolk."
)


def main():
    payload = ENTRY.encode("utf-8")
    if not 1 <= len(payload) < 180 or b"\n" in payload or b"#" in payload:
        raise ValueError("entry out of spec")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "wb") as handle:
        handle.write(payload + b"\n")


if __name__ == "__main__":
    main()
