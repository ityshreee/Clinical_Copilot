"""Run: python check.py  (makes real calls)"""
import sys
import app
bad = False
def step(name, fn, fix):
    global bad
    try: print("PASS", name, fn() or "")
    except Exception as e:
        bad = True; print(f"FAIL {name}: {getattr(e,'detail',e)}\n     Fix: {fix}")
rs = []
def database():
    rs.extend(app.scoped("SYN-001"))
step("MySQL", database, "Start the MySQL80 service")
step("Local embeddings", lambda: (app.embed(["hello"]), "")[1], "Open Ollama (agent falls back to keyword search without it)")
def agent():
    out = app.run_agent("SYN-001", rs, "What is the INR?")
    if out.get("incomplete") or not any(r["id"]=="A5" for r in out["records"]): raise RuntimeError(f"unexpected result {out['trace']}")
    return "(" + " > ".join(t["tool"] for t in out["trace"]) + ")"
step("AI agent", agent, "Check GROQ_API_KEY in .env and internet")
sys.exit("Not ready." if bad else 0)
