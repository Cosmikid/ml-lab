import sys
sys.path.insert(0, "bandits")
from memory import MemoryBuffer, save_session, load_sessions
from react_agent import call_ollama

def test_30_turn():
    buf = MemoryBuffer(max_tokens=400, summary_max=200)

    facts = {
        "file_path": "/home/daily/projects/ml-lab/bandits/ppo_cartpole.py",
        "gamma": "0.9",
        "decision": "shared trunk architecture",
        "lr": "3e-4",
    }

    turns = [
        ("user", "Hey Z3PO, I'm working on the PPO script."),
        ("assistant", "Sure, which PPO script? The one at /home/daily/projects/ml-lab/bandits/ppo_cartpole.py?"),
        ("user", "Yeah that one. What's the gamma value?"),
        ("assistant", "Gamma is 0.9 in that config."),
        ("user", "And the learning rate?"),
        ("assistant", "Learning rate is 3e-4 for both actor and critic."),
        ("user", "What architecture did we decide on?"),
        ("assistant", "We decided on a shared trunk architecture — 2x128 Tanh with separate actor/critic heads."),
        ("user", "How many GAE lambda?"),
        ("assistant", "GAE lambda is 0.95."),
        ("user", "Clip range?"),
        ("assistant", "Clip is 0.2, standard PPO."),
        ("user", "Rollout size?"),
        ("assistant", "Rollout is 512 timesteps, 4 update epochs."),
        ("user", "How many episodes did we train?"),
        ("assistant", "2000 episodes total."),
        ("user", "When did it first hit 500?"),
        ("assistant", "First hit 500 at episode 1100."),
        ("user", "Wall time?"),
        ("assistant", "2 minutes 30 seconds total."),
        ("user", "Was the final eval clean?"),
        ("assistant", "Yes, 500 x 5 on greedy eval. No wobble."),
        ("user", "Compared to A2C?"),
        ("assistant", "A2C was wobbly (500 then 60 then 500). PPO is cleaner because of the clip."),
        ("user", "What's the key lesson?"),
        ("assistant", "The clip is what makes PPO proximal. Bounded updates prevent policy collapse."),
        ("user", "Any other notes?"),
        ("assistant", "The shared trunk was critical. Separate actor/critic with different LRs caused oscillation."),
        ("user", "OK great. What's next?"),
        ("assistant", "Next is the verification tool — Python checker as external verifier."),
        ("user", "Sounds good. Thanks."),
    ]

    print(f"Adding {len(turns)} turns...")
    summary_triggered = False

    for i, (role, text) in enumerate(turns):
        buf.add_turn(role, text)
        if buf.needs_summary() and not summary_triggered:
            print(f"  Summarization triggered at turn {i+1} (token_count={buf.token_count()})")
            buf.summarize(call_ollama)
            summary_triggered = True

    assert summary_triggered, "FAIL: summarization never triggered"
    print("PASS: summarization triggered")

    context = buf.build_context()
    if isinstance(context, list):
        context = " ".join(str(c) for c in context)
    print(f"  Context length after summary: {len(context)} chars")

    context_lower = context.lower()
    found = []
    for key, val in facts.items():
        if val.lower() in context_lower or key in context_lower:
            found.append(key)

    print(f"  Facts found in context: {found}/{len(facts)}")
    assert len(found) >= 2, f"FAIL: only {len(found)}/4 facts survived. Context: {context[:200]}"
    print(f"PASS: {len(found)}/4 key facts survived summarization")

    print("")
    print("Testing cross-session retrieval...")
    record = buf.to_session_record()
    save_session(record["summary"], metadata={"topic": "PPO CartPole training results"})
    print("  Session saved.")

    results = load_sessions("ppo cartpole gamma learning rate", top_k=3)
    assert len(results) > 0, "FAIL: no sessions returned"
    print(f"  Retrieved {len(results)} session(s)")
    top = results[0]
    print(f"  Top result: {str(top)[:100]}...")
    print("PASS: cross-session retrieval returned results")

    print("")
    print("=== ALL TESTS PASSED ===")

if __name__ == "__main__":
    test_30_turn()
