"""Agreement between annotators A and B on the GDPR transparency compliance labels (Section 5.7),
and the result per policy from the resolved ground truth."""
import csv, collections, os
here=os.path.dirname(os.path.abspath(__file__))
def load(fn):
    return {(r["policy_id"],r["item"]):r["label"] for r in csv.DictReader(open(os.path.join(here,fn),encoding="utf-8"))}
A,B=load("labels_annotator_A.csv"),load("labels_annotator_B.csv")
pairs=[]; dis=[]
for pid in sorted({k[0] for k in A} & {k[0] for k in B}):  # P11 (synthetic) was labeled by annotator A only
    wa,wb=A[(pid,"W")] or "in scope",B.get((pid,"W")) or "in scope"
    if wa!="in scope" or wb!="in scope":
        pairs.append((wa,wb))
        if wa!=wb: dis.append((pid,"W",wa,wb))
        if wa!="in scope" and wb!="in scope": continue
    for i in range(1,15):
        a,b=A[(pid,f"G{i}")].lower(),B.get((pid,f"G{i}"),"").lower()
        pairs.append((a,b))
        if a!=b: dis.append((pid,f"G{i}",a,b))
n=len(pairs); po=sum(x==y for x,y in pairs)/n
ca=collections.Counter(x for x,_ in pairs); cb=collections.Counter(y for _,y in pairs)
pe=sum(ca[l]*cb[l] for l in set(ca)|set(cb))/n**2
print(f"Labels compared: {n}  agreement: {po:.3f}  Cohen's kappa: {(po-pe)/(1-pe):.3f}")
for d in dis: print("  disagreement:",d)
G=load("ground_truth.csv")
band=lambda m:"High" if m<=1 else ("Moderate" if m<=4 else "Low")
print("\nResult per policy (resolved labels):")
for pid in sorted({k[0] for k in G}):
    if G[(pid,"W")]: print(f"  {pid}: out of scope ({G[(pid,'W')]})"); continue
    miss=[f"G{i}" for i in range(1,15) if G[(pid,f"G{i}")].lower()=="not met"]
    print(f"  {pid}: {len(miss)} missing -> {band(len(miss))} Compliance  {', '.join(miss)}")
