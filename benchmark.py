"""Run the 20-question benchmark against the ArchiveFAQ chatbot."""

import json
from pathlib import Path

from chatbot import ArchiveFAQ, ROOT


def run():
    bot = ArchiveFAQ()
    cases = json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))
    results = []
    for case in cases:
        match, answer, similarity = bot.lookup(case["question"])
        results.append(
            {
                **case,
                "actual": answer,
                "matched": match,
                "similarity": round(similarity, 5),
                "score": int(match == case["expected_id"]),
            }
        )
    return results


if __name__ == "__main__":
    output = run()
    (ROOT / "results.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    total = sum(r["score"] for r in output)
    print(f"Benchmark complete: {total}/{len(output)} correct (saved to results.json)")
