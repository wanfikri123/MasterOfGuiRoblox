#!/usr/bin/env python3
"""Fail-closed validator for evidence-backed Roblox GUI review reports."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path, PurePosixPath

PERSONAS={"ux":("E3",),"layout":("E2",),"motion":("E3",),"engineering":("E1","TEST"),"anti_slop":("E2",)}
SCORES={"Visual identity and consistency":8,"Composition and hierarchy":10,"Typography and content":7,"Colour, contrast and iconography":7,"Responsive/device behaviour":9,"Functional interaction and states":12,"Navigation, focus and input":8,"Accessibility and localisation":8,"Motion and feedback":6,"Asset quality and provenance":5,"Code integrity and reliability":8,"Runtime performance":5,"Security and data integrity":7}
GATES={"G01-player-outcome","G02-functional-truth","G03-regression","G04-luau-lifecycle","G05-server-authority","G06-layout-safe-area","G07-device-input","G08-accessibility","G09-asset-provenance","G10-runtime-performance","G11-safe-mutation","G12-game-identity"}
VERDICTS={"PASS","FAIL","NOT_VERIFIED"}
GATE_REQUIREMENTS={
 "G01-player-outcome":(("E3",),()),
 "G02-functional-truth":(("E3",),()),
 "G03-regression":(("E2","E3"),()),
 "G04-luau-lifecycle":(("E1",),("test","compiler","playtest","automated-test")),
 "G05-server-authority":(("E1",),("test","playtest","automated-test")),
 "G06-layout-safe-area":(("E2",),()),
 "G07-device-input":(("E4",),()),
 "G08-accessibility":(("E2",),()),
 "G09-asset-provenance":(("E1",),()),
 "G10-runtime-performance":(("E3",),("test","compiler","playtest","automated-test")),
 "G11-safe-mutation":(("E1",),()),
 "G12-game-identity":(("E2",),()),
}

def validate_report(report,evidence_root:Path):
 errors=[]
 def err(s): errors.append(s)
 if not isinstance(report,dict): return ["Report root must be a JSON object."]
 if report.get("schemaVersion")!=1: err("schemaVersion must equal 1.")
 if not str(report.get("reviewId","")).strip(): err("reviewId is required.")
 if not isinstance(report.get("target"),dict): err("target metadata is required.")
 evidence=report.get("evidence")
 if not isinstance(evidence,list) or not evidence: err("Evidence manifest must be non-empty."); evidence=[]
 by_id={}
 for i,item in enumerate(evidence):
  if not isinstance(item,dict): err(f"evidence[{i}] must be an object."); continue
  eid=item.get("id")
  if not isinstance(eid,str) or not eid.strip() or eid in by_id: err(f"evidence[{i}] has missing/duplicate id."); continue
  by_id[eid]=item
  if item.get("level") not in {"E1","E2","E3","E4"}: err(f"{eid}: level must be E1-E4.")
  for f in ("kind","captureTool","captureId","observedAt"):
   if not str(item.get(f,"")).strip(): err(f"{eid}: {f} is required.")
  raw=item.get("artifact",""); p=PurePosixPath(raw) if isinstance(raw,str) else PurePosixPath("")
  if not raw or p.is_absolute() or "\\" in raw or any(x in {".",".."} for x in p.parts): err(f"{eid}: unsafe artifact path."); continue
  artifact=(evidence_root/Path(*p.parts)).resolve()
  try: artifact.relative_to(evidence_root.resolve())
  except ValueError: err(f"{eid}: artifact escapes evidence root."); continue
  if not artifact.is_file(): err(f"{eid}: artifact does not exist."); continue
  digest=item.get("sha256","")
  if not isinstance(digest,str) or not re.fullmatch(r"[0-9a-f]{64}",digest): err(f"{eid}: invalid SHA-256."); continue
  if hashlib.sha256(artifact.read_bytes()).hexdigest()!=digest: err(f"{eid}: SHA-256 mismatch.")
  if item.get("level") in {"E2","E3","E4"}:
   for f in ("placeId","universeId","buildId"):
    if not str(item.get(f,"")).strip(): err(f"{eid}: {f} required for runtime evidence.")
  if item.get("level")=="E2":
   for f in ("viewport","orientation","uiScale","state"):
    if not str(item.get(f,"")).strip(): err(f"{eid}: {f} required for render evidence.")
 def refs(owner,ids):
  found=[]
  if not isinstance(ids,list) or not ids: err(f"{owner}: evidenceIds must be non-empty."); return found
  for eid in ids:
   if eid not in by_id: err(f"{owner}: unknown evidence id {eid!r}.")
   else: found.append(by_id[eid])
  return found
 mode=report.get("reviewMode")
 if mode not in {"independent-subagents","sequential-not-independent"}: err("reviewMode must state reviewer isolation.")
 reviewers=report.get("reviewers")
 if not isinstance(reviewers,list): err("reviewers must be an array."); reviewers=[]
 rmap={}; reviewer_findings=[]
 for r in reviewers:
  if not isinstance(r,dict): err("Reviewer must be an object."); continue
  who=r.get("persona")
  if who not in PERSONAS or who in rmap: err(f"Unknown/duplicate reviewer persona: {who!r}."); continue
  rmap[who]=r
  for f in ("reviewerId","sessionRef"):
   if not str(r.get(f,"")).strip(): err(f"{who}: {f} required; never invent it.")
  if r.get("verdict") not in VERDICTS: err(f"{who}: invalid verdict.")
  ev=refs(f"reviewer {who}",r.get("evidenceIds")); levels={x.get("level") for x in ev}; kinds={str(x.get("kind","")).lower() for x in ev}
  if r.get("verdict")=="PASS":
   for req in PERSONAS[who]:
    if req=="TEST" and not kinds.intersection({"test","compiler","playtest","automated-test"}): err(f"{who}: PASS requires executed test/compiler evidence.")
    elif req!="TEST" and req not in levels: err(f"{who}: PASS requires {req} evidence.")
  findings=r.get("findings",[])
  if not isinstance(findings,list): err(f"{who}: findings must be an array."); continue
  reviewer_findings.extend(findings)
  for f in findings:
   if not isinstance(f,dict): err(f"{who}: finding must be an object."); continue
   if f.get("severity") not in {"P0","P1","P2","P3"}: err(f"{who}: invalid finding severity.")
   if f.get("status") not in {"confirmed","hypothesis","not-reproduced"}: err(f"{who}: status must distinguish fact/hypothesis.")
   refs(f"finding {f.get('id','?')}",f.get("evidenceIds"))
   for k in ("id","path","impact","remediation","retest"):
    if not str(f.get(k,"")).strip(): err(f"{who}: finding missing {k}.")
 if set(rmap)!=set(PERSONAS): err("Exactly five reviewer perspectives required; missing: "+", ".join(sorted(set(PERSONAS)-set(rmap))))
 if mode=="independent-subagents" and len(rmap)==5:
  if len({r.get("reviewerId") for r in rmap.values()})!=5 or len({r.get("sessionRef") for r in rmap.values()})!=5: err("Independent review requires five distinct reviewer IDs and session references.")
 if mode=="sequential-not-independent" and report.get("overallVerdict")=="PASS": err("Sequential review cannot produce overall PASS.")
 gates=report.get("hardGates")
 if not isinstance(gates,list) or not gates: err("All 12 hard gates are required."); gates=[]
 gate_ids=set(); gate_states=[]
 for g in gates:
  if not isinstance(g,dict) or g.get("status") not in VERDICTS: err("Each hard gate needs a valid status."); continue
  gid=g.get("id")
  if not isinstance(gid,str) or gid in gate_ids: err(f"Duplicate/missing gate id: {gid!r}.")
  else: gate_ids.add(gid)
  gate_states.append(g["status"])
  if g["status"]=="PASS":
   gate_ev=refs(f"gate {gid}",g.get("evidenceIds"))
   required_levels,required_kinds=GATE_REQUIREMENTS.get(gid,((),()))
   levels={x.get("level") for x in gate_ev}; kinds={str(x.get("kind","")).lower() for x in gate_ev}
   for level in required_levels:
    if level not in levels: err(f"{gid}: PASS requires {level} evidence.")
   if required_kinds and not kinds.intersection(required_kinds): err(f"{gid}: PASS requires executed test/profiler evidence.")
 if gate_ids!=GATES: err("Hard-gate set must contain exactly the 12 canonical gate IDs.")
 if isinstance(report.get("target"),dict) and report["target"].get("existingUi") is True and not any(x.get("level")=="E2" and x.get("baseline") is True for x in by_id.values()): err("Existing UI review requires matched E2 baseline evidence.")
 findings=report.get("findings",[])
 if not isinstance(findings,list): err("Top-level findings must be an array."); findings=[]
 for f in findings:
  if not isinstance(f,dict): err("Top-level finding must be an object."); continue
  if f.get("severity") not in {"P0","P1","P2","P3"}: err("Top-level finding has invalid severity.")
  refs(f"finding {f.get('id','?')}",f.get("evidenceIds"))
 scores=report.get("scores",[])
 if not isinstance(scores,list): err("scores must be an array."); scores=[]
 earned_total=possible_total=0; categories=set()
 for row in scores:
  if not isinstance(row,dict): err("Score row must be an object."); continue
  cat=row.get("category")
  if cat not in SCORES or cat in categories: err(f"Unknown/duplicate score category: {cat!r}."); continue
  categories.add(cat); earned=row.get("earned"); possible=row.get("possible")
  if not isinstance(earned,int) or not isinstance(possible,int) or possible!=SCORES[cat] or not 0<=earned<=possible: err(f"{cat}: invalid score bounds."); continue
  if not str(row.get("rationale","")).strip(): err(f"{cat}: score rationale required.")
  refs(f"score {cat}",row.get("evidenceIds")); earned_total+=earned; possible_total+=possible
 summary=report.get("score")
 if not isinstance(summary,dict) or summary.get("earned")!=earned_total or summary.get("assessedPossible")!=possible_total: err("Score summary must exactly equal score-row arithmetic.")
 verdict=report.get("overallVerdict")
 if verdict not in VERDICTS: err("overallVerdict must be PASS, FAIL or NOT_VERIFIED.")
 else:
  p01=any(isinstance(f,dict) and f.get("severity") in {"P0","P1"} for f in list(findings)+reviewer_findings); rv=[r.get("verdict") for r in rmap.values()]
  if verdict=="PASS":
   if p01 or any(x!="PASS" for x in rv) or any(x!="PASS" for x in gate_states): err("Overall PASS conflicts with findings, reviewer verdicts or hard gates.")
   if mode!="independent-subagents" or len(rmap)!=5: err("PASS requires five independent reviewers.")
  if verdict=="FAIL" and not (p01 or "FAIL" in rv or "FAIL" in gate_states): err("FAIL requires P0/P1, reviewer FAIL or hard-gate FAIL.")
 return errors

def main():
 parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("report",type=Path); parser.add_argument("--evidence-root",type=Path,required=True); args=parser.parse_args()
 try: report=json.loads(args.report.read_text(encoding="utf-8"))
 except Exception as exc: print(f"ERROR: cannot read report JSON: {exc}",file=sys.stderr); return 2
 errors=validate_report(report,args.evidence_root)
 if errors:
  for e in errors: print("ERROR: "+e)
  return 1
 print("OK: evidence references, hashes, reviewer slots, 12 hard gates, verdict and score arithmetic are structurally valid.")
 print("NOTE: this does not authenticate capture provenance or prove reviewer isolation.")
 return 0
if __name__=="__main__": raise SystemExit(main())
