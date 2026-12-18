# Preview copy for claude.ai: relative links (relativize.py), search meta, comparator JSON paths, and the file list for publishing.
import os, re, sys, json, subprocess, shutil
src, dst, listfile = sys.argv[1:4]
shutil.rmtree(dst, ignore_errors=True)
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'relativize.py'), src, dst], check=True)
p = os.path.join(dst, 'index.html'); s = open(p).read()
open(p, 'w').write(s.replace('<head>', '<head><meta name="claude:search" content="search/index.html?q={q}">', 1))
p = os.path.join(dst, 'compare', 'index.html'); s = open(p).read()
s = s.replace('"i":"/img-a/', '"i":"../img-a/')
s = re.sub(r'"u":"/([^"]*/)"', lambda m: '"u":"../' + m.group(1) + 'index.html"', s)
open(p, 'w').write(s)
fl = [{"as": os.path.relpath(os.path.join(r, x), dst), "path": os.path.abspath(os.path.join(r, x))} for r, d, f in os.walk(dst) for x in f]
json.dump(fl, open(listfile, 'w'), separators=(',', ':'))
print(len(fl), 'files')
