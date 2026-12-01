"""Regression tests for known development failures; no new accuracy benchmark."""
import unittest
from structured_codebook import record, select, ruled_rows


class Cell:
    cells = [(0, 0, 40, 20), (40, 0, 60, 20), (60, 0, 200, 20)]


class Table:
    rows = [Cell(), Cell(), Cell()]

    def extract(self):
        return [['Variable', 'Type', 'Description'],
                ['expected', 'Num', 'Expected income at age 26\nfor permanent residents.'],
                ['causal', 'Num', 'Causal effect of each year spent in the CZ.']]


class Page:
    page_number = 1

    def find_tables(self):
        return [Table()]


class StructuredTests(unittest.TestCase):
    def test_centered_labels_do_not_exchange_definitions(self):
        rows = ruled_rows(Page(), ['expected', 'causal'], set())
        self.assertEqual(len(rows), 2)
        self.assertNotIn('Causal', rows[0]['quote'])
        self.assertIn('permanent residents', rows[0]['quote'])
        self.assertEqual(rows[0]['bbox'], [60, 0, 200, 20])
        self.assertEqual(rows[1]['field_pattern'], 'causal')

    def test_alias_is_not_rendered_without_conditioning_context(self):
        child = record('family_definition', 'Mean income at age 27.', 1, [0,0,1,1],
                       field_pattern='kfr_[race]', evidence_id='E2', requires_evidence='E1')
        self.assertEqual(select([child], 120), [])
        parent = record('context', 'Each row describes children grouped by parent income percentile.',
                        1, [0,0,1,1], evidence_id='E1')
        selected = select([child, parent], 120)
        self.assertEqual([r['evidence_id'] for r in selected], ['E1', 'E2'])
        self.assertLessEqual(sum(len(r['quote'].split()) + len(r.get('field_pattern', '').split()) for r in selected), 120)

    def test_bare_placeholder_does_not_define_every_column(self):
        class GenericTable(Table):
            rows = [Cell()]
            def extract(self):
                return [['[covariate]', 'Num', 'Covariate']]
        class GenericPage(Page):
            def find_tables(self):
                return [GenericTable()]
        warnings = set()
        self.assertEqual(ruled_rows(GenericPage(), ['income', 'employment'], warnings), [])
        self.assertTrue(warnings)


if __name__ == '__main__':
    unittest.main()
