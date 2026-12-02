import unittest
from description_quality import (validate_facts,validate_writing,validate_audit,
                                  validate_judgment,evidence_ok)


class QualityTests(unittest.TestCase):
    def setUp(self):
        self.sources=[{'source_id':'DOC:p1','text':'Each row is a county. Income groups are quartiles.'}]
        self.fact={'text':'Rows are counties.','columns':['cty'],
                   'evidence':[{'source_id':'DOC:p1','quote':'Each row is a county.'}]}

    def test_exact_quote_and_column_binding(self):
        self.assertEqual(len(validate_facts({'facts':[self.fact]},['cty'],self.sources)['facts']),1)
        self.fact['columns']=['invented']
        with self.assertRaises(ValueError):validate_facts({'facts':[self.fact]},['cty'],self.sources)

    def test_fabricated_quote_rejected(self):
        with self.assertRaises(ValueError):evidence_ok([{'source_id':'DOC:p1','quote':'Each row is a city.'}],self.sources)

    def test_fabricated_fact_ids_rejected(self):
        with self.assertRaises(ValueError):validate_writing({'sentences':[{'text':'County rows.','fact_ids':[4]}]},[self.fact])

    def test_length_budget_and_empty_abstention(self):
        self.assertEqual(validate_writing({'sentences':[]},[])['sentences'],[])
        with self.assertRaises(ValueError):validate_writing({'sentences':[{'text':'word '*111,'fact_ids':[0]}]},[self.fact])

    def test_missing_audit_decision_rejected(self):
        with self.assertRaises(ValueError):validate_audit({'verdicts':[]},[{'text':'county'}])

    def test_evaluator_cannot_skip_an_error_or_target(self):
        with self.assertRaises(ValueError):validate_judgment({'sentences':[],'checks':[]},['County rows.'],[{'check_id':'q'}],self.sources)

    def test_omissions_have_no_automatic_support_credit(self):
        v={'sentences':[{'sentence_index':0,'label':'unsupported','reason':'No support','evidence':[]}],
           'checks':[{'check_id':'q','label':'omitted','reason':'Not described','evidence':[]}]}
        self.assertEqual(validate_judgment(v,['text'],[{'check_id':'q'}],self.sources)['checks'][0]['label'],'omitted')


if __name__=='__main__':unittest.main()
