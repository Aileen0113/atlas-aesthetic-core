import unittest
from atlas_aesthetics.core import *

def complete():
    d=audit_template("product")
    for row in d["evidence"]:
        row["status"]="pass";row["evidence"]="Synthetic test: observed representative UI and recorded screenshot."
    return d

class CoreTests(unittest.TestCase):
    def test_library(self):
        self.assertEqual(check_library(),{"rules":39,"dimensions":13,"profiles":5,"sources":12})
    def test_contextual_brief(self):
        b=brief("editorial","News app","Readers","Read stories","Mobile")
        self.assertEqual(b["priorities"][0]["dimension"],"typography")
        self.assertEqual(b["product"],"News app")
        self.assertTrue(any(r["id"]=="ACC-01" for r in b["hard_gates"]))
    def test_full_review(self):
        r=score(complete())
        self.assertEqual(r["score"],100);self.assertEqual(r["coverage"],100);self.assertEqual(r["result"],"review_pass")
    def test_empty_never_passes(self):
        r=score(audit_template("product"))
        self.assertIsNone(r["score"]);self.assertEqual(r["coverage"],0);self.assertEqual(r["result"],"needs_evidence")
    def test_critical_partial_blocks(self):
        d=complete();next(r for r in d["evidence"] if r["rule"]=="ACC-01")["status"]="partial"
        r=score(d);self.assertEqual(r["result"],"blocked");self.assertIn("ACC-01",r["hard_gate_failures"])
    def test_missing_critical_pending(self):
        d=complete();d["evidence"]=[r for r in d["evidence"] if r["rule"]!="ACC-02"]
        r=score(d);self.assertEqual(r["result"],"needs_evidence");self.assertLess(r["coverage"],100)
    def test_na_needs_reason(self):
        d=complete();d["evidence"][0]["status"]="na"
        with self.assertRaises(ValueError):score(d)
    def test_na_is_reported(self):
        d=complete()
        r=next(x for x in d["evidence"] if x["rule"]=="ETH-01");r.update(status="na",notes="No checkout or transactions.")
        report=score(d);self.assertEqual(report["not_applicable"][0]["rule"],"ETH-01")
    def test_duplicate_rejected(self):
        d=complete();d["evidence"].append(d["evidence"][0])
        with self.assertRaises(ValueError):score(d)
    def test_missing_evidence_rejected(self):
        d=complete();d["evidence"][0]["evidence"]=""
        with self.assertRaises(ValueError):score(d)
    def test_low_noncritical(self):
        d=complete()
        ids={r["id"] for r in load_library()["rules"] if r["severity"]!="critical"}
        for r in d["evidence"]:
            if r["rule"] in ids:r["status"]="fail"
        out=score(d);self.assertEqual(out["result"],"needs_improvement");self.assertLess(out["score"],80)
if __name__=="__main__": unittest.main()
