#!/usr/bin/env bash
# Rebuild every paper after a template change (4 at a time) and report any page range that moved
# or any gap/overlap between papers. papers/_* are samples and are not part of the issue.
set -euo pipefail
cd "$(dirname "$0")"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
ls -d papers/[!_]*/ 2>/dev/null | xargs -r -P4 -I{} sh -c 'n=$(basename {}); ./make_article.sh {} >"$0/$n" 2>"$0/$n.err" || echo "$n: BUILD FAILED" >"$0/$n"' "$T"
python3 - "$T" <<'P'
import json,re,sys,pathlib
t=pathlib.Path(sys.argv[1]); f=pathlib.Path("page_ranges.json"); old=json.loads(f.read_text()) if f.exists() else {}
new,bad={},0; prev=None; rows=["| Paper | Pages | Range |","|---|---|---|"]; res=[]
for p in t.iterdir():
    if p.suffix==".err": continue
    m=re.search(r"(\d+) pages, pp\. (\d+)–(\d+)",p.read_text())
    if not m: print(p.name,"BUILD FAILED\n",(t/(p.name+".err")).read_text()); bad=1; continue
    res.append((int(m[2]),int(m[3]),int(m[1]),p.name))
for a,b,n,name in sorted(res):
    new[name]=[a,b]; rows.append(f"| {name} | {n} | {a}–{b} |")
    if name in old and old[name]!=[a,b]: print(f"MOVED: {name} {old[name][0]}–{old[name][1]} -> {a}–{b}"); bad=1
    want=1 if prev is None else prev+1
    if a!=want: print(f"PAGE ORDER: {name} starts on {a}, expected {want}"); bad=1
    prev=b
if not bad or not old: f.write_text(json.dumps(new,indent=1,ensure_ascii=False))
r=pathlib.Path("README.md"); s=r.read_text(); body="\n".join(rows) if res else "_No papers yet._"
r.write_text(re.sub(r"(<!-- ranges -->\n).*?(\n<!-- /ranges -->)",lambda m:m[1]+body+m[2],s,flags=re.S))
print("\n".join(rows) if res else "No papers yet."); print("CHECK THE LINES ABOVE" if bad else "All page ranges unchanged and continuous."); sys.exit(bad)
P
