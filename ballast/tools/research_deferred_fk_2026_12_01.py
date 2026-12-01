import sqlite3,tempfile,json,sys
from pathlib import Path
from contextlib import closing
from datetime import datetime,timezone
out={"executed_at":datetime.now(timezone.utc).isoformat(),"python":sys.version.split()[0],"sqlite":sqlite3.sqlite_version,"scope":"local temporary SQLite fixtures; no external effects","trials":[]}
with tempfile.TemporaryDirectory(prefix="ballast-fk-") as temp:
    for action in ("repair","rollback"):
        db=Path(temp)/(action+".db")
        c=sqlite3.connect(db,isolation_level=None)
        c.execute("PRAGMA foreign_keys=ON")
        c.executescript("CREATE TABLE parent(id INTEGER PRIMARY KEY); CREATE TABLE child(id INTEGER PRIMARY KEY,pid INTEGER REFERENCES parent(id) DEFERRABLE INITIALLY DEFERRED);")
        reader=sqlite3.connect(db,isolation_level=None)
        c.execute("BEGIN")
        c.execute("INSERT INTO child VALUES(1,7)")
        row={"path":action,"insert_accepted":True,"writer_before_commit":c.execute("SELECT * FROM child").fetchall(),"reader_before_commit":reader.execute("SELECT * FROM child").fetchall(),"fk_check":c.execute("PRAGMA foreign_key_check").fetchall()}
        try:
            c.execute("COMMIT")
            raise AssertionError("invalid deferred constraint committed")
        except sqlite3.IntegrityError as e:
            row["commit_error"]={"name":e.sqlite_errorname,"message":str(e)}
        row["active_after_failure"]=c.in_transaction
        row["writer_after_failure"]=c.execute("SELECT * FROM child").fetchall()
        row["reader_after_failure"]=reader.execute("SELECT * FROM child").fetchall()
        if action=="repair":
            c.execute("INSERT INTO parent VALUES(7)")
            c.execute("COMMIT")
        else:
            c.execute("ROLLBACK")
        row["active_after_resolution"]=c.in_transaction
        reader.close();c.close()
        with closing(sqlite3.connect(db)) as reopened:
            row["reopened_child"]=reopened.execute("SELECT * FROM child").fetchall()
            row["reopened_parent"]=reopened.execute("SELECT * FROM parent").fetchall()
            row["reopened_fk_check"]=reopened.execute("PRAGMA foreign_key_check").fetchall()
        assert row["active_after_failure"] and row["reader_after_failure"]==[]
        assert row["writer_after_failure"]==[(1,7)]
        assert not row["active_after_resolution"] and row["reopened_fk_check"]==[]
        assert row["reopened_child"]==([(1,7)] if action=="repair" else [])
        out["trials"].append(row)
out["temporary_databases_removed"]=not Path(temp).exists()
assert out["temporary_databases_removed"]
print(json.dumps(out,indent=2))
