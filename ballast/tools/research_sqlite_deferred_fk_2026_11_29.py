import sqlite3, tempfile, pathlib, json, datetime, time, sys
start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.perf_counter()
rows=[]
for scenario in ['repair_same_transaction','explicit_rollback','valid_first_commit']:
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)/'effect.db'; w=sqlite3.connect(p,isolation_level=None); v=sqlite3.connect(p,isolation_level=None)
        w.execute('PRAGMA foreign_keys=ON'); w.executescript('CREATE TABLE parent(id INTEGER PRIMARY KEY); CREATE TABLE effect(id TEXT PRIMARY KEY, pid INTEGER REFERENCES parent(id) DEFERRABLE INITIALLY DEFERRED);')
        def snap(event,error=None):
            rows.append(dict(scenario=scenario,event=event,in_transaction=w.in_transaction,writer=w.execute('SELECT id,pid FROM effect ORDER BY id').fetchall(),reader=v.execute('SELECT id,pid FROM effect ORDER BY id').fetchall(),error=error))
        w.execute('BEGIN');
        if scenario=='valid_first_commit': w.execute('INSERT INTO parent VALUES(7)')
        w.execute("INSERT INTO effect VALUES('op-A',7)"); snap('insert')
        try: w.execute('COMMIT'); snap('commit')
        except sqlite3.IntegrityError as e:
            snap('commit_error',e.sqlite_errorname)
            if scenario=='repair_same_transaction': w.execute('INSERT INTO parent VALUES(7)'); w.execute('COMMIT'); snap('repair_commit')
            else: w.execute('ROLLBACK'); snap('rollback')
        w.close();v.close(); q=sqlite3.connect(p); rows.append(dict(scenario=scenario,event='reopen',reader=q.execute('SELECT id,pid FROM effect ORDER BY id').fetchall())); q.close()
print(json.dumps(dict(run='BALLAST-20261129-SQLITE-DEFERRED-FK-01',start=start,end=datetime.datetime.now(datetime.timezone.utc).isoformat(),elapsed_ms=round((time.perf_counter()-t)*1000,3),python=sys.version.split()[0],sqlite=sqlite3.sqlite_version,rows=rows),ensure_ascii=False,indent=2))
