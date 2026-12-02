import unittest
from fact_selection import features, select


def evidence(id, quote, kind='context', **extra):
    return dict(evidence_id=id, quote=quote, kind=kind, page=1, categories=[], **extra)


class SelectionTests(unittest.TestCase):
    def test_birth_dates_are_not_parent_percentile_codes(self):
        row = evidence('E1', 'Children born between 1978 and 1992, by race and parent percentile.')
        self.assertNotIn('coding', features(row))
        codes = evidence('E2', 'Predictions at the 1st, 25th, 50th, 75th, and 100th percentile of parent income.')
        self.assertIn('coding', features(codes))

    def test_year_in_flag_does_not_make_it_sample_evidence(self):
        row = evidence('E1', 'Indicator for public flagship universities (defined in 2016)',
                       'field_definition', field_pattern='flagship')
        self.assertFalse(features(row))

    def test_definition_and_sample_fit_instead_of_identifiers(self):
        rows = [evidence('E1', 'Name of college', 'field_definition', field_pattern='name'),
                evidence('E2', 'This table reports students by college who took the SAT in 2015.'),
                evidence('E3', 'Calculated as the ratio of attendance to application.',
                         'field_definition', field_pattern='conditional_rate')]
        chosen = select(rows, 30)
        self.assertEqual([r['evidence_id'] for r in chosen], ['E2', 'E3'])

    def test_dependencies_and_word_budget(self):
        rows = [evidence('E1', 'Mean predicted outcome for children grouped by parent income percentile.',
                         'field_definition', field_pattern='[outcome]'),
                evidence('E2', 'Mean household income measured at age 27.',
                         'family_definition', field_pattern='income', requires_evidence='E1')]
        chosen = select(rows, 40)
        self.assertEqual([r['evidence_id'] for r in chosen], ['E1', 'E2'])
        chosen = select(rows, 10)
        self.assertNotIn('E2', [r['evidence_id'] for r in chosen])
        self.assertLessEqual(sum(len(r['quote'].split())+len(r.get('field_pattern','').split()) for r in chosen), 10)

    def test_zero_budget_and_determinism(self):
        rows = [evidence('E1', 'There is exactly one row per county.')]
        self.assertEqual(select(rows, 0), [])
        self.assertEqual(select(rows, 100), select(rows, 100))


if __name__ == '__main__':
    unittest.main()
