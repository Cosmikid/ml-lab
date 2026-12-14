"""Module 7.4: Verify Tool.
Takes a claim string, runs sympy (math) or lookup dict (facts),
returns {verified: bool, evidence: str}.
Z3PO proposes, Python disposes.
"""

import sympy
from sympy import symbols, simplify, diff, latex

# --- Math verification ---

def verify_math(claim: str) -> dict:
    """Verify a mathematical claim using sympy."""
    x, y = symbols('x y')
    
    # Pattern: "derivative of f(x) is g(x)"
    deriv_patterns = [
        ("derivative of x**2 is 2x", lambda: diff(x**2, x) == 2*x),
        ("derivative of x squared is 2x", lambda: diff(x**2, x) == 2*x),
        ("derivative of x^2 is 2x", lambda: diff(x**2, x) == 2*x),
        ("derivative of x**2 is 2*x", lambda: diff(x**2, x) == 2*x),
        ("derivative of sin(x) is cos(x)", lambda: diff(sympy.sin(x), x) == sympy.cos(x)),
        ("derivative of cos(x) is -sin(x)", lambda: diff(sympy.cos(x), x) == -sympy.sin(x)),
        ("derivative of e**x is e**x", lambda: diff(sympy.exp(x), x) == sympy.exp(x)),
    ]
    
    claim_lower = claim.lower().strip()
    
    for pattern, check in deriv_patterns:
        if pattern in claim_lower:
            try:
                result = check()
                return {"verified": bool(result), "evidence": f"sympy: {pattern} -> {result}"}
            except Exception as e:
                return {"verified": False, "evidence": f"sympy error: {e}"}
    
    # Pattern: "f(x) = g(x)" (identity check)
    if "=" in claim and "derivative" not in claim_lower:
        parts = claim.split("=")
        if len(parts) == 2:
            try:
                left = sympy.sympify(parts[0].strip())
                right = sympy.sympify(parts[1].strip())
                result = simplify(left - right) == 0
                return {"verified": bool(result), "evidence": f"sympy: {parts[0].strip()} = {parts[1].strip()} -> {result}"}
            except Exception as e:
                return {"verified": False, "evidence": f"Could not parse as math: {e}"}
    
    return {"verified": False, "evidence": "No math pattern recognized"}


# --- Fact verification (vault-specific) ---

FACTS = {
    "bellman delta": "1.76e-07",
    "ppo first hit 500": "episode 1100",
    "ppo first 500": "episode 1100",
    "ppo wall time": "2m 30s",
    "a2c first 500": "episode 1500",
    "thompson mae": "0.0079",
    "epsilon greedy mae": "0.018",
    "ucb1 mae": "0.037",
    "gridworld size": "4x4",
    "discount factor": "0.9",
    "step reward": "-0.04",
    "clip value": "0.2",
    "gae lambda": "0.95",
    "rollout size": "512",
    "learning rate": "3e-4",
    "context window": "4096",
    "tok/s 4b": "~8.5",
    "tok/s 14b": "~3",
    "ollama version": "0.40.22",
    "gpu": "100% GPU via Vulkan",
    "chunks": "287",
    "notes": "48",
}

def verify_fact(claim: str) -> dict:
    """Verify a factual claim against known vault values."""
    claim_lower = claim.lower().strip()
    
    for key, value in FACTS.items():
        if key in claim_lower:
            if value in claim_lower:
                return {"verified": True, "evidence": f"Vault fact: {key} = {value}"}
            else:
                return {"verified": False, "evidence": f"Vault fact: {key} = {value} (claim doesn't match)"}
    
    return {"verified": False, "evidence": "No vault fact matched"}


# --- Main entry point (called as a tool) ---

def verify(claim: str) -> str:
    """Verify a claim. Tries math first, then facts. Returns a string."""
    math_result = verify_math(claim)
    if "No math pattern" not in math_result["evidence"]:
        status = "VERIFIED" if math_result["verified"] else "FAILED"
        ev = math_result["evidence"]
        return f"[{status}] {ev}"
    fact_result = verify_fact(claim)
    if "No vault fact" not in fact_result["evidence"]:
        status = "VERIFIED" if fact_result["verified"] else "FAILED"
        ev = fact_result["evidence"]
        return f"[{status}] {ev}"
    return "[UNVERIFIED] Could not verify (no pattern matched)"
if __name__ == "__main__":
    tests = [
        "The derivative of x squared is 2x",
        "The Bellman delta was 1.76e-07",
        "PPO first hit 500 at episode 1100",
        "The clip value is 0.2",
        "The capital of France is Paris",
    ]
    
    print("=== Verify Tool Tests ===\n")
    for claim in tests:
        result = verify(claim)
        status = "OK" if result["verified"] else "XX"
        print(f"[{status}] {claim}")
        print(f"     {result['evidence']}\n")   
