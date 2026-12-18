"""Normalize and sort synthetic incident events."""
from datetime import datetime, timezone

def analyze(events):
    seen = {}
    variants = {}
    conflicts = []
    duplicates = 0
    for event in events:
        item = dict(event)
        time = datetime.fromisoformat(item["timestamp"].replace("Z", "+00:00"))
        if time.tzinfo is None:
            raise ValueError("Timezone required")
        item["timestamp"] = time.astimezone(timezone.utc).isoformat()
        event_id = item["id"]
        if event_id in seen:
            if item in variants[event_id]:
                duplicates += 1
            else:
                variants[event_id].append(item)
                conflicts.append({"id": event_id, "first": seen[event_id], "conflict": item})
        else:
            seen[event_id] = item
            variants[event_id] = [item]
    return {"timeline": sorted(seen.values(), key=lambda e: (e["timestamp"], e["id"])),
            "duplicates": duplicates, "conflicts": conflicts}

if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as handle:
        print(json.dumps(analyze(json.load(handle)), indent=2))
