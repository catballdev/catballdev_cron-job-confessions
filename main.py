"""Entry emitter for the Cron Job Confessions 140-character contest.

Reads line.txt beside this script and writes it verbatim to entry.txt under
MAKEFUN_OUTPUT_DIR (defaulting to /output) with world-readable 0644 mode.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Use /output whenever MAKEFUN_OUTPUT_DIR is unset or an empty string.
    configured_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured_dir) if configured_dir else Path("/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt in the configured output directory."""
    # Resolve relative to this script because the runner may use a different cwd.
    line_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    # Preserve exact UTF-8 bytes and single trailing newline deterministically.
    entry_path.write_bytes(line_path.read_bytes())
    # Ensure world-readable permissions regardless of the process umask.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
