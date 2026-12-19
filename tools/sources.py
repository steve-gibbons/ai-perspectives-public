import json,sys,csv
base=sys.argv[1]
G={"A":"Lab leaders and accelerationists","B":"Safety and existential-risk voices","C":"Skeptics and 'normal technology'","D":"Economics, labor and US policy","E":"Non-US, pluralist, religious, and Brin","F":"Research papers"}
rows=[]
for L in "ABCDEF":
    for s in json.load(open(f"{base}/extractions/{L}.json")):
        rows.append((L,s))
with open(f"{base}/sources.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["id","group","author","title","date","type","url","viewpoint","why_picked","text_status","claims"])
    for L,s in rows: w.writerow([s["id"],G[L],s["author"],s["title"],s["date"],s.get("type",""),s["url"],s.get("viewpoint",""),s.get("why_picked",""),s.get("text_status",""),len(s["claims"])])
with open(f"{base}/sources.md","w") as f:
    f.write("# Sources\n\n41 public sources: 31 commentators in groups A to E, plus 10 research papers in group F. Each was read from the public link shown on 2026-12-19. 'Text read' says whether the whole text was read; see sources.csv for full notes and the reason each was picked.\n")
    cur=None
    for L,s in rows:
        if L!=cur:
            f.write(f"\n## {L}. {G[L]}\n\n| id | author | title | date | text read |\n|---|---|---|---|---|\n"); cur=L
        st=s.get("text_status","").split(" ")[0].split(":")[0].split("(")[0].strip(";,")
        f.write(f"| {s['id']} | {s['author'][:70]} | [{s['title'][:80]}]({s['url']}) | {s['date']} | {st} |\n")
print(len(rows))
