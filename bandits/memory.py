import time
from dataclasses import dataclass, field

@dataclass
class Turn:
    role: str
    content: str
    timestamp: float = field(default_factory=time.time)

class MemoryBuffer:
    def __init__(self, max_tokens=3000, summary_max=300):
        self.max_tokens = max_tokens
        self.summary_max = summary_max
        self.summary = ""
        self.turns = []
        self.pinned = ""

    def add_turn(self, role, content):
        self.turns.append(Turn(role=role, content=content))

    def token_count(self):
        total = len(self.summary)
        for t in self.turns:
            total += len(t.content)
        return total // 4

    def needs_summary(self):
        v = sum(len(t.content) for t in self.turns) // 4
        return v > (self.max_tokens * 0.7)
    def summarize(self, ollama_fn):
        keep = self.turns[-5:]
        to_sum = self.turns[:-5]
        txt = chr(10).join(f"[{t.role}]: {t.content}" for t in to_sum)
        if self.summary:
            p = "Existing:"+chr(10)+self.summary+chr(10)+chr(10)+"New:"+chr(10)+txt+chr(10)+f"Merge under {self.summary_max} tokens."
        else:
            p = "Summarize. Preserve decisions, constraints, paths, open questions. Under "+str(self.summary_max)+" tokens."+chr(10)+txt
        resp = ollama_fn([{"role": "user", "content": p}])
        self.summary = resp["message"]["content"]
        self.turns = keep

    def build_context(self):
        msgs = []
        if self.pinned:
            msgs.append({"role": "system", "content": self.pinned})
        if self.summary:
            msgs.append({"role": "system", "content": "[Summary]\n" + self.summary})
        for t in self.turns:
            msgs.append({"role":t.role,"content":t.content})
        return msgs

    def to_session_record(self):
        return {"summary": self.summary,"turn_count": len(self.turns),"token_count": self.token_count(),"timestamp": time.time()}
def save_session(summary, metadata=None):
    import chromadb, requests
    client = chromadb.PersistentClient(path="checkpoints/vector_db")
    col = client.get_or_create_collection("sessions", embedding_function=None)
    r = requests.post("http://localhost:11434/api/embed", json={"model":"nomic-embed-text","input":summary})
    emb = r.json()["embeddings"][0]
    col.add(ids=[str(time.time())], documents=[summary], embeddings=[emb], metadatas=[metadata or {"ts": time.time()}])
    print(f"Session saved to ChromaDB ({col.count()} total)")
    print(f"Session saved to ChromaDB ({col.count()} total)")
def load_sessions(query, top_k=3):
    import chromadb, requests
    client = chromadb.PersistentClient(path="checkpoints/vector_db")
    col = client.get_or_create_collection("sessions", embedding_function=None)
    if col.count() == 0:
        return []
    r = requests.post("http://localhost:11434/api/embed", json={"model":"nomic-embed-text","input":query})
    emb = r.json()["embeddings"][0]
    res = col.query(query_embeddings=[emb], n_results=top_k)
    return res["documents"][0]
    res = col.query(query_embeddings=[emb], n_results=top_k)
    return res["documents"][0]
