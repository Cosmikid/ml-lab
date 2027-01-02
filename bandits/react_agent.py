#!/usr/bin/env python3
"""
Experiment 7.2: ReAct Loop (Reasoning + Acting)
Thought → Action → Observation → Thought → ... → Final Answer
"""

import json
import time
import urllib.request
from pathlib import Path

from routing_log import log_routing

OLLAMA_URL = "http://localhost:11434"
VAULT_KEYWORDS = {
    "ppo", "a2c", "sac", "dqn", "reinforce", "bellman", "mdp",
    "react", "rag", "chroma", "ollama", "z3po", "bandit",
    "thompson", "epsilon", "ucb", "q-learning", "td learning",
    "value iteration", "monte carlo", "policy gradient",
    "gridworld", "cartpole", "pendulum", "attention",
    "transformer", "token", "embedding", "retrieval",
    "vulkan", "gfx1035", "memory", "session",
    "inference", "speed", "tok/s", "performance", "benchmark", "gpu"
}

MODEL_4B = "qwen3.5:4b"
MODEL_R1 = "deepseek-r1:8b"

def route_model(messages: list, override: str | None = None) -> str:
    if override == "4b":
        return MODEL_4B
    if override == "r1":
        return MODEL_R1
    last_user = ""
    for m in reversed(messages):
        if m.get("role") == "user":
            last_user = m.get("content", "").lower()
            break
    has_vault = any(kw in last_user for kw in VAULT_KEYWORDS)
    word_count = len(last_user.split())
    try:
        import pickle
        with open(Path(__file__).parent / "router.pkl", "rb") as f:
            clf = pickle.load(f)
        features = [
            len(last_user.split()),
            len(last_user),
            1 if has_vault else 0,
            1 if any(w in last_user for w in ["why", "explain", "prove", "derive", "reason"]) else 0,
            1 if any(w in last_user for w in ["what is", "what was", "how many", "what are"]) else 0,
            1 if "vs" in last_user or "difference" in last_user or "compare" in last_user else 0,
            1 if any(c.isdigit() for c in last_user) else 0,
            last_user.count("?"),
            1 if word_count > 12 else 0,
            1 if any(w in last_user for w in ["step", "process", "how does", "how do"]) else 0,
        ]
        if has_vault and not any(w in last_user for w in ["why", "explain", "prove", "derive", "reason", "difference", "vs", "compare"]):
            return MODEL_4B
        pred = clf.predict([features])[0]
        return MODEL_R1 if pred == 1 else MODEL_4B
    except Exception:
        if has_vault or word_count > 15:
            return MODEL_4B
        return MODEL_4B

RAG_URL = "http://localhost:8000/retrieve"
MAX_STEPS = 8

from verify import verify
from search_papers import search_papers
from add_to_vault import add_to_vault

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "rag_search",
            "description": "Search the knowledge base for relevant context.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"},
                    "module": {"type": "integer", "description": "Restrict to module (1-6)"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_notes",
            "description": "List all available notes in the knowledge base.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "verify",
            "description": "Verify a mathematical or factual claim against sympy or vault facts. You MUST call this tool before giving a final answer that contains a number in scientific notation (e.g. 1.76e-07) OR a specific value retrieved from the vault. Do NOT call this for general knowledge (history, geography, literature).",
            "parameters": {
                "type": "object",
                "properties": {
                    "claim": {
                        "type": "string",
                        "description": "The claim to verify"
                    }
                },
                "required": ["claim"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_papers",
            "description": "Search arXiv for peer-reviewed papers. Use when the answer is not in the vault and requires a scientific source. Returns title, authors, abstract, URL.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query (topic, method, or paper title)"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "add_to_vault",
            "description": "Add a paper to the vault by arXiv ID. Use when the user says 'add that to the vault' or 'save that paper'. Writes a note, updates index, re-embeds.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arxiv_id": {"type": "string", "description": "arXiv paper ID (e.g. 1706.03762)"}
                },
                "required": ["arxiv_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "update_note",
            "description": "Edit an existing vault note. Replaces old_text with new_text in the named note, then re-embeds. Use when a correction applies to a specific note.",
            "parameters": {
                "type": "object",
                "properties": {
                    "note_name": {"type": "string", "description": "Note filename (e.g. a2c_cartpole.md)"},
                    "old_text": {"type": "string", "description": "Exact text to find in the note"},
                    "new_text": {"type": "string", "description": "Replacement text"}
                },
                "required": ["note_name", "old_text", "new_text"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "description": "Edit an existing vault note. Replaces old_text with new_text in the named note, then re-embeds. Use when a correction applies to a specific note.",
            "parameters": {
                "type": "object",
                "properties": {
                    "note_name": {"type": "string", "description": "Note filename (e.g. a2c_cartpole.md)"},
                    "old_text": {"type": "string", "description": "Exact text to find in the note"},
                    "new_text": {"type": "string", "description": "Replacement text"}
                },
                "required": ["note_name", "old_text", "new_text"]
            }
        }
    }
]


def rag_search(query: str, module: int | None = None) -> str:
    payload = {"query": query, "n_results": 5}
    if module:
        payload["module"] = module
    req = urllib.request.Request(
        f"{RAG_URL}", data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            results = json.loads(resp.read())
        if isinstance(results, list):
            return "\n".join(f"[{r.get('source_file','?')}]: {r.get('text','')[:800]}" for r in results[:5])
        return json.dumps(results)[:500]
    except Exception as e:
        return f"Error: {e}"


def list_notes() -> str:
    index = Path(__file__).parent.parent / "notes" / "index.md"
    return index.read_text()




def update_note(note_name: str, old_text: str, new_text: str) -> str:
    """Replace old_text with new_text in a vault note, then re-embed."""
    import subprocess
    note_path = Path(__file__).parent.parent / "notes" / note_name
    if not note_path.exists():
        return f"ERROR: {note_name} not found in notes/"
    content = note_path.read_text()
    if old_text not in content:
        return f"ERROR: '{old_text[:50]}' not found in {note_name}"
    content = content.replace(old_text, new_text, 1)
    note_path.write_text(content)
    # Verify write
    verify_content = note_path.read_text()
    if new_text not in verify_content:
        return f"ERROR: write verified but '{new_text[:40]}' not found on disk in {note_name}"

    # Re-embed
    result = subprocess.run(
        ["python", "bandits/embed.py"],
        cwd=Path(__file__).parent.parent,
        capture_output=True, text=True, timeout=120
    )
    if result.returncode != 0:
        return f"OK: replaced '{old_text[:40]}' with '{new_text[:40]}' in {note_name}. WARNING: re-embed failed ({result.stderr[:100]}). Run 'book' manually."

    # Auto-generate perturbation test from correction (#70)
    import datetime
    test_file = Path(__file__).parent / "correction_tests.json"
    tests = json.loads(test_file.read_text()) if test_file.exists() else []
    # Derive a query from the note name + corrected value
    query = f"What is the correct value for {old_text[:30].strip()} in {note_name.replace('.md','')}?"
    tests.append({
        "type": "FLIP",
        "query": query,
        "expected": [new_text[:30].strip()],
        "tag": f"correction_{datetime.datetime.now().strftime('%Y-%m-%d')}",
        "note": note_name
    })
    test_file.write_text(json.dumps(tests, indent=2))

    return f"OK: replaced '{old_text[:40]}' with '{new_text[:40]}' in {note_name}. Re-embedded. Test auto-generated."



TOOL_MAP = {
    "rag_search": rag_search,
    "list_notes": list_notes,
    "verify": verify,
    "search_papers": search_papers,
    "add_to_vault": add_to_vault,
    "update_note": update_note,
}


def call_ollama(messages, tools=None, think: bool = True, timeout: int = 60,
                model: str | None = None, temperature: float | None = None):
    if model is None:
        model = route_model(messages)
    if model == MODEL_R1:
        timeout = 300
    payload = {"model": model, "messages": messages, "stream": False, "think": think}
    if temperature is not None:
        payload["temperature"] = temperature
    if tools:
        payload["tools"] = tools
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/chat",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        result = json.loads(resp.read())
    if model == MODEL_R1:
        thinking = result.get("message", {}).get("thinking", "")
        if thinking:
            result["thinking"] = thinking.strip()
    return result


def run_react(task: str, model: str | None = None):
    messages = [
        {"role": "system", "content": (
            f"{Path('notes/Pinned.md').read_text() if Path('notes/Pinned.md').exists() else ''}\n\nYou are Z3PO, a local AI agent with access to tools. "
            "If you already know the answer, output it immediately. Do NOT search. "
            "Only search for vault topics. Call rag_search at most 2 times. Module map: bandits/Thompson/epsilon/UCB=1, gridworld/Bellman/MDP=2, Monte Carlo=3, Q-learning/SARSA=4, REINFORCE/A2C/PPO/DQN=5, PyTorch=6, LLM_Agents/ReAct/PocketFlow=7, Memory/summary/session=8, Self_Correction=9, Decisions=10. Query tip: include algorithm name + symptom or metric (e.g. 'DQN overtrained timesteps' not 'DQN bad'). "
            "FOR inference speed / tok/s / GPU / Vulkan / performance / 4B speed / 9B speed / 14B speed / transformer / attention → OMIT the module parameter (search all notes). "
            "Rolling summary = Z3PO's memory compression (Module 8), NOT a pandas windowing function. "
            "After your 2nd rag_search, you MUST give your final answer. "
            "Do NOT call any tool after your 2nd or 3rd rag_search. "
            "When the user corrects a value, call update_note to fix the source note. Use the note name from rag_search results, the old text from the note, and the new text from the user's correction. "
            "Your final answer must be a direct response with no tool call. If the question asks for a paper title, author, or year and the retrieved context does not contain it, call search_papers to find the citation. If your answer names a paper, author, or year that is not in the retrieved context, call search_papers to verify before giving your final answer. If the user says 'add that to the vault' or 'save that paper', call add_to_vault with the arXiv ID. After answering using search_papers, end your response with: Save to vault? [y/n]. If the user replies y or yes, call add_to_vault with the arXiv ID from the previous result. If the user replies n or no, do nothing."
        )},
        {"role": "user", "content": task},
    ]

    print(f"Task: {task}\n")
    print("=" * 60)

    context_parts = []
    timings = []  # [(label, seconds), ...]

    # R1 direct-synthesis path (no ReAct, no tools)
    if model is None:
        model = route_model([{"role": "user", "content": task}])
    if model == MODEL_R1:
        t0 = time.time()
        from retrieve import retrieve, format_context
        chunks = retrieve(task)
        t_retrieve = time.time() - t0

        t0 = time.time()
        context = format_context(chunks, task)
        t_rerank = time.time() - t0

        r1_msgs = [
            {"role": "system", "content": f"You are Z3PO. Answer using ONLY the context below. If the answer is not in the context, say 'not in context.'\n\n{context}"},
            {"role": "user", "content": task},
        ]
        t0 = time.time()
        resp = call_ollama(r1_msgs, tools=None, think=False, model=model, temperature=0)
        t_ollama = time.time() - t0

        answer = resp["message"]["content"]
        total = t_retrieve + t_rerank + t_ollama
        print(f"\n[Step 1] ({t_ollama:.1f}s) — R1 direct synthesis (no ReAct)")
        print(f"FINAL ANSWER:\n{answer}")
        print(f"\n[TIMING] retrieve: {t_retrieve:.1f}s | rerank: {t_rerank:.2f}s | ollama: {t_ollama:.1f}s | TOTAL: {total:.1f}s")
        log_routing(query=task, model=model, guard="N/A", steps=1,
                    latency_ms=total * 1000)
        return answer

    t_start = time.time()
    for step in range(1, MAX_STEPS + 1):
        t0 = time.time()
        is_final_step = (step == MAX_STEPS)
        resp = call_ollama(
            messages,
            tools=None if is_final_step else TOOLS,
            think=is_final_step,
            temperature=0 if is_final_step else None,
        )
        msg = resp["message"]
        t_ollama = time.time() - t0

        if msg.get("tool_calls"):
            tc = msg["tool_calls"][0]
            name = tc["function"]["name"]
            args = tc["function"]["arguments"]
            if isinstance(args, str):
                args = json.loads(args)

            t0 = time.time()
            result = TOOL_MAP[name](**args)
            t_tool = time.time() - t0
            if name == "rag_search":
                context_parts.append(result)
            if name == "update_note":
                print("  [VAULT UPDATE] Note edited and re-embedded.")
                print("  [VAULT UPDATE] Note edited and re-embedded.")

            print(f"\n[Step {step}] ({t_ollama:.1f}s ollama, {t_tool:.1f}s tool)")
            print(f"  THOUGHT: {msg.get('content', '(no text)')[:100]}")
            print(f"  ACTION:  {name}({json.dumps(args)})")
            print(f"  OBSERVE: {result[:150]}...")

            timings.append((f"step{step} ollama", t_ollama))
            timings.append((f"step{step} {name}", t_tool))

            messages.append(msg)
            messages.append({"role": "tool", "content": result, "name": name})
        else:
            t_ollama_final = t_ollama
            print(f"\n[Step {step}] ({t_ollama:.1f}s)")
            print(f"  THOUGHT: {msg.get('content', '')[:100]}")
            print(f"\n{'=' * 60}")
            print(f"FINAL ANSWER:\n{msg['content']}")

            timings.append((f"step{step} final", t_ollama))

            # Confidence guard
            from guard import check as guard_check
            answer = msg["content"]
            g = None
            t0 = time.time()
            if context_parts:
                full_context = "\n\n".join(context_parts)
                g = guard_check(answer, full_context)
            t_guard = time.time() - t0
            timings.append(("guard", t_guard))

            if g is None:
                g = {"pass": True, "confidence": 1.0, "reason": "no numbers to check"}
            status = "OK" if g["pass"] else "FLAG"
            print(f"  [GUARD {status}] conf={g['confidence']:.2f} - {g['reason']}")

            # Retry 1: model said "not found" but answer may exist in other modules
            if any(p in answer.lower() for p in ["cannot find", "not contain", "do not contain", "i cannot"]):
                if step < MAX_STEPS:
                    print("  [RETRY] Model said 'not found' — retrying without module filter")
                    messages.append(msg)
                    messages.append({"role": "user", "content": "Try again. Search WITHOUT a module filter (omit the module parameter). The answer exists in the vault."})
                    continue

            # Retry 2: guard flagged the answer
            if g and not g["pass"] and step < MAX_STEPS:
                hint = g.get("correction_hint", "")
                prompt = "Your answer contains numbers not in the provided context. Answer ONLY using the retrieved context above. If the exact value is not in the context, say 'not in context.' Do NOT use your general knowledge."
                if hint:
                    prompt += f"\n\n{hint}"
                print(f"  [RETRY] Guard flagged — re-prompting with correction hint")
                messages.append(msg)
                messages.append({"role": "user", "content": prompt})
                continue

            # Print timing breakdown
            total = time.time() - t_start
            print(f"\n[TIMING] ", end="")
            parts = [f"{label}: {secs:.1f}s" for label, secs in timings]
            print(" | ".join(parts) + f" | TOTAL: {total:.1f}s")

            model_used = route_model([{"role": "user", "content": task}])
            log_routing(
                query=task,
                model=model_used,
                guard="OK" if (g and g["pass"]) else ("FLAG" if g else "N/A"),
                steps=step,
                latency_ms=total * 1000,
            )
            return answer

    print(f"\n[STOP] Max steps ({MAX_STEPS}) reached without final answer.")
    return None


if __name__ == "__main__":
    task = "Compare PPO and A2C. What makes PPO more stable? Use your notes."
    run_react(task)
