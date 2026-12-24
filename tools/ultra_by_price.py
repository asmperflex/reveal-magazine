import re, sys, glob, collections
root = sys.argv[1]
apply = len(sys.argv) > 2 and sys.argv[2] == "--apply"
changed, skipped_nonusd, kept = [], [], 0
cats = collections.Counter()
for path in sorted(glob.glob(root + "/src/content/articles/*.md")):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m: continue
    fm = m.group(1)
    def field(name):
        r = re.search(r'^%s:\s*"?(.*?)"?\s*$' % name, fm, re.M)
        return r.group(1) if r else None
    price, cat, tier = field("price"), field("category"), field("tier")
    cats[cat] += 1
    if not price: continue
    seg = price.split("/")[0].strip()
    if not re.match(r"^(US)?\$", seg):
        skipped_nonusd.append(path); continue
    nums = re.findall(r"\d[\d,]*", seg)
    if not nums: continue
    usd = int(nums[0].replace(",", ""))
    threshold = 100000 if cat == "loudspeakers" else 50000
    if usd >= threshold and tier != "ultra":
        changed.append((path.split("/")[-1], cat, usd, tier))
        if apply:
            new = re.sub(r"^tier:.*$", "tier: \"ultra\"", text, count=1, flags=re.M) if re.search(r"^tier:", text, re.M) else text.replace("\ncategory:", "\ntier: \"ultra\"\ncategory:", 1)
            open(path, "w", encoding="utf-8").write(new)
    else:
        kept += 1
print("categories:", dict(cats))
print("changed:", len(changed))
for c in changed: print(" ", c)
print("non-USD or unparsed skipped:", len(skipped_nonusd))
print("unchanged:", kept)
