from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from local_codebook import column_matches,field_rows,intro_sentences,select,describe


class LocalCodebookTests(unittest.TestCase):
    def test_family_matching_is_anchored(self):
        self.assertEqual(column_matches('count_pq_[quintile]',['count_pq1','count_pq2','discount_pq1']),['count_pq1','count_pq2'])

    def test_ambiguous_merged_pdf_cells_are_not_joined(self):
        self.assertEqual(field_rows('field     category        Race-Adjusted, Q1',['field'],1),[])

    def test_wrapped_definition_is_left_unresolved(self):
        result=field_rows('amount     Mean annual household income\n                measured before taxes.\nother      Unused field definition',['amount'],1)
        self.assertEqual(result,[])

    def test_typed_row_allows_spaces_in_pdf_variable_names(self):
        result=field_rows('shrunk    xkid    score2020        Num      Average numerical score in 2020',['shrunk_xkid_score2020'],1)
        self.assertEqual(result[0]['matched_columns'],['shrunk_xkid_score2020'])

    def test_a_truncated_definition_is_not_rendered(self):
        self.assertEqual(field_rows('rate        Mean income for the population in-',['rate'],1),[])

    def test_unmatched_row_cannot_contaminate_previous_field(self):
        result=field_rows('a          Mean annual income in dollars\nb          Mean annual spending in dollars',['a'],1)
        self.assertEqual(result[0]['quote'],'Mean annual income in dollars')

    def test_excerpts_are_never_truncated_to_fit_budget(self):
        c=[dict(kind='context',page=1,quote='This table reports income by county and year.',matched_columns=[])]
        self.assertEqual(select(c,3),[])

    def test_multiple_tables_context_is_not_table_specific(self):
        text='Tables 1a and 1b show outcomes in counties and states. This table reports income by county.'
        result=intro_sentences(text,1)
        self.assertTrue(all('Tables 1a and 1b' not in c['quote'] for c in result))

    def test_schema_only_needs_no_network_or_model(self):
        from unittest.mock import patch
        with TemporaryDirectory() as tmp:
            p=Path(tmp)/'data.csv';p.write_text('x,y\n1,2\n3,4\n')
            with patch('socket.socket',side_effect=AssertionError('Network prohibited')):
                r=describe(p)
            self.assertEqual(r['rows'],2);self.assertEqual(r['model_calls'],0)
            self.assertNotIn('income',r['description'])


if __name__=='__main__':unittest.main()
