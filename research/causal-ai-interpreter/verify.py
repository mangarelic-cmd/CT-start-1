"""Quick deterministic recount of E18 reduced fixtures. Standard library only."""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def require(test, message):
    if not test:
        raise ValueError(message)

def e11():
    rows = read("e11.csv")
    require(len(rows) == 5, "round count")
    methods = ("raw", "high4", "high4_role_quotient")
    for r in rows:
        require(all(len(r[k]) == 60 and set(r[k]) <= {"0", "1"} for k in methods), "mask")
    def compare(key):
        c = Counter()
        net = []
        for r in rows:
            d = Counter(zip(r[key], r[methods[-1]]))
            c.update(d)
            net.append(d["0","1"] - d["1","0"])
        return dict(gains=c["0","1"], losses=c["1","0"],
                    shared_success=c["1","1"], shared_failure=c["0","0"], round_net=net)
    counts = {k:sum(r[k].count("1") for r in rows) for k in methods}
    require(list(counts.values()) == [198,201,224], "E11 counts")
    raw, high = compare("raw"), compare("high4")
    require((raw["gains"],raw["losses"],raw["shared_success"],raw["shared_failure"]) == (31,5,193,71), "E11 paired")
    require((high["gains"],high["losses"],high["shared_success"],high["shared_failure"]) == (30,7,194,69), "E11 high")
    return dict(correct=counts, total=300, raw_paired=raw, high_paired=high,
                relative_error_reduction=(224-198)/(300-198))

def m138():
    rows = read("m138.csv")
    require(len(rows)==18 and len({r["id"] for r in rows})==18, "M138 IDs")
    eligible = [r for r in rows if r["eligible"]=="1"]
    flips = {k:sum(int(r[k]) for r in eligible) for k in ("blind32","random","logit")}
    same = all(r["blind32"]==r["logit"] for r in eligible)
    better = sum(float(r["shift"]) > max(float(r[k]) for k in ("random_shift","noise_shift","inverse_shift")) for r in rows)
    positive = sum(float(r["shift"])>0 for r in rows)
    require(len(eligible)==17 and flips=={"blind32":5,"random":1,"logit":5} and same and better==positive==18, "M138 counts")
    return dict(eligible=17, reader_correct=sum(int(r["read_correct"]) for r in rows), flips=flips,
                same_flip_cases=same, positive_shifts=positive, above_all_three_controls=better)

def m149():
    rows = read("m149.csv")
    conds = ("zero","embedding_oracle","terminal_L7","span_L7","span32_L7","random32_L7")
    cases = sorted({r["case"] for r in rows})
    require(len(cases)==2 and len(rows)==8, "M149 size")
    def side(r,k):
        arg = int(r[k+"_argmax"])
        ids = [int(r["candidate0"]),int(r["candidate1"])]
        return ids.index(arg) if arg in ids else -1
    def margin(r,k):
        return float(r[k+"_margin"])
    totals={}
    oracle_error=[]
    for k in conds:
        flips=guards=joint=0
        for c in cases:
            rr=[r for r in rows if r["case"]==c]
            require({r["query"] for r in rr}=={"target0","target1","guard0","guard1"}, "queries")
            require(all(side(r,"zero")==int(r["truth"]) for r in rr), "baseline")
            t=[r for r in rr if r["query"].startswith("target")]
            g=[r for r in rr if r["query"].startswith("guard")]
            f=sum(side(r,k)==1-int(r["truth"]) for r in t)
            h=sum(side(r,k)==int(r["truth"]) for r in g)
            flips+=f; guards+=h; joint+=(f==2 and h==2)
            if k=="embedding_oracle":
                for r in rr:
                    donor=next(d for d in rows if d["case"]!=c and d["query"]==r["query"])
                    require(side(r,k)==side(donor,"zero"), "oracle argmax")
                    oracle_error.append(abs(margin(r,k)-margin(donor,"zero")))
        totals[k]=dict(target_flips=flips,guards=guards,joint=joint)
    expected=[(0,4,0),(4,4,2),(1,4,0),(3,4,1),(1,4,0),(0,4,0)]
    require([tuple(totals[k].values()) for k in conds]==expected and max(oracle_error)==0, "M149 results")
    return dict(evaluations=len(rows)*len(conds), totals=totals, max_oracle_margin_error=max(oracle_error))

if __name__ == "__main__":
    print(json.dumps({"scope":"recount of reduced archived data, not new inference",
                      "E11":e11(),"M138":m138(),"M149":m149()},indent=2))
