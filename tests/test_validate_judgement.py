import hashlib,tempfile,unittest
from pathlib import Path
from scripts.validate_judgement import PERSONAS,validate
class Tests(unittest.TestCase):
 def report(self,r):
  (r/"screen.png").write_bytes(b"render");(r/"run.log").write_text("journey executed")
  ev=[{"id":"render","path":"screen.png","level":"E2","sha256":hashlib.sha256((r/"screen.png").read_bytes()).hexdigest()},{"id":"run","path":"run.log","level":"E3","sha256":hashlib.sha256((r/"run.log").read_bytes()).hexdigest()}]
  js=[{"id":k,"persona":v,"evidence_ids":["render","run"],"findings":[],"gate":"PASS","remediation":{"owner":"none","patch":"none","retest":"run.log"},"score":{"categories":[],"earned":0,"possible":0}} for k,v in PERSONAS.items()]
  return {"schema_version":1,"candidate":{"revision":"abc","gui_path":"StarterGui.Menu"},"review_execution":{"mode":"SEQUENTIAL_NOT_INDEPENDENT","session_ids":[]},"evidence":ev,"judges":js,"overall_verdict":"PASS","existing_ui_change":False}
 def test_valid(self):
  with tempfile.TemporaryDirectory() as t:
   r=Path(t);self.assertEqual(validate(self.report(r),r),[])
 def test_missing_render(self):
  with tempfile.TemporaryDirectory() as t:
   r=Path(t);d=self.report(r);d["evidence"]=d["evidence"][1:];d["overall_verdict"]="NOT_VERIFIED";self.assertTrue(any("E2 render" in x for x in validate(d,r)))
 def test_tampered_hash(self):
  with tempfile.TemporaryDirectory() as t:
   r=Path(t);d=self.report(r);d["evidence"][0]["sha256"]="0"*64;self.assertTrue(any("SHA-256 mismatch" in x for x in validate(d,r)))
 def test_p1_forces_block(self):
  with tempfile.TemporaryDirectory() as t:
   r=Path(t);d=self.report(r);d["judges"][0]["findings"]=[{"id":"UX-001","severity":"P1","location":"Menu.Play","impact":"blocked","fact_or_hypothesis":"observed","evidence_ids":["run"]}];d["judges"][0]["gate"]="FAIL";self.assertTrue(any("requires BLOCK" in x for x in validate(d,r)))
 def test_sequential_cannot_claim_independence(self):
  with tempfile.TemporaryDirectory() as t:
   r=Path(t);d=self.report(r);d["review_execution"]["session_ids"]=["1","2","3","4","5"];self.assertTrue(any("cannot claim isolated" in x for x in validate(d,r)))
 def test_duplicate_persona(self):
  with tempfile.TemporaryDirectory() as t:
   r=Path(t);d=self.report(r);d["judges"][4]["id"]="ux";self.assertTrue(any("Duplicate judge" in x for x in validate(d,r)))
if __name__=="__main__":unittest.main()
