import re, sys, collections
path = sys.argv[1]
lines = open(path).read().splitlines()
start = next(i for i,l in enumerate(lines) if l.startswith('| Mechanism | What it does'))
rows = []
for l in lines[start+2:]:
    if not l.startswith('|'): break
    c = [x.strip() for x in l.strip('|').split(' | ')]
    rows.append(dict(name=c[0], by=c[2], on=c[3], lines=int(c[4]), brought=c[5], changed=c[6], multi=c[7], tram=c[8]))
print("rows", len(rows))
main = [r for r in rows if r['on']=='`main`']; inv=[r for r in rows if r['on']!='`main`']
print("main", len(main), "invite-only", len(inv))
print("both named: all", sum(r['by']=='both' for r in rows), "main", sum(r['by']=='both' for r in main))
print("one-reader rows", [(r['name'], r['lines'], r['on']) for r in rows if r['by']!='both'])
print("main lines", sum(r['lines'] for r in main), "all lines", sum(r['lines'] for r in rows))
for k in ('tram','brought'):
    d=collections.defaultdict(lambda:[0,0])
    for r in main: d[r[k]][0]+=1; d[r[k]][1]+=r['lines']
    print(k, dict(d))
print("multi on main", sum(r['multi']=='yes' for r in main))
print("changed values", collections.Counter(r['changed'] for r in rows))
REQ = {'Titles','Quiet','Invite'}
def later(r, pin_counts=False):
    xs = [x.strip() for x in r['changed'].split(',')] if r['changed']!='none' else []
    return [x for x in xs if x in REQ or (pin_counts and x=='Pin move')]
for pc in (False, True):
    q = [r for r in main if r['multi']=='yes' or len(later(r,pc))>=2]
    top = max(len(later(r,pc)) for r in q)
    best = [(r['name'], r['lines'], r['changed']) for r in q if len(later(r,pc))==top]
    print("pin move counted" if pc else "pin move not counted", "qualify", len(q), "top", top, best)
print("main rows changed by >=1 request", [(r['name'], r['changed'], r['multi']) for r in main if later(r)])
print("top3 main", sorted(main, key=lambda r:-r['lines'])[:3] and [(r['name'],r['lines']) for r in sorted(main,key=lambda r:-r['lines'])[:3]], sum(r['lines'] for r in sorted(main,key=lambda r:-r['lines'])[:3]))
print("tram offers it", [(r['name'],r['lines']) for r in main if r['tram']=='offers it'])
