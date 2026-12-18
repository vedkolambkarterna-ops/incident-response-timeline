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

## Analyst workflow

Review timestamps, source provenance and conflicting records before drawing conclusions. Events do not establish attribution or compromise.

## Limitations

No live collection, clock-skew correction, forensic image processing or chain-of-custody certification. Future work: ingest multiple export formats and preserve source hashes.
