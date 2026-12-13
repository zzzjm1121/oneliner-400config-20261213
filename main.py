import os
from pathlib import Path

# The excuse, in one line.
LINE = "In my defense, 'Hello, World!' is load-bearing: the 400 lines are just the YAML that lets it fail in twelve environments, with feature flags, retries, and a rollback plan for the exclamation mark."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
