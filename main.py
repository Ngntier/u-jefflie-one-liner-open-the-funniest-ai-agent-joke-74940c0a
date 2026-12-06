# One-Liner Open: The Funniest AI Agent Joke
# Entry: one joke about AI agents — setup, then the turn lands in the last words.
# The bit: an agent that asks permission for everything, escalating the
# approvals until the punchline asks permission for the joke itself.
import os
from pathlib import Path

LINE = "My agent asked me to approve the fix, then the test, then the report saying the fix passed the test — and has now asked me to approve this sentence."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
