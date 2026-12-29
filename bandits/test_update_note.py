"""
End-to-end test: correction -> update_note -> re-ask -> correct answer.
Hits the live /ask API (port 8000). Requires Z3PO running.
"""
import requests, time, sys

BASE = "http://localhost:8000"

def ask(question):
    r = requests.post(f"{BASE}/ask", json={"query": question})
    r.raise_for_status()
    return r.json()

def main():
    q = "What is the exact 4B inference speed in tok/s?"

    print(f"Turn 1: {q}")
    r1 = ask(q)
    a1 = r1["answer"]
    print(f"  Answer: {a1[:120]}")
    print(f"  Confidence: {r1.get('confidence', 'N/A')}")

    if "11.4" in a1:
        print("\n  Already correct. PASS (trivial)")
        return

    correction = "No, that's wrong. The 4B inference speed is 11.4 tokens per second."
    print(f"\nTurn 2: {correction}")
    r2 = ask(correction)
    print(f"  Response: {r2['answer'][:120]}")

    time.sleep(2)

    print(f"\nTurn 3: {q}")
    r3 = ask(q)
    a3 = r3["answer"]
    print(f"  Answer: {a3[:120]}")
    print(f"  Confidence: {r3.get('confidence', 'N/A')}")

    if "11.4" in a3:
        print("\nPASS: correction -> update_note -> re-ask -> correct answer")
    else:
        print(f"\nFAIL: expected '48' in answer, got: {a3[:200]}")
        sys.exit(1)

if __name__ == "__main__":
    main()
