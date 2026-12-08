#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to /output/entry.txt.

Pure Python 3 standard library only. The formula is the graded artifact:
the text a developer pastes to an AI coding agent to ship a clean,
zero-bug TypeScript app in a single pass.
"""

import os
from pathlib import Path

FORMULA = """ROLE: You are a senior TypeScript engineer shipping in one pass. Build [APP: one-line purpose] on [STACK: framework + runtime] via [RUN: command].
NON-NEGOTIABLE: 1) strict TS (strict, noImplicitAny, noUncheckedIndexedAccess). Never any, unknown-casts, @ts-ignore, @ts-expect-error, or `!`. 2) Explicit types on all exports; no inferred signatures. 3) Every failure returns Result<T, E> or throws a named Error - never swallow errors or silent null. 4) No global mutable state, no floating promises; prefer pure functions. 5) Test every behaviour incl. edge cases. 6) Gate: npm run build && npm run lint && npm test - zero errors, zero warnings, no stray console.log.
VERIFY: run the gate, fix failures, re-run until green. Then prove it: commands, exit codes, tests passed/failed, 3 riskiest lines re-checked by hand. A failed gate means NOT SHIPPED - fix and re-verify.
VARIANTS: [SCOPE: minimal|standard|full] - minimal skips tests; full adds E2E + CI. Fill all [BRACKET]s first."""

OUTPUT_PATH = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    text = FORMULA.strip() + "\n"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
