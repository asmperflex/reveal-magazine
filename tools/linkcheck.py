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
# A line in _redirects wins over a page of the same address, so a page that comes back stays out of reach until its line goes.
r=os.path.join(root,'_redirects')
for l in open(r,encoding='utf8') if os.path.isfile(r) else []:
  w=l.split()
  if len(w)<2 or w[0][0]=='#': continue
  if '*' not in w[0] and os.path.isfile(os.path.join(root,w[0].strip('/'),'index.html')): bad.add(('_redirects hides the page',w[0]))
  t=os.path.join(root,w[1].lstrip('/'))
  if w[1][0]=='/' and ':' not in w[1] and not (os.path.isfile(t) or os.path.isfile(os.path.join(t,'index.html'))): bad.add(('_redirects leads nowhere',w[1]))
print(root,n,'pages',len(bad),'broken'); [print(' ',b) for b in sorted(bad)[:30]]
sys.exit(1 if bad else 0)
