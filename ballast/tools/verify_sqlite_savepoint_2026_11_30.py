import copy, json, sys

MEMBER = ['T','A','I1']
SEQUENCES = {
 'inner_rollback': ['BEGIN','SAVEPOINT s','INSERT','RELEASE s','ROLLBACK','REOPEN'],
 'inner_commit': ['BEGIN','SAVEPOINT s','INSERT','RELEASE s','COMMIT','REOPEN'],
 'outer_release': ['SAVEPOINT s','INSERT','RELEASE s','REOPEN'],
 'same_name': ['SAVEPOINT s','SAVEPOINT s','INSERT','RELEASE s','ROLLBACK TO s','RELEASE s','REOPEN'],
 'post_read_drift': ['SAVEPOINT s','INSERT','RELEASE s','DELETE','REOPEN'],
}
def verify(data):
    groups = {}
    for name, i, command, active, writer, reader in data['observations']:
        assert name in SEQUENCES and i == len(groups.setdefault(name, []))
        assert command == SEQUENCES[name][i]
        if command != 'REOPEN':
            assert type(active) is bool and writer in ([], [MEMBER])
        else:
            assert active is None and writer is None
        assert reader in ([], [MEMBER])
        groups[name].append((command, active, writer, reader))
    assert set(groups) == set(SEQUENCES)
    for name, g in groups.items():
        assert len(g) == len(SEQUENCES[name])
        for command, active, writer, reader in g:
            if command == 'INSERT': assert active and writer == [MEMBER] and reader == []
            if command == 'RELEASE s' and active: assert writer == [MEMBER] and reader == []
        assert g[-1][3] == ([MEMBER] if name in ('inner_commit','outer_release') else [])
    for name in ('inner_rollback','inner_commit','same_name'):
        assert next(x for x in groups[name] if x[0]=='RELEASE s')[1:] == (True,[MEMBER],[])
    assert groups['outer_release'][2][1:] == (False,[MEMBER],[MEMBER])
    assert groups['post_read_drift'][2][3] == [MEMBER] and groups['post_read_drift'][3][3] == []
    return len(groups), sum(map(len, groups.values()))

if __name__ == '__main__':
    data=json.load(open(sys.argv[1], encoding='utf-8')); print('PASS scenarios=%d observations=%d' % verify(data))
    probes = [lambda a:a.append(a[0]), lambda a:a.pop(), lambda a:a[3][5].append(MEMBER), lambda a:a[3][4].append(MEMBER), lambda a:a[3][4].append(['T','B','I1']), lambda a:a[3].__setitem__(3,None), lambda a:a[3][4].__setitem__(0,['T','A','I2'])]
    for p in probes:
        mutant=copy.deepcopy(data); p(mutant['observations'])
        try: verify(mutant)
        except AssertionError: continue
        raise SystemExit('FAIL accepted mutation')
    print('PASS tamper_rejections=%d/%d' % (len(probes),len(probes)))
