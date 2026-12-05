#!/usr/bin/env python3
"""KSR-52 offline verifier. Imports no CAIN code."""
from __future__ import annotations
import hashlib, json, math, statistics
from pathlib import Path
ART = Path(__file__).resolve().parent
def sha(b): return hashlib.sha256(b).hexdigest()
def merkle(files):
    layer=[hashlib.sha256(b"\x00"+f"{k}:{v}".encode()).digest() for k,v in sorted(files.items())]
    while len(layer)>1:
        layer=[hashlib.sha256(b"\x01"+layer[i]+(layer[i+1] if i+1<len(layer) else b"")).digest() for i in range(0,len(layer),2)]
    return layer[0].hex()
def main():
    checks=[]
    def ok(n,c,d=""): checks.append((n,bool(c),d))
    man=json.loads((ART/"KSR52_MANIFEST.json").read_text())
    bad=[n for n,h in man["files"].items() if not (ART/n).exists() or sha((ART/n).read_bytes())!=h]
    ok("manifest hashes",not bad,str(bad)); ok("merkle root",merkle(man["files"])==man["merkle_root"])
    d=json.loads((ART/"KSR52_CORPUS_SYNTHESIS.json").read_text())
    rep=json.loads((ART/"KSR52_MISSION_REPORT.json").read_text())
    gates={g["gate"]:g["status"] for g in json.loads((ART/"KSR52_GATES.json").read_text())["gates"]}
    a=[r["chain"] for r in d["runs"]]; b=[r["fixed"] for r in d["runs"]]
    diffs=[x-y for x,y in zip(a,b)]; n=len(diffs); m=statistics.mean(diffs)
    sd=statistics.stdev(diffs); se=sd/math.sqrt(n); tc=2.093
    ok("n seeds",n==20,str(n))
    ok("mean matches",abs(m-d["contrast"]["mean_diff"])<1e-6)
    ok("MDE <= SESOI",d["contrast"]["mde80"]<=0.05,str(d["contrast"]["mde80"]))
    ok("effect >= SESOI",m>=0.05,str(m))
    ok("status confirmed",d["contrast"]["status"]=="CONFIRMED")
    ok("all seeds win",all(x>y for x,y in zip(a,b)),str(sum(1 for x,y in zip(a,b) if x>y)))
    ok("G2 PASS",gates["G2_TRANSFER_BEATS_FIXED"]=="PASS")
    ok("G3 PASS",gates["G3_GENERALIZATION"]=="PASS")
    ok("G4 blocked",gates["G4_INDEPENDENT_REPRODUCTION"]=="BLOCKED")
    ok("no Level E claim","LEVEL E: NOT ESTABLISHED" in (ART/"KSR52_FINAL_REPORT.md").read_text())
    ok("external none",rep["external_reproduction"]=="NONE")
    runs=json.loads(json.dumps(d["runs"])); runs[0]["chain"]+=1.0
    ok("tamper changes mean",abs(statistics.mean(r["chain"] for r in runs)-d["means"]["chain"])>1e-6)
    passed=sum(1 for _,c,_ in checks if c)
    for n,c,det in checks: print(("PASS " if c else "FAIL ")+n+("  "+det if det and not c else ""))
    print(f"KSR-52 offline verification: {passed}/{len(checks)} checks passed")
    return 0 if passed==len(checks) else 1
if __name__=="__main__": raise SystemExit(main())
