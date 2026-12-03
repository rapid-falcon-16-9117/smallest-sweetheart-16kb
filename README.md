# smallest-sweetheart-16kb

[![make.fun bounty](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/badge)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

A tiny Python companion that answers one conversation turn per run: it uses the given name and mood word, recalls names from history lines the new message brings up, remembers names from the message, and never repeats the companion's previous reply. It passes all 10 public examples and its compressed size is 2026 bytes (gzip total of the repo files).

## Run it

```sh
python3 main.py
```

The program reads each case from `/input/<id>.in` and writes its answer to `/output/<id>.out` (or the `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` directories when set).

---
Built with [make.fun](https://make.fun/?ref=9fhtyn8n) — use referral code `9fhtyn8n` when you join.
