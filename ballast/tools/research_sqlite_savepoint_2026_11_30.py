import json, sqlite3, sys, tempfile
from pathlib import Path
from time import perf_counter_ns

PLAN = {
    'inner_rollback': ['BEGIN', 'SAVEPOINT s', 'INSERT', 'RELEASE s', 'ROLLBACK'],
    'inner_commit': ['BEGIN', 'SAVEPOINT s', 'INSERT', 'RELEASE s', 'COMMIT'],
    'outer_release': ['SAVEPOINT s', 'INSERT', 'RELEASE s'],
    'same_name': ['SAVEPOINT s', 'SAVEPOINT s', 'INSERT', 'RELEASE s', 'ROLLBACK TO s', 'RELEASE s'],
    'post_read_drift': ['SAVEPOINT s', 'INSERT', 'RELEASE s', 'DELETE'],
}

def rows(c):
    return c.execute('SELECT task, member, incarnation FROM effects ORDER BY task, member, incarnation').fetchall()

def run():
    start = perf_counter_ns()
    out = []
    for name, commands in PLAN.items():
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'trial.sqlite'
            w = sqlite3.connect(path, isolation_level=None)
            w.execute('CREATE TABLE effects(task TEXT, member TEXT, incarnation TEXT, PRIMARY KEY(task, member, incarnation))')
            r = sqlite3.connect(path, isolation_level=None)
            for i, sql in enumerate(commands):
                w.execute({'INSERT': "INSERT INTO effects VALUES ('T','A','I1')", 'DELETE': "DELETE FROM effects WHERE task='T'"}.get(sql, sql))
                out.append([name, i, sql, w.in_transaction, rows(w), rows(r)])
            w.close(); r.close()
            with sqlite3.connect(path) as fresh:
                out.append([name, len(commands), 'REOPEN', None, None, rows(fresh)])
    return {'python': sys.version.split()[0], 'sqlite': sqlite3.sqlite_version, 'observations': out, 'elapsed_ns': perf_counter_ns()-start}

if __name__ == '__main__':
    print(json.dumps(run(), separators=(',', ':')))
