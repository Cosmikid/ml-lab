"""Confidence Guard: check + fix model answer against retrieved context."""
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
    if ratio >= 0.4:
        return {"pass": True, "reason": f"{len(matched)}/{len(ans_nums)} numbers grounded", "confidence": ratio}

    # FIXER: find the ungrounded numbers and suggest corrections from context
    ungrounded = ans_nums - ctx_nums
    correction_hint = _build_correction_hint(ungrounded, context)
    return {
        "pass": False,
        "reason": f"only {len(matched)}/{len(ans_nums)} numbers grounded",
        "confidence": ratio,
        "ungrounded": list(ungrounded),
        "correction_hint": correction_hint,
    }


def _build_correction_hint(ungrounded: set[str], context: str) -> str:
    """For each ungrounded number in the answer, find a nearby number in context."""
    hints = []
    ctx_nums = extract_numbers(context)
    for bad in sorted(ungrounded):
        # Match by similar digit length (e.g. "8.5" vs "11.4")
        candidates = [c for c in ctx_nums if len(c) == len(bad) and c != bad]
        if candidates:
            hints.append(f"  - You said '{bad}' but context contains: {', '.join(sorted(candidates)[:3])}")
        else:
            # Broader match: any number in context that shares a digit
            shared = [c for c in ctx_nums if any(d in c for d in bad) and c != bad]
            if shared:
                hints.append(f"  - You said '{bad}' but context contains: {', '.join(sorted(shared)[:3])}")
    if hints:
        return "CORRECTION — your numbers don't match context:\n" + "\n".join(hints)
    return ""


if __name__ == "__main__":
    r = check("The speed is 8.5 tok/s", "4B runs at 11.4 tokens per second")
    print(f"PASS={r['pass']}  conf={r['confidence']}  {r['reason']}")
    if r.get("correction_hint"):
        print(r["correction_hint"])
    print()
    r = check("The speed is 11.4 tok/s", "4B runs at 11.4 tokens per second")
    print(f"PASS={r['pass']}  conf={r['confidence']}  {r['reason']}")
