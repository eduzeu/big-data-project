import unittest
from evidence_pipeline_v6 import context_applies,scope_matches,roles,select


def item(id,quote,**kw):return dict(evidence_id=id,quote=quote,kind='field_definition',field_pattern='field',**kw)


class HardenedTests(unittest.TestCase):
    def test_other_file_and_its_continuations_are_excluded(self):
        class Crop:
            def extract_text(self):return '• other.csv description. The variable pool takes grouped values.'
        class Page:
            def crop(self,box):return Crop()
        row=dict(bbox=[0,0,1,1],quote='The variable pool takes grouped values.')
        self.assertFalse(context_applies(row,Page(),'selected.csv'))
        self.assertTrue(context_applies(row,Page(),'other.csv'))

    def test_section_scope_uses_selected_filename(self):
        self.assertTrue(scope_matches('County-Level','social_capital_county.csv'))
        self.assertFalse(scope_matches('College','social_capital_county.csv'))

    def test_distinct_denominators_are_both_selected(self):
        a=item('E1','• forward: Probability conditional on origin. Generated as n/origin_total.')
        b=item('E2','• reverse: Probability conditional on destination. Generated as n/destination_total.')
        self.assertIn('formula_denominator:origin_total',roles(a))
        self.assertIn('formula_denominator:destination_total',roles(b))
        self.assertEqual([r['evidence_id'] for r in select([a,b],50)],['E1','E2'])

    def test_unanchored_exclusion_percentages_are_not_summary_facts(self):
        r=item('E1','We exclude seven counties and 2,000 schools.');r['kind']='context'
        self.assertEqual(roles(r),set())

    def test_budget_and_dependencies(self):
        a=item('E1','Mean household income including own and spouse earnings.')
        b=item('E2','The standard error incorporates sampling and privacy noise.',requires_evidence='E1')
        self.assertNotIn('E2',[r['evidence_id'] for r in select([a,b],10)])
        self.assertEqual(select([a,b],0),[])


if __name__=='__main__':unittest.main()
