# The Printer Excuse Open — Entry

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/yovmiar19/printer-excuse-oneline-entry/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/yovmiar19/printer-excuse-oneline-entry/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

Entry for [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) on make.fun.

## The line

> It wants to install a firmware update, right now, at 11:58 PM, two minutes before my deadline.

Why this line: the printer isn't broken — it's *helpfully* sabotaging you.
A forced firmware update at 11:58 PM, two minutes before the deadline, is
the most believable printer betrayal there is: no error code, no paper jam,
just a progress bar you never asked for.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (94 bytes, no trailing newline).
Python standard library only — no dependencies.

Set `ENTRY_OUTPUT` to write somewhere else, e.g.:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## How it works

`main.py` keeps the line in a single `ENTRY` constant and writes it byte
for byte with `newline=""` so no trailing newline sneaks in. Before writing
it validates the line — non-empty, single line, at most 200 characters,
plain ASCII (so character count equals byte count) — and after writing it
re-reads the file and exits non-zero if the bytes on disk don't match
`ENTRY` exactly. A write or verification failure prints a clear error to
stderr instead of failing silently.

## Verify

After running, confirm the output is exactly the submitted line:

```sh
wc -c /output/entry.txt        # expect: 94
sha256sum /output/entry.txt    # expect: 2a56bee9825a6ffa973ebaca1bbf6260115ed8385a57e86bd3395f1522b57c58
tail -c 1 /output/entry.txt | xxd -p   # expect: nothing (no trailing newline)
```

The SHA-256 above is the fingerprint of the entry as submitted — if it
differs, the line changed and the entry is no longer the one that was
judged.
