import hashlib, tempfile, unittest
from pathlib import Path
from scripts.validate_review_report import validate_report, SCORES, GATES

class ReviewReportTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
  for n,b in (("render.png",b"render"),("source.txt",b"source"),("journey.log",b"interaction"),("device.log",b"device-emulator")): (self.root/n).write_bytes(b)
  def ev(i,l,k,f):
   p=self.root/f
   return {"id":i,"level":l,"kind":k,"artifact":f,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"captureTool":"fixture","captureId":"cap-"+i,"observedAt":"2026-12-09T12:00:00Z",**({"placeId":"1","universeId":"2","buildId":"abc"} if l in {"E2","E3","E4"} else {}),**({"viewport":"1920x1080","orientation":"landscape","uiScale":"1","state":"idle"} if l=="E2" else {})}
  self.ev=[ev("SRC","E1","source","source.txt"),ev("REN","E2","render","render.png"),ev("INT","E3","interaction","journey.log"),ev("TST","E1","test","source.txt"),ev("DEV","E4","device","device.log")]
  self.report={"schemaVersion":1,"reviewId":"test-1","target":{"placeId":"1","universeId":"2","buildId":"abc"},"reviewMode":"independent-subagents","evidence":self.ev,"reviewers":[
   {"persona":"ux","reviewerId":"r1","sessionRef":"s1","verdict":"PASS","evidenceIds":["INT"],"findings":[]},
   {"persona":"layout","reviewerId":"r2","sessionRef":"s2","verdict":"PASS","evidenceIds":["REN"],"findings":[]},
   {"persona":"motion","reviewerId":"r3","sessionRef":"s3","verdict":"PASS","evidenceIds":["INT"],"findings":[]},
   {"persona":"engineering","reviewerId":"r4","sessionRef":"s4","verdict":"PASS","evidenceIds":["SRC","TST"],"findings":[]},
   {"persona":"anti_slop","reviewerId":"r5","sessionRef":"s5","verdict":"PASS","evidenceIds":["REN"],"findings":[]}],
   "hardGates":[{"id":g,"status":"PASS","evidenceIds":refs} for g,refs in {
    "G01-player-outcome":["INT"],"G02-functional-truth":["INT"],"G03-regression":["REN","INT"],
    "G04-luau-lifecycle":["SRC","TST"],"G05-server-authority":["SRC","TST"],"G06-layout-safe-area":["REN"],
    "G07-device-input":["DEV"],"G08-accessibility":["REN"],"G09-asset-provenance":["SRC"],
    "G10-runtime-performance":["INT","TST"],"G11-safe-mutation":["SRC"],"G12-game-identity":["REN"]
   }.items()],
   "findings":[],"scores":[{"category":"Visual identity and consistency","earned":7,"possible":SCORES["Visual identity and consistency"],"evidenceIds":["REN"],"rationale":"Observed render supports the game-specific identity."}],
   "score":{"earned":7,"assessedPossible":8},"overallVerdict":"PASS"}
 def tearDown(self): self.tmp.cleanup()
 def test_valid_report(self): self.assertEqual(validate_report(self.report,self.root),[])
 def test_missing_artifact(self):
  self.report["evidence"][1]["artifact"]="fake.png"; self.assertTrue(any("does not exist" in x for x in validate_report(self.report,self.root)))
 def test_hash_tampering(self):
  self.report["evidence"][1]["sha256"]="0"*64; self.assertTrue(any("SHA-256 mismatch" in x for x in validate_report(self.report,self.root)))
 def test_fake_evidence_reference(self):
  self.report["reviewers"][0]["evidenceIds"]=["MADE-UP"]; self.assertTrue(any("unknown evidence id" in x for x in validate_report(self.report,self.root)))
 def test_sequential_cannot_pass(self):
  self.report["reviewMode"]="sequential-not-independent"; self.assertTrue(any("cannot produce overall PASS" in x for x in validate_report(self.report,self.root)))
 def test_duplicate_reviewer_identity(self):
  self.report["reviewers"][1]["reviewerId"]="r1"; self.assertTrue(any("distinct reviewer IDs" in x for x in validate_report(self.report,self.root)))
 def test_layout_pass_requires_render(self):
  self.report["reviewers"][1]["evidenceIds"]=["SRC"]; self.assertTrue(any("requires E2" in x for x in validate_report(self.report,self.root)))
 def test_score_requires_evidence(self):
  self.report["scores"][0]["evidenceIds"]=[]; self.assertTrue(any("evidenceIds must be non-empty" in x for x in validate_report(self.report,self.root)))
 def test_score_overflow(self):
  self.report["scores"][0]["earned"]=99; self.report["score"]["earned"]=99; self.assertTrue(any("invalid score bounds" in x for x in validate_report(self.report,self.root)))
 def test_p1_blocks_pass(self):
  self.report["findings"]=[{"id":"F1","severity":"P1","evidenceIds":["REN"]}]; self.assertTrue(any("Overall PASS conflicts" in x for x in validate_report(self.report,self.root)))
 def test_missing_hard_gate(self):
  self.report["hardGates"].pop(); self.assertTrue(any("exactly the 12" in x for x in validate_report(self.report,self.root)))
 def test_gate_requires_domain_evidence(self):
  gate=next(g for g in self.report["hardGates"] if g["id"]=="G01-player-outcome")
  gate["evidenceIds"]=["REN"]
  self.assertTrue(any("G01-player-outcome: PASS requires E3" in x for x in validate_report(self.report,self.root)))
 def test_reviewer_p1_cannot_be_hidden(self):
  self.report["reviewers"][0]["findings"]=[{"id":"UX-P1","severity":"P1","status":"confirmed","evidenceIds":["INT"],"path":"PlayerGui/HUD","impact":"Primary action blocked","remediation":"Repair input route","retest":"Replay primary flow"}]
  self.assertTrue(any("Overall PASS conflicts" in x for x in validate_report(self.report,self.root)))
if __name__=="__main__": unittest.main()
