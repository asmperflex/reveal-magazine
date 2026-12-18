import os,re,sys
root=sys.argv[1]; bad=set(); n=0
for d,_,fs in os.walk(root):
  for f in fs:
    if not f.endswith('.html'): continue
    p=os.path.join(d,f); s=open(p,encoding='utf8').read(); n+=1
    for u in re.findall(r'(?:href|src)="(/[^"#?]*)',s):
      if u.startswith('//'): continue
      t=os.path.join(root,u.lstrip('/'))
      if not (os.path.isfile(t) or os.path.isfile(os.path.join(t,'index.html'))): bad.add((p.replace(root,''),u))
print(root,n,'pages',len(bad),'broken'); [print(' ',b) for b in sorted(bad)[:30]]
sys.exit(1 if bad else 0)
