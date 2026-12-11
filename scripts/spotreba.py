#!/usr/bin/env python3
"""Weighted token usage per Claude Code session since a date: python3 scripts/spotreba.py [2026-11-28] (default 7 days).
Weights approximate price: input 1, cache write 1.25, cache read 0.1, output 5. Reads ~/.claude/projects/**/*.jsonl."""
import json,glob,os,sys,collections,datetime
since=sys.argv[1] if len(sys.argv)>1 else (datetime.date.today()-datetime.timedelta(days=7)).isoformat()
root=os.path.expanduser('~/.claude/projects')
rows=collections.defaultdict(lambda: collections.Counter())
meta={}
titles={}
seen=set()
for f in glob.glob(root+'/**/*.jsonl',recursive=True):
    if os.path.getmtime(f) < datetime.datetime.fromisoformat(since).timestamp(): continue
    rel=f[len(root)+1:]
    parts=rel.split('/')
    sess=parts[1].replace('.jsonl','')  # main session id (subagents live in <sess>/subagents/)
    sub='subagents' in rel
    title=None
    for line in open(f,errors='ignore'):
        try: e=json.loads(line)
        except: continue
        if e.get('type')=='custom-title' and not sub: titles[sess]=e.get('customTitle') or titles.get(sess)
        if e.get('type')=='user' and sess not in meta and not sub:
            c=e.get('message',{}).get('content')
            if isinstance(c,str): meta[sess]=(parts[0],c[:90].replace('\n',' '))
            elif isinstance(c,list):
                for b in c:
                    if b.get('type')=='text': meta[sess]=(parts[0],b['text'][:90].replace('\n',' ')); break
        m=e.get('message') or {}
        u=m.get('usage'); ts=e.get('timestamp','')
        if not u or ts[:10]<since: continue
        mid=m.get('id'); 
        if mid in seen: continue
        seen.add(mid)
        k=(sess,)
        r=rows[sess]
        r['in']+=u.get('input_tokens',0); r['cw']+=u.get('cache_creation_input_tokens',0)
        r['cr']+=u.get('cache_read_input_tokens',0); r['out']+=u.get('output_tokens',0)
        r['calls']+=1
        if sub: r['sub_w']+=u.get('input_tokens',0)+1.25*u.get('cache_creation_input_tokens',0)+0.1*u.get('cache_read_input_tokens',0)+5*u.get('output_tokens',0)
        r['model:'+str(m.get('model'))]+=1
        r['day:'+ts[:10]]+=u.get('input_tokens',0)+1.25*u.get('cache_creation_input_tokens',0)+0.1*u.get('cache_read_input_tokens',0)+5*u.get('output_tokens',0)
def w(r): return r['in']+1.25*r['cw']+0.1*r['cr']+5*r['out']
tot=sum(w(r) for r in rows.values()) or 1
days=collections.Counter()
for r in rows.values():
    for k,v in r.items():
        if k.startswith('day:'): days[k[4:]]+=v
print(f"Spotřeba od {since}: {tot/1e6:.0f} M (vážené jako cena), {len(rows)} session\n")
print("Po dnech:")
for d in sorted(days): print(f"  {d}  {days[d]/1e6:6.1f} M  " + "#"*int(days[d]/tot*60))
print("\nNejdražší session:")
print(f"  {'podíl':>5}  {'M':>5}  {'kontext':>7}  {'subag.':>6}  název")
for s_,r in sorted(rows.items(), key=lambda x:-w(x[1]))[:15]:
    name=titles.get(s_) or meta.get(s_,('',''))[1]
    if name.startswith('<scheduled-task name="'): name='plánovaná úloha: '+name.split('"')[1]
    elif name.startswith('<') or name.startswith('Background') or name.startswith('Task'): name='(bez názvu) '+s_[:8]
    avg=r['cr']/max(r['calls'],1)/1000
    print(f"  {w(r)/tot*100:4.0f} %  {w(r)/1e6:5.1f}  {avg:5.0f} k  {r['sub_w']/max(w(r),1)*100:4.0f} %  {name[:70]}")
print("\nkontext = kolik tokenů průměrně četl každý krok (hlavní cena); subag. = podíl subagentů")
