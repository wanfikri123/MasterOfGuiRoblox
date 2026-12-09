#!/usr/bin/env python3
"""Validate QA judgement structure and referenced artifact integrity; not truth."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path
PERSONAS={"ux":"UX / Cognitive Load / Multi-Input Ergonomics","layout":"Roblox Layout / Safe Area / Device Resilience","motion":"2D Motion / Tactile Feedback / Interruption Safety","engineering":"Luau Architecture / Performance / Server Authority","integrity":"Anti-Slop / Regression / Evidence Integrity"}
CATS={"Visual identity and consistency":8,"Composition and hierarchy":10,"Typography and content":7,"Colour, contrast and iconography":7,"Responsive/device behaviour":9,"Functional interaction and states":12,"Navigation, focus and input":8,"Accessibility and localisation":8,"Motion and feedback":6,"Asset quality and provenance":5,"Code integrity and reliability":8,"Runtime performance":5,"Security and data integrity":7}
def validate(r,root):
 e=[]
 def check(ok,msg):
  if not ok:e.append(msg)
 if not isinstance(r,dict):return ["Report root must be an object"]
 for k in ("schema_version","candidate","review_execution","evidence","judges","overall_verdict"):check(k in r,f"Missing {k}")
 check(r.get("schema_version")==1,"schema_version must equal 1")
 c=r.get("candidate",{});check(isinstance(c,dict) and c.get("revision") and c.get("gui_path"),"candidate revision and gui_path required")
 x=r.get("review_execution",{});check(isinstance(x,dict),"review_execution must be object")
 if isinstance(x,dict):
  mode=x.get("mode"); sessions=x.get("session_ids",[])
  check(mode in {"ISOLATED_SUBAGENTS","SEQUENTIAL_NOT_INDEPENDENT"},"Explicit review execution mode required")
  if mode=="ISOLATED_SUBAGENTS":check(isinstance(sessions,list) and len(sessions)==5 and len(set(sessions))==5 and all(isinstance(s,str) and s.strip() for s in sessions),"Isolation requires five distinct host-issued session IDs")
  elif mode=="SEQUENTIAL_NOT_INDEPENDENT":check(sessions==[],"Sequential review cannot claim isolated session IDs")
 ev=r.get("evidence",[]);check(isinstance(ev,list),"evidence must be array"); ids=set(); levels=set()
 if isinstance(ev,list):
  for a in ev:
   if not isinstance(a,dict):e.append("Evidence item must be object");continue
   i,p,l,h=(a.get(k) for k in ("id","path","level","sha256"))
   check(isinstance(i,str) and bool(i.strip()),"Evidence id required")
   if not isinstance(i,str):continue
   check(i not in ids,f"Duplicate evidence id: {i}");ids.add(i);levels.add(l)
   check(l in {"E1","E2","E3","E4","A0","A1"},f"{i}: invalid level")
   check(isinstance(p,str) and bool(p),f"{i}: path required")
   check(isinstance(h,str) and re.fullmatch(r"[0-9a-f]{64}",h) is not None,f"{i}: invalid SHA-256")
   if isinstance(p,str) and p:
    f=(root/p).resolve()
    try:f.relative_to(root.resolve())
    except ValueError:e.append(f"{i}: path escapes evidence root");continue
    check(f.is_file(),f"{i}: missing artifact {p}")
    if f.is_file() and isinstance(h,str) and re.fullmatch(r"[0-9a-f]{64}",h):check(hashlib.sha256(f.read_bytes()).hexdigest()==h,f"{i}: SHA-256 mismatch")
    if l=="E2":check(f.suffix.lower() in {".png",".jpg",".jpeg",".webp"},f"{i}: E2 must be image")
 judges=r.get("judges",[]);check(isinstance(judges,list) and len(judges)==5,"Exactly five judges required")
 seen=set(); blocker=failed=unverified=False
 if isinstance(judges,list):
  for j in judges:
   if not isinstance(j,dict):e.append("Judge must be object");continue
   i=j.get("id");check(i in PERSONAS,f"Unknown judge: {i}")
   if i not in PERSONAS:continue
   check(i not in seen,f"Duplicate judge: {i}");seen.add(i);check(j.get("persona")==PERSONAS[i],f"{i}: persona mismatch")
   refs=j.get("evidence_ids",[]);check(isinstance(refs,list) and bool(refs),f"{i}: evidence IDs required")
   if isinstance(refs,list):
    for q in refs:check(q in ids,f"{i}: unknown evidence {q}")
   gate=j.get("gate");check(gate in {"PASS","FAIL","NOT_VERIFIED"},f"{i}: invalid gate");failed|=gate=="FAIL";unverified|=gate=="NOT_VERIFIED"
   findings=j.get("findings",[]);check(isinstance(findings,list),f"{i}: findings must be array"); fids=set()
   if isinstance(findings,list):
    for d in findings:
     if not isinstance(d,dict):e.append(f"{i}: finding must be object");continue
     fid=d.get("id");sev=d.get("severity")
     check(isinstance(fid,str) and re.fullmatch(r"[A-Z]+-\\d{3,}",fid) is not None,f"{i}: stable finding ID required")
     if isinstance(fid,str):check(fid not in fids,f"{i}: duplicate finding {fid}");fids.add(fid)
     check(sev in {"P0","P1","P2","P3"},f"{i}: invalid severity")
     check(all(d.get(k) for k in ("location","impact","fact_or_hypothesis","evidence_ids")),f"{i}: finding missing location/impact/fact/evidence")
     if sev in {"P0","P1"}:blocker=True;check(gate=="FAIL",f"{i}: P0/P1 forces FAIL")
   rem=j.get("remediation");check(isinstance(rem,dict) and all(rem.get(k) for k in ("owner","patch","retest")),f"{i}: remediation owner/patch/retest required")
   s=j.get("score");check(isinstance(s,dict),f"{i}: score object required after gate")
   if isinstance(s,dict):
    rows=s.get("categories",[]);check(isinstance(rows,list),f"{i}: score categories must be array")
    if isinstance(rows,list):
     for row in rows:
      if not isinstance(row,dict):e.append(f"{i}: category score must be object");continue
      n,a,b=row.get("name"),row.get("earned"),row.get("possible")
      check(n in CATS,f"{i}: non-canonical category {n}")
      if n in CATS:check(b==CATS[n],f"{i}: wrong possible points for {n}")
      check(isinstance(a,int) and isinstance(b,int) and 0<=a<=b,f"{i}: invalid points for {n}")
     check(s.get("earned")==sum(z.get("earned",0) for z in rows if isinstance(z,dict)),f"{i}: earned sum mismatch")
     check(s.get("possible")==sum(z.get("possible",0) for z in rows if isinstance(z,dict)),f"{i}: possible sum mismatch")
 check(seen==set(PERSONAS),f"Missing judges: {sorted(set(PERSONAS)-seen)}")
 if r.get("requires_visual_acceptance",True):check("E2" in levels,"Visual acceptance requires E2 render")
 if r.get("requires_functional_acceptance",True):check("E3" in levels,"Functional acceptance requires E3 execution")
 v=r.get("overall_verdict");check(v in {"BLOCK","REVISE","PASS","NOT_VERIFIED"},"Invalid overall verdict")
 if blocker or failed:check(v=="BLOCK","P0/P1 or failed gate requires BLOCK")
 elif unverified or (r.get("requires_visual_acceptance",True) and "E2" not in levels) or (r.get("requires_functional_acceptance",True) and "E3" not in levels):check(v=="NOT_VERIFIED","Missing essential evidence requires NOT_VERIFIED")
 elif v=="PASS":
  check(all(j.get("gate")=="PASS" for j in judges if isinstance(j,dict)),"PASS requires five PASS gates")
  check(bool(r.get("rollback_verified")) or not r.get("existing_ui_change",True),"Existing UI PASS requires verified rollback")
 return e
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("report",type=Path);p.add_argument("--evidence-root",type=Path,required=True);a=p.parse_args()
 try:r=json.loads(a.report.read_text(encoding="utf-8"))
 except Exception as ex:print(f"FAIL: cannot read JSON: {ex}");return 2
 errors=validate(r,a.evidence_root)
 if errors:
  for x in errors:print("FAIL:",x)
  print(f"NOT ACCEPTED: {len(errors)} validation error(s)");return 1
 print("STRUCTURE/INTEGRITY PASS: personas, evidence hashes, score arithmetic and verdict consistency checked.")
 print("LIMITATION: this does not prove truthful observations or genuine reviewer independence.")
 return 0
if __name__=="__main__":sys.exit(main())
