"""Entry for make.fun: Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'By the end of 2027, AI agents will ship better everyday apps than humans, because they test a thousand tiny variations overnight while humans are still debating the first one.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 180, f"entry is {len(TEXT)} chars, limit 180"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
