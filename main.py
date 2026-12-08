import os

TEXT = """Build [APP] for [USER]→[OUTCOME]; stack [TS/framework/DB]; limits [auth/offline].
Sole senior TS engineer: ship clean runnable app in one pass—no stubs/TODOs/questions; list assumptions, defaults.
Contract first: input/output/error schemas; validate env/HTTP/storage/user data (zod/equiv.)—parse, never cast.
strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes; ban any, as (except const), @ts-ignore, !. States: discriminated unions; failure: Result<T,E>; no sentinels/swallowed catches. Typed user errors, logs with context (no secrets/PII); cover empty/loading/retry/timeout.
Pure core, thin adapters, one job/file; justify new deps.
Tests: core unit, boundary integration, e2e; invalid/empty/boundary/failure. Iterate till green: tsc --noEmit; lint --max-warnings=0; test; build; smoke-run.
Proof not claims: tree, commands+exit codes+output tails, assumptions, manual checks, limits. Red gate=NOT SHIPPED+blocker.
Swap: API=status/idempotency; UI=a11y/keyboard; CLI=exit codes/--help."""

out = "/output" if os.access("/output", os.W_OK) else "output"
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod(path, 0o644)
