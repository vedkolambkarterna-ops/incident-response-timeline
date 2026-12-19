# Incident Response Timeline

Build a UTC-normalized timeline from fictional endpoint, authentication and network events. Deduplicate identical event IDs and highlight conflicts without overwriting evidence.

## Run

```sh
python analyze.py sample.json
python -m unittest -v
```

Python 3.10+; no third-party dependencies. Inputs are fictional. This is an AI-assisted learning prototype, not a production tool.

## Sample output excerpt

E1 appears twice in the input. The first occurrence stays in the timeline. Each distinct conflicting version is recorded once, and subsequent copies count as duplicates after UTC normalization.

```json
{
  "duplicates": 1,
  "conflicts": []
}
```

## Expected result

Three unique events in timestamp order, plus one duplicate count.

## Distinguish a duplicate from a conflict

Rewrite the last E1 timestamp in a different time zone. It still represents the same instant. Changing the event description then creates a conflict while the timeline retains the original event.

Run from the repository root in Bash or Zsh.

```sh
python <<'PY'
import json
from analyze import analyze

with open("sample.json", encoding="utf-8") as source:
    data = json.load(source)

data[-1]["timestamp"] = "2026-01-01T11:00:00+01:00"
for label in ("Login", "Logout"):
    data[-1]["event"] = label
    report = analyze(data)
    print(label, report["duplicates"], len(report["conflicts"]), report["timeline"][0]["event"])
PY
```

Expected output

```text
Login 1 0 Login
Logout 0 1 Login
```

## Analyst workflow

Review timestamps, source provenance and conflicting records before drawing conclusions. Events do not establish attribution or compromise.

## Limitations

No live collection, clock-skew correction, forensic image processing or chain-of-custody certification. Future work: ingest multiple export formats and preserve source hashes.
