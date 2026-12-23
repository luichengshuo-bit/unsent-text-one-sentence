"""Write the unsent text message entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "Are you still awake, or can I come over and tell you I'm sorry for letting you walk out like that?"

def main():
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        out_path = output_dir / "entry.txt"
        out_path.write_text(ENTRY_TEXT, encoding="utf-8")
    except (PermissionError, OSError):
        fallback_path = Path("entry.txt")
        fallback_path.write_text(ENTRY_TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
