#!/usr/bin/env python3
"""Unified local CLI for the Watermarks Remover agent skill.

This wrapper keeps the bundled scripts independently usable while providing a
single memorable entry point for inspection, cleaning, and rewrite prompts.
"""

from __future__ import annotations

import runpy
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "skills" / "remove-ai-marks" / "scripts"

COMMANDS = {
    "inspect": ("inspect_file.py", "Inspect a supported text, image, or document file"),
    "clean": ("clean_file.py", "Clean a supported file and write a separate output"),
    "inspect-text": ("inspect_text.py", "Inspect text for invisible Unicode and related carriers"),
    "clean-text": ("clean_text.py", "Clean invisible Unicode and normalize unusual spaces"),
    "inspect-image": ("inspect_image.py", "Inspect PNG or JPEG provenance metadata"),
    "clean-image": ("clean_image.py", "Remove PNG or JPEG provenance metadata"),
    "rewrite": ("rewrite_text.py", "Create or run a best-effort statistical-mark rewrite"),
}


def _print_help() -> None:
    print("Watermarks Remover — inspect and clean provenance marks locally")
    print()
    print("Usage:")
    print("  python3 watermarks_remover.py <command> [arguments]")
    print()
    print("Commands:")
    width = max(len(command) for command in COMMANDS)
    for command, (_, description) in COMMANDS.items():
        print(f"  {command:<{width}}  {description}")
    print()
    print("Run a command with --help for its complete options.")
    print("Inspect first. Prefer a separate *.cleaned.* output. Use only on content you own.")


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in {"-h", "--help", "help"}:
        _print_help()
        return 0

    command = args.pop(0)
    target = COMMANDS.get(command)
    if target is None:
        available = ", ".join(COMMANDS)
        print(f"error: unknown command '{command}'", file=sys.stderr)
        print(f"available commands: {available}", file=sys.stderr)
        return 2

    script = SCRIPTS / target[0]
    if not script.is_file():
        print(f"error: missing bundled script: {script}", file=sys.stderr)
        return 1

    previous_argv = sys.argv
    try:
        sys.argv = [str(script), *args]
        try:
            runpy.run_path(str(script), run_name="__main__")
        except SystemExit as exc:
            if exc.code is None:
                return 0
            if isinstance(exc.code, int):
                return exc.code
            print(exc.code, file=sys.stderr)
            return 1
    finally:
        sys.argv = previous_argv
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
