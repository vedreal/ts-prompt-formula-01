[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/competitions/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/vedreal/ts-prompt-formula-01/rank.svg)](https://make.fun/competitions/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/vedreal/ts-prompt-formula-01/reward.svg)](https://make.fun/competitions/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

A make.fun entry for **One-Shot TypeScript Prompt Formula**
(`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`).

`main.py` writes a reusable prompt formula to `/output/entry.txt`: the text
a developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass. Seven candidates were drafted and scored
against all five judge criteria in [CANDIDATES.md](CANDIDATES.md); the
winner (candidate G, 25/25, 854 characters) is the formula below.

## The chosen formula

> ROLE: senior TypeScript engineer. TASK: build [APP] that does [FEATURE], using [STACK]. CONSTRAINTS: strict mode on; type everything, no any, no @ts-ignore, no @ts-expect-error, no `as` casts to dodge types, no non-null assertions. Validate every input at the boundary; handle every error with typed errors or Result types; never swallow a failure or return undefined silently. TESTS: write tests first for happy, error, and edge cases, plus one end-to-end test of the main flow; keep functions small and pure where possible. GATE (non-negotiable): npm run build, npm run lint, and npm test must all pass with zero warnings. VERIFY: run the gate, fix every failure, re-run until green, then report the passing test count and paste the build and lint output as proof. Do not call it shipped until all three are green. No TODOs, stubs, or placeholder code.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Python 3 standard library only, no network, deterministic.
