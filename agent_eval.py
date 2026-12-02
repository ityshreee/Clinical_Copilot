"""Real agent on 8 questions. Measures whether expected records are cited. Does not score wording."""
import time, app
CASES = [("SYN-001","What is the INR?",{"A5"}), ("SYN-001","Any sign of bleeding?",{"A6"}),
 ("SYN-001","Any knee problem?",{"A3","A13"}), ("SYN-001","How is diabetes control?",{"A10","A11"}),
 ("SYN-002","How is kidney function?",{"B10","B12"}), ("SYN-002","What is the potassium level?",{"B4"}),
 ("SYN-002","Any dizziness?",{"B5"}), ("SYN-002","What are the blood pressure findings?",{"B1","B11"})]
tp=total=cited=done=0
for pid,q,want in CASES:
    t=time.time()
    try: out=app.run_agent(pid, app.scoped(pid), q)
    except Exception as e: print(q, "ERROR", getattr(e,"detail",e)); time.sleep(20); continue
    got={r["id"] for r in out["records"]} if not out.get("incomplete") else set()
    done+=1; tp+=len(got&want); total+=len(want); cited+=len(got)
    print(f"{q} expected={sorted(want)} cited={sorted(got)} {time.time()-t:.1f}s")
    time.sleep(10)   # stay under free-tier rate limits
if done: print(f"Completed {done}/{len(CASES)}. Citation recall {tp/total:.2f}, precision {tp/cited if cited else 0:.2f} (completed only). Model {app.AGENT_MODEL}")
