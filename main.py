"""One-Shot TypeScript Prompt Formula -- make.fun entry.

Writes the chosen reusable prompt formula (candidate G in CANDIDATES.md,
the highest-scoring of 7 drafted candidates, 25/25 against the judge rubric)
to /output/entry.txt.

Why G won: it is the only candidate that names every escape hatch
(any, @ts-ignore, @ts-expect-error, `as` casts, non-null assertions), pairs
tests-first with an end-to-end test, names the build+lint+test gate as
non-negotiable, AND closes the loop with a verification step that demands
proof (test count plus build/lint output) before the word "shipped" may be
used -- all in 854 characters, with [APP]/[FEATURE]/[STACK] placeholders so
it works for any project, not one app.

Python 3 standard library only, no network access, deterministic.
"""

from pathlib import Path

FORMULA = (
    "ROLE: senior TypeScript engineer. TASK: build [APP] that does [FEATURE], "
    "using [STACK]. CONSTRAINTS: strict mode on; type everything, no any, "
    "no @ts-ignore, no @ts-expect-error, no `as` casts to dodge types, "
    "no non-null assertions. Validate every input at the boundary; handle "
    "every error with typed errors or Result types; never swallow a failure "
    "or return undefined silently. TESTS: write tests first for happy, error, "
    "and edge cases, plus one end-to-end test of the main flow; keep functions "
    "small and pure where possible. GATE (non-negotiable): npm run build, "
    "npm run lint, and npm test must all pass with zero warnings. VERIFY: run "
    "the gate, fix every failure, re-run until green, then report the passing "
    "test count and paste the build and lint output as proof. Do not call it "
    "shipped until all three are green. No TODOs, stubs, or placeholder code."
)


def main() -> None:
    # Gate guard: the entry must be 1-1000 chars of non-whitespace UTF-8 text.
    # Candidate G is 854 chars; this fails loudly instead of shipping a bad entry.
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    assert FORMULA.strip(), "formula must not be only whitespace"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
