# Contributing to Watermarks Remover

Watermarks Remover is an MIT-licensed, local-first project maintained by Harshith Vaddiparthy. Focused issues and pull requests are welcome.

## Before opening a change

- Use the tool only with content you own or are authorized to process.
- Search existing issues before duplicating a fix.
- Keep provenance language precise. A detector signal is not proof of authorship, and absence of a signal is not proof that AI was never involved.
- Preserve any required third-party license notices when carrying code forward.

## Project layout

| Path | Role |
| --- | --- |
| `watermarks_remover.py` | Unified command-line entry point |
| `skills/remove-ai-marks/SKILL.md` | Agent workflow and reporting contract |
| `skills/remove-ai-marks/scripts/` | Unicode, rewrite, image, and container logic |
| `skills/remove-ai-marks/references/` | Mark classes, vendor notes, limitations, and ethics |
| `tests/` | Pytest suite and fixtures |

## Development setup

```bash
python3 -m venv .venv
.venv/bin/pip install pytest
.venv/bin/python -m pytest -q
make smoke
```

Core runtime code remains Python-stdlib-only. New runtime dependencies need a concrete security, portability, and maintenance justification.

## Pull-request contract

- Add or update tests for behavior changes.
- Update the README or skill references when user-facing behavior changes.
- Report whether a change is deterministic, best-effort, or format-dependent.
- Do not include private files, generated user content, credentials, or large unredacted fixtures.
- Keep changes scoped. Separate refactors from behavioral fixes.
- Name any external source material and confirm its license is compatible.

## Good first contributions

- A minimal fixture for a metadata edge case.
- Better error messages that do not overclaim success.
- Support for a new document container with round-trip tests.
- Accessibility and clarity improvements to the agent workflow.
- Reproducible research notes about a public watermarking scheme.

## Governance

Anyone may open an issue or pull request. The maintainer, [`@harshith-vaddiparthy`](https://github.com/harshith-vaddiparthy), reviews and merges changes. Security reports follow [`SECURITY.md`](SECURITY.md); community behavior follows [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
