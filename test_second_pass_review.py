import copy,json,unittest
from pathlib import Path
from second_review.review_utils import sentence_units
from second_review.evaluate_review import validate_annotations

ROOT=Path(__file__).parent


class SecondPassTests(unittest.TestCase):
    def test_lowercase_field_sentences_are_separate(self):
        self.assertEqual(sentence_units('Rows are counties. kfr_* is an income rank. kir_* is individual rank.'),
                         ['Rows are counties.','kfr_* is an income rank.','kir_* is individual rank.'])

    def test_us_abbreviation_and_decimal_are_preserved(self):
        self.assertEqual(sentence_units('The sample includes U.S. citizens. Mortality is 0.0061.'),
                         ['The sample includes U.S. citizens.','Mortality is 0.0061.'])

    def test_changed_frozen_description_hash_is_rejected(self):
        a=json.loads((ROOT/'second_review/annotations.json').read_text());o=json.loads((ROOT/'second_review/source_observations.json').read_text())
        a['annotations'][0]['draft_sha256']='changed'
        with self.assertRaises(ValueError):validate_annotations(a,o)

    def test_cannot_claim_unperformed_human_review(self):
        a=json.loads((ROOT/'second_review/annotations.json').read_text());o=json.loads((ROOT/'second_review/source_observations.json').read_text())
        a['independent_human_review_completed']=True
        with self.assertRaises(ValueError):validate_annotations(a,o)


if __name__=='__main__':unittest.main()
