from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "watermarks_remover.py"


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_help_lists_unified_commands() -> None:
    result = run_cli("--help")
    assert result.returncode == 0
    assert "Watermarks Remover" in result.stdout
    assert "inspect-text" in result.stdout
    assert "rewrite" in result.stdout


def test_unknown_command_is_actionable() -> None:
    result = run_cli("unknown")
    assert result.returncode == 2
    assert "unknown command" in result.stderr
    assert "available commands" in result.stderr


def test_clean_then_inspect_text(tmp_path: Path) -> None:
    source = tmp_path / "marked.txt"
    cleaned = tmp_path / "marked.cleaned.txt"
    source.write_text("Open\u200b Node\u3000work", encoding="utf-8")

    clean = run_cli("clean-text", str(source), "-o", str(cleaned), "--stats")
    assert clean.returncode == 0
    assert cleaned.read_text(encoding="utf-8") == "Open Node work"
    assert '"removed_count": 1' in clean.stderr
    assert '"replaced_count": 1' in clean.stderr

    inspect = run_cli("inspect-text", "--json", str(cleaned))
    assert inspect.returncode == 0
    assert '"suspicious_total": 0' in inspect.stdout
