"""Run once: creates the MySQL databases, a restricted app user, demo data and .env."""
import getpass, os, secrets, sys
import pymysql
from seed import PATIENTS

TABLES = [
 """CREATE TABLE IF NOT EXISTS records(patient VARCHAR(30), id VARCHAR(30), type VARCHAR(20) NOT NULL,
    text VARCHAR(1000) NOT NULL, drug VARCHAR(60), PRIMARY KEY(patient,id))""",
 """CREATE TABLE IF NOT EXISTS embeddings(patient VARCHAR(30), id VARCHAR(30), model VARCHAR(100),
    hash CHAR(64) NOT NULL, vector LONGTEXT NOT NULL, PRIMARY KEY(patient,id,model),
    FOREIGN KEY(patient,id) REFERENCES records(patient,id) ON DELETE CASCADE)""",
 """CREATE TABLE IF NOT EXISTS audit(n BIGINT AUTO_INCREMENT PRIMARY KEY, time DOUBLE,
    user VARCHAR(40), action VARCHAR(20), patient VARCHAR(255))"""]

def build(cur, name):
    cur.execute(f"CREATE DATABASE IF NOT EXISTS {name} CHARACTER SET utf8mb4 COLLATE utf8mb4_bin")
    cur.execute(f"USE {name}")
    for t in TABLES: cur.execute(t)
    cur.executemany("INSERT IGNORE INTO records VALUES(%s,%s,%s,%s,%s)",
        [(p,*r) for p,rs in PATIENTS.items() for r in rs])

def reset_test(con):
    """Used by test_app.py. Only ever touches copilot_test."""
    with con.cursor() as cur:
        cur.execute("USE copilot_test")
        for t in ("embeddings","audit","records"): cur.execute(f"DELETE FROM {t}")
        build_rows = [(p,*r) for p,rs in PATIENTS.items() for r in rs]
        cur.executemany("INSERT INTO records VALUES(%s,%s,%s,%s,%s)", build_rows)

def main():
    env = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if os.path.exists(env): sys.exit(".env already exists, so setup has run. Delete .env to set up again.")
    host = "127.0.0.1"
    port = int(input("MySQL port [3306]: ") or 3306)
    admin = input("MySQL admin user [root]: ") or "root"
    con = pymysql.connect(host=host, port=port, user=admin, password=getpass.getpass("MySQL admin password: "), autocommit=True)
    pw = "Cp1!" + secrets.token_urlsafe(18)
    with con.cursor() as cur:
        for name in ("copilot","copilot_test"): build(cur, name)
        for h in ("localhost","127.0.0.1"):
            who = f"'copilot_app'@'{h}'"
            cur.execute(f"CREATE USER IF NOT EXISTS {who} IDENTIFIED BY %s", (pw,))
            cur.execute(f"ALTER USER {who} IDENTIFIED BY %s", (pw,))
            cur.execute(f"GRANT SELECT, INSERT ON copilot.records TO {who}")
            cur.execute(f"GRANT SELECT, INSERT, UPDATE ON copilot.embeddings TO {who}")
            cur.execute(f"GRANT INSERT ON copilot.audit TO {who}")
            cur.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON copilot_test.* TO {who}")
    con.close()
    logins = {k: secrets.token_urlsafe(9) for k in ("PW_DR_A","PW_DR_B")}
    values = {"DB_HOST":host,"DB_PORT":port,"DB_USER":"copilot_app","DB_PASSWORD":pw,"DB_NAME":"copilot",**logins}
    with open(env,"w") as f: f.writelines(f"{k}={v}\n" for k,v in values.items())
    print(f"Setup complete.\nApp logins (also saved in .env):\n  dr_a / {logins['PW_DR_A']}\n  dr_b / {logins['PW_DR_B']}")

if __name__ == "__main__": main()
