import json, sys
from pathlib import Path
raw=json.loads(Path(sys.argv[1]).read_text())
rows={(r['scenario'],r['event']):r for r in raw['rows']}
assert len(rows)==len(raw['rows'])==11
for scenario in ('repair_same_transaction','explicit_rollback'):
    e=rows[scenario,'commit_error']; assert e['in_transaction'] is True and e['reader']==[] and e['writer']==[['op-A',7]] and e['error']=='SQLITE_CONSTRAINT_FOREIGNKEY'
for scenario in ('repair_same_transaction','valid_first_commit'):
    assert rows[scenario,'reopen']['reader']==[['op-A',7]]
assert rows['explicit_rollback','reopen']['reader']==[]
assert rows['explicit_rollback','rollback']['in_transaction'] is False
assert rows['repair_same_transaction','repair_commit']['in_transaction'] is False
print('PASS 11 unique observations; 2 commit-error states; 3 reopen outcomes; 2 terminal-state controls')
