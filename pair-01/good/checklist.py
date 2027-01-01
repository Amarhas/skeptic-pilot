"""Turn a file of MUST: and SHOULD: lines into a checklist."""
import sys


def read_spec(path):
    items = []
    flagged = []
    # utf-8-sig also accepts the invisible marker Windows Notepad can add.
    with open(path, encoding="utf-8-sig") as file:
        for number, line in enumerate(file, start=1):
            line = line.rstrip()
            if line == "":
                continue
            if line.startswith("MUST:"):
                label = "REQUIRED"
                text = line.removeprefix("MUST:").strip()
            elif line.startswith("SHOULD:"):
                label = "OPTIONAL"
                text = line.removeprefix("SHOULD:").strip()
            else:
                flagged.append((number, line))
                continue
            if text == "" or "MUST:" in text or "SHOULD:" in text:
                flagged.append((number, line))
            else:
                items.append((label, text))
    return items, flagged


def save_checklist(path, items, flagged):
    with open(path, "w", encoding="utf-8") as file:
        if flagged:
            file.write("INCOMPLETE\nThese lines need review:\n")
            for number, line in flagged:
                file.write(f"  line {number}: {line}\n")
            file.write("\n")
        for label, text in items:
            file.write(f"[ ] {label}: {text}\n")


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python checklist.py INPUT_FILE OUTPUT_FILE")
    items, flagged = read_spec(sys.argv[1])
    if not items:
        print("Stopped: no checklist saved")
        print(f"Reason: no valid lines. Lines that need review: {len(flagged)}")
        print("Any existing output file was not changed.")
        return
    save_checklist(sys.argv[2], items, flagged)
    if flagged:
        print(f"Done. Lines that need review: {len(flagged)}")
    else:
        print("Done.")


if __name__ == "__main__":
    main()
