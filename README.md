# The Apology After the Wrong Fix

Entry for the make.fun bounty
`u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16`.

## The entry

> Sorry — I was absolutely certain I'd fixed the bug, and it turned out to be the load-bearing one.

## How it works

`main.py` (Python 3, stdlib only, no dependencies) writes that single
line to `/output/entry.txt` — deterministically, byte-identical on every
run. The output path can be overridden with the `ENTRY_OUTPUT`
environment variable for local testing; in the grader it defaults to
`/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
