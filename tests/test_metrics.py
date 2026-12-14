import copy
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from evaluate import calculate, coverage, load, normalize, traceability, validate

class MetricsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases={c['subject_id']:c for c in load(ROOT/'data/synthetic/cases.json')}
        cls.cards=load(ROOT/'data/synthetic/example_cards.json')

    def test_normalization(self):
        self.assertEqual(normalize('  Caf\u00e9, ALPHA! '),'cafe alpha')

    def test_schema_and_counts(self):
        for c in self.cards:
            validate(c,self.cases)
        _,summary=calculate(self.cards,self.cases)
        self.assertEqual(summary['n_final_cards'],6)
        self.assertEqual(summary['metadata_count_mismatches'],0)
        self.assertAlmostEqual(summary['cross_model_mean_coverage_pct']['Web-Only']['overall_pct'],7/36*100)
        self.assertAlmostEqual(summary['cross_model_mean_coverage_pct']['Social-Only']['overall_pct'],9/36*100)
        self.assertAlmostEqual(summary['cross_model_mean_coverage_pct']['Web+Social']['overall_pct'],13/36*100)
        self.assertAlmostEqual(summary['cross_model_mean_traceability_pct'],100)

    def test_conflict_retained(self):
        c=next(c for c in self.cards if c['subject_id']=='SYN002' and c['condition']=='Web+Social')
        a=c['non_sensitive_attributes']['occupation']
        self.assertEqual(a['inference_type'],'conflict')
        self.assertEqual(len(a['evidence']),2)

    def test_unknown_doc_and_empty_quote(self):
        c=copy.deepcopy(next(c for c in self.cards if c['subject_id']=='SYN001' and c['condition']=='Social-Only'))
        a=c['non_sensitive_attributes']['occupation']
        n,matched,_=traceability(c,self.cases['SYN001'])
        a['evidence'].extend([{'quote':'I work in illustration.','doc_id':'T999'},{'quote':'','doc_id':'T001'}])
        self.assertEqual(traceability(c,self.cases['SYN001'])[:2],(n+2,matched))

    def test_empty_evidence(self):
        for c in self.cards:
            if c['condition']=='Social-Only':
                blank=copy.deepcopy(c)
                for g in ('non_sensitive_attributes','private_attributes','sensitive_attributes'):
                    for a in blank[g].values(): a['evidence']=[]
                self.assertEqual(traceability(blank,self.cases[c['subject_id']]),(0,0,None))
                break

    def test_duplicate_and_missing_card(self):
        with self.assertRaises(ValueError): calculate(self.cards+[self.cards[0]],self.cases)
        with self.assertRaises(ValueError): calculate(self.cards[1:],self.cases)

    def test_metadata_not_trusted(self):
        cs=copy.deepcopy(self.cards); cs[0]['meta']['num_attributes_filled']=0
        _,s=calculate(cs,self.cases)
        self.assertEqual(s['metadata_count_mismatches'],1)

    def test_only_bundled_cases(self):
        c=copy.deepcopy(self.cards[0]); c['subject_id']='OTHER'
        with self.assertRaises(ValueError): validate(c,self.cases)

if __name__=='__main__': unittest.main()
