import csv,sys
# reviewers: D Duck.ai(OpenAI) M Copilot(OpenAI) O ChatGPT(OpenAI) G Gemini S DeepSeek X Grok P Perplexity C Claude(weak)
VOICE={"D":"OpenAI","M":"OpenAI","O":"OpenAI","G":"Gemini","S":"DeepSeek","X":"Grok","P":"Perplexity","C":"Claude"}
NAME={"D":"Duck.ai","M":"M365 Copilot","O":"ChatGPT","G":"Gemini","S":"DeepSeek","X":"Grok","P":"Perplexity","C":"Claude"}
P=[
("P01","first change / flaw","Quote-first provenance: every claim needs a verbatim quote and saved source span, checked by script, before it enters any count; replace summarizing fetch with saved full-text snapshots","DGSXPOM","covered (planned): THREAT-MODEL Misquotes; TODO follow-ups. Reviewers want it done first, before scaling or more reviews"),
("P02","flaw / alternative","Extraction was never validated: build a human-coded gold set (about 50 claims) and measure recall, quote accuracy and grouping agreement before scaling","DSMPOXGC","partly covered: THREAT-MODEL human spot checks. No gold set or error rate yet"),
("P03","misleading / alternative","Single-source is rarity, not useful originality: rename to 'single-source claims' and judge novelty and usefulness separately with a human rubric","DGSMPOXC","not covered: write-up still says 'originality candidates'"),
("P04","flaw / alternative","The 250-of-488 figure depends on clustering granularity and sample size: report it as a range across thresholds and two vendors, with a baseline","GMPCDX","not covered"),
("P05","flaw / alternative","Independence must be tested at extraction and clustering, not only at review: run both on at least two other model families and report divergence; role separation is not independence","SXPGMOD","partly covered: TODO Gap 2 re-run slice C on a non-Claude model"),
("P06","flaw / alternative","Hand-picked sources: publish and freeze a sampling protocol (population, inclusion rules, viewpoint assignment) before analysis","DXOSPG","covered (planned): THREAT-MODEL Curation capture; TODO selection rules"),
("P07","flaw / alternative","Prediction tracker lacks resolution rules: freeze original wording, set metric, threshold, deadline and resolution source in advance; split vague from falsifiable","DGSXPOMC","partly covered: TODO Gap 1 verifies outcomes; no pre-set criteria"),
("P08","misleading","'Fiction came first, uncredited' implies influence or priority without evidence; resemblance may be convergence","DGSMXPOC","not covered: report and Doc use 'mostly uncredited'"),
("P09","misleading","Shared premises and consensus may be read as truth or deep agreement, and may be artifacts of one model family's clustering","DGSMXPOC","partly covered: write-up frames them as findings to test"),
("P10","flaw","Fiction compared at uneven depth: classics read in full, modern works only through interviews and synopses; split or standardize","GXPS","covered as a known limit; remedy not applied"),
("P11","misleading","Transparency 'consensus' may be agreement on a word, or a selection or model artifact","SMXPC","not covered"),
("P12","missing risk","Unequal units: long texts, prolific authors and larger groups contribute more claims; needs weighting or sensitivity checks","DMPO","not covered"),
("P13","missing risk / misleading","The 14 propositions and the map are framing choices that can manufacture opposition, imply symmetry, or be taken as the whole debate","MSXPOD","not covered"),
("P14","missing risk","Corpus taken for the whole debate: absences in 41 texts read as absences in the literature","DXPC","partly covered: 'in this corpus' framing"),
("P15","missing risk","The codebook is a curation lever: who writes the five questions, role prompts, clustering threshold and critic labels; define a claim ontology and preregister the schema","COS","not covered"),
("P16","flaw","Slicing by camp with labels assigned before extraction builds the categories into the results; hide camp labels during extraction","GDC","not covered"),
("P17","missing risk","Scaling via author or publisher contributions brings self-selection and promotional bias; verification may not scale","GSPM","not covered"),
("P18","missing risk","Gaming: authors write for the metric (rhetorical novelty) or flood the corpus with distinct-looking claims","GO","partly covered: THREAT-MODEL Poisoned inputs, Gaming the tally"),
("P19","missing risk","The human collector is a single point of failure: publish raw reviews, mapping rules and a reason for every decision","SX","partly covered: GROUP_CROSS_CHECK asks for reasons"),
("P20","missing risk","Participant kit: dice-chosen variety can be mistaken for robustness; add a fixed core corpus and prompt arm as a control","DSPG","not covered (see contradiction C1)"),
("P21","missing risk","Errors nobody disputes survive and spread: one extraction error becomes a cluster, a disagreement and a headline","MS","not covered"),
("P22","missing risk","Reputational harm to named people; give authors a right of reply before publication","PCO","not covered"),
("P23","missing risk","Authors' views change over 2023 to 2026; older claims shown as current positions","OC","not covered"),
("P24","missing risk","Research papers and commentary are different evidence tiers; the checker can look more conclusive than it is","DG","partly covered: research shown as its own stream"),
("P25","missing risk","Pre-training contamination: models backfill claims from memory of famous authors, especially from partial texts","G","not covered"),
("P26","missing risk","Prompt and role leakage between sequential workers","X","not covered"),
("P27","missing risk","Model-version instability undermines reproducibility of clusters and counts","P","not covered"),
("P28","missing risk","Dependence between sources: authors borrow from each other or react to the same events, inflating apparent consensus","D","not covered"),
("P29","missing risk","An accurate quote can still mislead without its surrounding context or hypothetical framing","O","not covered"),
("P30","alternative","Adversarial review of headline findings: try to falsify each against primary sources","M","not covered"),
("P31","missing risk","Copyright and licensing workflow for book-scale full text is unclear","G","partly covered: THREAT-MODEL Copyright"),
("P32","missing risk","Conflict of interest: Brin proposed the project, is a commentator, and has a novel in the fiction stream; 'fiction came first' flatters him","C","not covered"),
("P33","missing risk","Safety-tuned models may soften positions they are tuned against, distorting some camps more than others","C","not covered"),
("P34","missing risk","Translation and English-only reading misattribute non-US voices","C","not covered"),
("P35","flaw","Short public texts rarely carry sustained cross-criticism, so question 4 results may not transfer to books","C","not covered"),
("P36","missing risk","Free-tier truncation mis-tallied as criticism or agreement; reviewer correlation through shared training data","XGOPD","covered: THREAT-MODEL Silent partial reviews, Correlated reviewers"),
]
def voices(r):
    v=sorted({VOICE[c] for c in r if c!="C"})
    return v
rows=[]
for pid,head,label,rev,cov in P:
    v=voices(rev); n=len(v); claude="C" in rev
    if n>=2: pile="several"
    elif n==1: pile="one"
    else: pile="one (Claude only)"
    if cov.startswith("covered"): pile+=" / covered"
    rows.append((pid,head,label,rev,v,n,claude,pile,cov))
w=csv.writer(open(sys.argv[1],"w",newline=""))
w.writerow(["point_id","heading","point","reviewers","independent_voices","voice_count","claude_also","pile","covered_where","decision(adopt/adapt/reject/later)","reason"])
for pid,head,label,rev,v,n,cl,pile,cov in rows:
    w.writerow([pid,head,label,"; ".join(NAME[c] for c in rev),"; ".join(v),n,"yes" if cl else "no",pile,cov,"",""])
md=["| # | Point | Raised by | Voices | Pile | Already covered? |","|---|---|---|---|---|---|"]
for pid,head,label,rev,v,n,cl,pile,cov in rows:
    md.append(f"| {pid} | {label} | {', '.join(NAME[c] for c in rev)} | {n}{' + Claude' if cl else ''} | {pile.split(' / ')[0]} | {cov} |")
open(sys.argv[2],"w").write("\n".join(md)+"\n")
for r in rows: print(r[0],r[5],r[7])
