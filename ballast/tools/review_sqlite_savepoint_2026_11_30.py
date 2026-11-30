import copy, json, sys

PLANS = {
    'inner_rollback': 'BEGIN|SAVEPOINT s|INSERT|RELEASE s|ROLLBACK',
    'inner_commit': 'BEGIN|SAVEPOINT s|INSERT|RELEASE s|COMMIT',
    'outer_release': 'SAVEPOINT s|INSERT|RELEASE s',
    'same_name': 'SAVEPOINT s|SAVEPOINT s|INSERT|RELEASE s|ROLLBACK TO s|RELEASE s',
    'post_read_drift': 'SAVEPOINT s|INSERT|RELEASE s|DELETE',
}
MEMBER = [['T', 'A', 'I1']]

def require(ok):
    if not ok:
        raise ValueError('invalid observation')

def expected():
    result = []
    for name, plan in PLANS.items():
        stack, working, committed = [], False, False
        for i, cmd in enumerate(plan.split('|')):
            if cmd in ('BEGIN', 'SAVEPOINT s'):
                stack.append((cmd, working))
            elif cmd == 'INSERT':
                require(bool(stack)); working = True
            elif cmd == 'RELEASE s':
                require(stack[-1][0] == 'SAVEPOINT s'); stack.pop()
                if not stack: committed = working
            elif cmd == 'ROLLBACK TO s':
                require(stack[-1][0] == 'SAVEPOINT s'); working = stack[-1][1]
            elif cmd == 'ROLLBACK':
                stack.clear(); working = committed
            elif cmd == 'COMMIT':
                stack.clear(); committed = working
            elif cmd == 'DELETE':
                require(not stack); working = committed = False
            result.append([name, i, cmd, bool(stack), MEMBER if working else [], MEMBER if committed else []])
        require(not stack)
        result.append([name, i+1, 'REOPEN', None, None, MEMBER if committed else []])
    return result

def verify(data):
    require(type(data) is dict and type(data.get('observations')) is list)
    obs = data['observations']; exp = expected()
    require(len(obs) == len(exp))
    for row, target in zip(obs, exp):
        require(type(row) is list and len(row) == 6)
        require(all(type(a) is type(b) and a == b for a, b in zip(row, target)))
    return len(obs)

def mutations(data):
    for i, row in enumerate(data['observations']):
        for j, value in enumerate(row):
            alternatives = {0:['foreign'], 1:[True if value == 1 else False if value == 0 else -1, row[1]+1], 2:['UNKNOWN'], 3:[not value, None] if type(value) is bool else [False], 4:[[], MEMBER, [['T','B','I1']], MEMBER+MEMBER, None], 5:[[], MEMBER, [['T','A','I2']], MEMBER+MEMBER, None]}[j]
            for new in alternatives:
                if type(new) is type(value) and new == value: continue
                mutant = copy.deepcopy(data); mutant['observations'][i][j] = new
                yield mutant
        mutant = copy.deepcopy(data); mutant['observations'].pop(i); yield mutant
        mutant = copy.deepcopy(data); mutant['observations'].insert(i, copy.deepcopy(row)); yield mutant
    mutant = copy.deepcopy(data); mutant['observations'].reverse(); yield mutant

if __name__ == '__main__':
    original, replay = [json.load(open(path, encoding='utf-8')) for path in sys.argv[1:]]
    require(verify(original) == verify(replay) == 28)
    require(original['observations'] == replay['observations'])
    count = 0
    for mutant in mutations(original):
        try: verify(mutant)
        except ValueError: count += 1; continue
        raise SystemExit('FAIL accepted mutation')
    print('PASS original=28 replay=28 exact_observations=true')
    print('PASS strict_mutation_rejections=%d/%d' % (count,count))
