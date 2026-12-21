"""Confidence Guard: check if model answer matches retrieved context."""
import re


def extract_numbers(text: str) -> set[str]:
    return set(re.findall(r'\d+\.?\d*', text))


def check(answer: str, context: str, expected: str | None = None) -> dict:
    if expected:
        if expected in answer:
            return {"pass": True, "reason": f"'{expected}' in answer", "confidence": 1.0}
        return {"pass": False, "reason": f"'{expected}' NOT in answer", "confidence": 0.0}

    ans_nums = extract_numbers(answer)
    ctx_nums = extract_numbers(context)
    if not ans_nums:
        return {"pass": True, "reason": "no numbers in answer", "confidence": 0.8}

    matched = ans_nums & ctx_nums
    ratio = len(matched) / len(ans_nums)
    if ratio >= 0.5:
        return {"pass": True, "reason": f"{len(matched)}/{len(ans_nums)} numbers grounded", "confidence": ratio}
    return {"pass": False, "reason": f"only {len(matched)}/{len(ans_nums)} numbers grounded", "confidence": ratio}


if __name__ == "__main__":
    r = check("The speed is 8.5 tok/s", "4B runs at 8.5 tokens per second")
    print(f"PASS={r['pass']}  conf={r['confidence']}  {r['reason']}")
    r = check("The speed is 25-35 tok/s", "4B runs at 8.5 tokens per second")
    print(f"PASS={r['pass']}  conf={r['confidence']}  {r['reason']}")
    r = check("The threshold is 0.9", "threshold is 0.50", expected="0.50")
    print(f"PASS={r['pass']}  conf={r['confidence']}  {r['reason']}")
