# Candidate formulas — scored against the judge rubric

Judge criteria (most important first), each scored 1–5, total /25:

1. Reusable prompt formula an AI coding agent can be handed to ship a clean,
   zero-bug TypeScript app in one shot.
2. Concrete engineering constraints: strict typing with no escape hatches,
   explicit error handling, tests, and a clean build and lint gate named as
   non-negotiable.
3. Verification loop: how the agent checks its own work and what proof it
   must show before calling the app shipped.
4. Reusability across projects via placeholders, parameters, or short variants,
   not details tied to one app.
5. Clarity and economy: paste-ready as written, followable without decoding
   jargon, value in every line.

Char counts verified with Python `len()`; the gate is 1–1000 characters.

---

## Candidate A — 798 chars — 24/25

> You are a senior TypeScript engineer. Build [APP]: [FEATURE], using [STACK]. Rules: 1. Strict mode on. Type everything: no any, no @ts-ignore, no @ts-expect-error, no `as` casts to dodge types, no non-null assertions. 2. Handle every error: validate all inputs at the boundary, use typed errors or Result types, never swallow a failure or return undefined silently. 3. Test first: unit tests for happy, error, and edge cases, plus one end-to-end test of the main flow. 4. Non-negotiable gate: npm run build, npm run lint, and npm test must all pass with zero warnings. Verify: run the gate, fix every failure, re-run until green, then report the passing test count and paste the build and lint output as proof. Do not call it shipped until all three are green. No TODOs, stubs, or placeholder code.

| Criterion | Score | Note |
|---|---|---|
| 1. Formula | 5 | A complete paste-ready formula, role + task + rules. |
| 2. Constraints | 5 | Full escape-hatch list, boundary validation, typed errors, tests-first + e2e, gate named non-negotiable. |
| 3. Verification loop | 5 | Run gate, fix, re-run until green, then proof (test count + build/lint output) before "shipped". |
| 4. Reusability | 5 | [APP], [FEATURE], [STACK] placeholders; nothing app-specific. |
| 5. Clarity/economy | 4 | Numbered prose is clear, but denser to scan than labelled sections; 202 chars of headroom unused. |

## Candidate B — 583 chars — 24/25

> Act as a senior TypeScript engineer. Build [APP]: [FEATURE] with [STACK]. Constraints: strict mode, no any, no @ts-ignore, no type assertions, no non-null assertions. Validate every input at the boundary; handle every error with typed errors or Result types, never silently. Write tests for happy, error, and edge cases. Gate (non-negotiable): npm run build && npm run lint && npm test must pass with zero warnings. Verify: run the gate, fix all failures, re-run until green, then show the test count plus build and lint output as proof. Only then call it shipped. No TODOs or stubs.

| Criterion | Score | Note |
|---|---|---|
| 1. Formula | 5 | Paste-ready, role + task + constraints. |
| 2. Constraints | 4 | "No type assertions" covers `as` casts, but @ts-expect-error is missing and there is no end-to-end test and no tests-first instruction. |
| 3. Verification loop | 5 | Fix, re-run until green, proof required before "shipped". |
| 4. Reusability | 5 | Placeholders only; nothing app-specific. |
| 5. Clarity/economy | 5 | Tightest clear candidate; every line earns its place. |

## Candidate C — 645 chars — 23/25

> ROLE: senior TypeScript engineer. TASK: build [APP] that does [FEATURE] using [STACK]. CONSTRAINTS: strict mode; every value typed; no any, no @ts-ignore, no as-casts, no non-null assertions. Validate inputs at boundaries; every error handled with typed errors or Result types, never swallowed. Tests for happy, error, and edge cases; small pure functions. GATE (non-negotiable): npm run build && npm run lint && npm test, all green, zero warnings. VERIFY: run the gate, fix each failure, re-run until green, then show test count, build output, and lint output as proof. Do not say shipped until the gate is green. No TODOs, stubs, or fake data.

| Criterion | Score | Note |
|---|---|---|
| 1. Formula | 5 | Labelled sections make it instantly scannable and paste-ready. |
| 2. Constraints | 4 | Missing @ts-expect-error; tests are listed but not tests-first and no end-to-end test. |
| 3. Verification loop | 4 | Loop and proof are present, but "show test count, build output, and lint output" is slightly less explicit than "paste the output as proof". |
| 4. Reusability | 5 | Placeholders only. |
| 5. Clarity/economy | 5 | Headers aid scanning; no wasted words. |

## Candidate D — 691 chars — 22/25

> You are a senior TypeScript engineer. Build [APP]: [FEATURE] with [STACK]. Type everything under strict mode: no any, no @ts-ignore, no as-casts, no non-null assertions. Validate inputs at boundaries; handle errors with typed errors or Result types; never fail silently. Test happy, error, and edge paths, and the main flow end to end. Non-negotiable gate: npm run build, npm run lint, npm test, all pass, zero warnings. Verify: run the gate, fix every failure, re-run until green, then report the passing test count and paste build and lint output as proof before calling it shipped. No TODOs, stubs, or placeholder code. Variants: for a prototype, skip the end-to-end test; the gate stays.

| Criterion | Score | Note |
|---|---|---|
| 1. Formula | 5 | Complete formula. |
| 2. Constraints | 4 | The variant line ("skip the end-to-end test") hands the agent a loophole that weakens the constraint set; @ts-expect-error missing. |
| 3. Verification loop | 4 | Loop and proof present, but the variant line undercuts it. |
| 4. Reusability | 5 | Placeholders plus an explicit variant. |
| 5. Clarity/economy | 4 | The variant line spends 89 chars to weaken the formula. |

## Candidate E — 723 chars — 22/25

> Build [APP] for me: [FEATURE], using [STACK]. You are a senior TypeScript engineer and this must ship clean in one pass. Use strict mode and type everything: no any, no @ts-ignore, no type assertions to escape the checker, no non-null assertions. Check every input at the boundary and handle every error explicitly with typed errors, never swallow one. Write tests covering the happy path, error cases, and edge cases. Before you finish, run npm run build, npm run lint, and npm test; all three must pass with zero warnings, no exceptions. If anything fails, fix it and run them again until they are green, then show me the test count and the build and lint output as proof. Only then say it is shipped. No TODOs, no stubs.

| Criterion | Score | Note |
|---|---|---|
| 1. Formula | 5 | Paste-ready, conversational, role set. |
| 2. Constraints | 4 | No @ts-expect-error, no end-to-end test, no tests-first, no small-functions guidance; "no exceptions" is ambiguous (exceptions vs. no exceptions to the rule). |
| 3. Verification loop | 4 | Loop and proof present, but "show me" proof is weaker than "paste the output". |
| 4. Reusability | 5 | Placeholders only. |
| 5. Clarity/economy | 4 | Conversational filler ("for me", "this must ship clean in one pass") spends chars without adding rules. |

## Candidate F — 519 chars — 22/25

> Senior TypeScript engineer. Build [APP]: [FEATURE] ([STACK]). STRICT: strict mode; no any, @ts-ignore, as-casts, or non-null assertions. ERRORS: validate inputs at boundaries; typed errors or Result types; never swallow failures. TESTS: happy, error, edge cases; one end-to-end test. GATE (non-negotiable): npm run build && npm run lint && npm test, all green, zero warnings. VERIFY: run gate, fix failures, re-run until green; then show test count + build/lint output as proof. Not shipped until green. No TODOs/stubs.

| Criterion | Score | Note |
|---|---|---|
| 1. Formula | 4 | Terse checklist, but "Senior TypeScript engineer." as a bare fragment is a weaker role instruction than "You are a senior TypeScript engineer." |
| 2. Constraints | 4 | Missing @ts-expect-error; tests not tests-first; no small-functions guidance. |
| 3. Verification loop | 4 | Loop present, but "show test count + build/lint output" is compressed shorthand rather than an explicit proof demand. |
| 4. Reusability | 5 | Placeholders only. |
| 5. Clarity/economy | 5 | Maximum density; nothing wasted. |

## Candidate G — 854 chars — 25/25 (CHOSEN)

> ROLE: senior TypeScript engineer. TASK: build [APP] that does [FEATURE], using [STACK]. CONSTRAINTS: strict mode on; type everything, no any, no @ts-ignore, no @ts-expect-error, no `as` casts to dodge types, no non-null assertions. Validate every input at the boundary; handle every error with typed errors or Result types; never swallow a failure or return undefined silently. TESTS: write tests first for happy, error, and edge cases, plus one end-to-end test of the main flow; keep functions small and pure where possible. GATE (non-negotiable): npm run build, npm run lint, and npm test must all pass with zero warnings. VERIFY: run the gate, fix every failure, re-run until green, then report the passing test count and paste the build and lint output as proof. Do not call it shipped until all three are green. No TODOs, stubs, or placeholder code.

| Criterion | Score | Note |
|---|---|---|
| 1. Formula | 5 | Complete paste-ready formula: role, task, constraints, tests, gate, verification. |
| 2. Constraints | 5 | Every escape hatch named (any, @ts-ignore, @ts-expect-error, `as` casts, non-null assertions); boundary validation; typed errors/Result; tests-first + e2e; gate named non-negotiable with all three commands. |
| 3. Verification loop | 5 | Run the gate, fix every failure, re-run until green, then proof (test count + pasted build/lint output) before the word "shipped" may be used. |
| 4. Reusability | 5 | [APP], [FEATURE], [STACK] placeholders; zero app-specific detail. |
| 5. Clarity/economy | 5 | Labelled sections scan in seconds; 854 of 1000 chars, every line carries a rule or a check. |

---

## Verdict

**Candidate G wins, 25/25.** It is the only candidate that scores 5 on every
criterion: it names all five escape hatches, pairs tests-first with an
end-to-end test, names the build+lint+test gate as non-negotiable, and closes
with a verification loop that demands concrete proof before "shipped". A and B
tie at 24/25 but each leaves a gap (A is harder to scan, B drops
@ts-expect-error and the end-to-end test). D's variant line is a liability:
it teaches the agent a sanctioned shortcut. F is the densest but its
shorthand role line and missing @ts-expect-error cost it. G is what
`main.py` writes to `/output/entry.txt`.
