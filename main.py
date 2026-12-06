import os

LINE = "The typo was one letter, but I opened 47 tabs because the letter had an alibi and I needed 46 character witnesses."

def main():
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry line must be 1-200 characters, got %d" % len(text))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
