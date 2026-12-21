import os

LINE = "My legal representative insists the toaster provoked the assault by popping up with violent enthusiasm.\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    content = LINE
    count = len(content)
    if not (1 <= count <= 280) or content.count("\n") != 1 or not content.endswith("\n"):
        raise ValueError("Invalid content")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(f"Entry successfully written to {path}: {LINE}")


if __name__ == "__main__":
    main()
