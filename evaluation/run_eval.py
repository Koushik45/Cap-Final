from __future__ import annotations

import json
import requests

API = "http://localhost:8000/api/v1"


def contains_all(text: str, expected: list[str]) -> bool:
    low = text.lower()
    return all(item.lower() in low for item in expected)


def main() -> None:
    with open("evaluation/eval_set.json", "r", encoding="utf-8") as f:
        eval_set = json.load(f)

    passed = 0
    for case in eval_set:
        cid = case["id"]
        ctype = case["type"]
        expected = case["expected_contains"]

        if ctype == "qa":
            r = requests.post(f"{API}/ask", json={"question": case["input"], "top_k": 4}, timeout=60)
            text = r.json().get("answer", "") if r.ok else ""
        elif ctype == "compare":
            r = requests.post(f"{API}/compare", json={"product_ids": case["input"]}, timeout=60)
            text = r.json().get("comparison", "") if r.ok else ""
        elif ctype == "recommend":
            r = requests.post(f"{API}/recommend", json={"product_id": case["input"]}, timeout=60)
            payload = r.json() if r.ok else {}
            text = json.dumps(payload)
        else:
            text = ""

        ok = contains_all(text, expected)
        passed += int(ok)
        print(f"{cid}: {'PASS' if ok else 'FAIL'}")

    print(f"Passed {passed}/{len(eval_set)} cases")


if __name__ == "__main__":
    main()
