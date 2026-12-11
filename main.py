"""Entry for make.fun: Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'By the end of 2027, AI agents will ship better everyday apps than humans, because they test a thousand tiny variations overnight while humans are still debating the first one.'

def write_entry(out_dir, text):
    """Write the entry, then read it back and verify it round-tripped."""
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt did not round-trip byte-for-byte"
    return path


def validate_entry(text):
    """One-sentence entries must be a single line with no stray whitespace."""
    assert text == text.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in text, "one-sentence entry must be a single line"
    assert text.endswith("."), "entry must end with a full stop"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 180, f"entry is {len(TEXT)} chars, limit 180"
    validate_entry(TEXT)
    write_entry(out_dir, TEXT)

if __name__ == "__main__":
    main()
