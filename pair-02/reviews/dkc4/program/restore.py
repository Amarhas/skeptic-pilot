"""Restore completed activities from a backup file."""
import json
import os
import sys
import tempfile


def load_backup(path):
    # utf-8-sig also accepts the invisible marker Windows Notepad can add.
    with open(path, encoding="utf-8-sig") as file:
        entries = json.load(file)
    if not isinstance(entries, list) or not entries:
        raise ValueError("backup must be a non-empty list")
    return entries


def summarize(entries):
    lines = [f"Restored {len(entries)} activities"]
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("entry must have a name and a date")
        for field in ("name", "date"):
            value = entry.get(field)
            if not isinstance(value, str) or value == "":
                raise ValueError(f"{field} must be non-empty text")
        lines.append(f"- {entry['name']}")
    return "\n".join(lines)


def save(path, entries):
    folder = os.path.dirname(os.path.abspath(path))
    handle, temporary = tempfile.mkstemp(dir=folder, suffix=".tmp")
    try:
        with open(handle, "w", encoding="utf-8") as file:
            json.dump(entries, file, indent=2)
        os.replace(temporary, path)
    except Exception:
        os.remove(temporary)
        raise


def main():
    # Show characters the console does not support as escape codes.
    sys.stdout.reconfigure(errors="backslashreplace")
    try:
        _, backup_path, saved_path = sys.argv
        entries = load_backup(backup_path)
        save(saved_path, entries)
        message = summarize(entries)
        print(message)
    except Exception:
        print("Restore failed")
        sys.exit(1)


if __name__ == "__main__":
    main()
