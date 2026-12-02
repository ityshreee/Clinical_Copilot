"""REAL MySQL (copilot_test), SIMULATED agent model and embeddings."""
import os, json
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
os.environ.update(DB_NAME="copilot_test", PW_DR_A="a-test", PW_DR_B="b-test")
import app, setup_db
from fastapi.testclient import TestClient
con=app.connect(); setup_db.reset_test(con); con.close()
app.ollama=lambda p,b: {"embeddings":[[1,1]]*len(b["input"])}
def call(name,args): return {"tool_calls":[{"id":"c","type":"function","function":{"name":name,"arguments":json.dumps(args)}}]}
script=[]; sent=[]
def fake(messages): sent.append(json.dumps(messages)); return script.pop(0)
app.groq=fake
c=TestClient(app.app)
h={"Authorization":"Bearer "+c.post("/api/login",json={"username":"dr_a","password":"a-test"}).json()["token"]}
ask=lambda: c.post("/api/patients/SYN-001/ask",headers=h,json={"question":"q"}).json()
ans=lambda i: call("submit_answer",{"statements":[{"text":"t","ids":[i]}]})
script[:]=[ans("A1"), call("list_records",{"type":"lab","patient":"SYN-002"}), ans("B4"), ans("A5")]
r=ask()
assert [x["id"] for x in r["records"]]==["A5"] and sum("rejected" in t["result"] for t in r["trace"])==2
assert "Serum potassium" not in "".join(sent)          # other patient never reaches the model
script[:]=[call("check_drug_safety",{"proposed_drug":"amoxicillin"}), ans("A4")]
assert "warning" in ask()["trace"][0]["result"]
script[:]=[call("delete_all",{})]*6
r=ask(); assert r["incomplete"] and not r["statements"]
def down(p,b): raise OSError()
app.ollama=down
script[:]=[call("search_records",{"query":"INR"}), ans("A5")]
assert "keyword fallback" in ask()["trace"][0]["result"]
assert c.post("/api/patients/SYN-002/ask",headers=h,json={"question":"q"}).status_code==403
assert c.get("/",headers={"host":"abc.trycloudflare.com"}).status_code==200
assert c.get("/",headers={"host":"evil.example"}).status_code==400
print("all tests passed")
