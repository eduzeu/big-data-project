import unittest
from evidence_pipeline_v5 import paragraph_records, roles, select


def item(id,quote,kind='field_definition',**extra):
    return dict(evidence_id=id,quote=quote,kind=kind,page=1,categories=[],**extra)


class SelectionTests(unittest.TestCase):
    def test_percentage_points_are_not_the_same_role_as_percentages(self):
        percent=item('E1','Causal exposure effects as percentage gains relative to the national mean',field_pattern='pct')
        points=item('E2','Causal exposure effects as percentage points gains or losses',field_pattern='points')
        self.assertIn('percentage',roles(percent));self.assertIn('percentage_points',roles(points))
        self.assertNotIn('percentage',roles(points))
        self.assertEqual([r['evidence_id'] for r in select([percent,points],40)],['E1','E2'])

    def test_plural_effects_are_substantive(self):
        self.assertIn('definition',roles(item('E1','Causal effects on income')))

    def test_shrinkage_and_geography_vintage_have_distinct_roles(self):
        self.assertIn('shrinkage',roles(item('E1','Estimates are shrunk toward permanent residents.','context')))
        self.assertIn('geography_vintage',roles(item('E2','County 1990 FIPS code')))

    def test_unbound_documentary_alias_is_not_selected(self):
        entry=item('E1','Mean income in an unrelated source table.',unbound_alias=True)
        self.assertEqual(roles(entry),set())
        self.assertEqual(select([entry],120),[])

    def test_cohort_range_is_distinct_from_outcome_age(self):
        self.assertIn('cohort_range',roles(item('E1','Child birth cohort (1978-1992)')))
        self.assertNotIn('cohort_range',roles(item('E2','Income at child age 27.')))

    def test_alias_dependency_and_budget(self):
        records=[item('E1','Mean predicted outcome conditional on parent percentile.'),
                 item('E2','Mean household income including own plus spousal earnings.',requires_evidence='E1')]
        chosen=select(records,30)
        self.assertEqual([r['evidence_id'] for r in chosen],['E1','E2'])
        self.assertNotIn('E2',[r['evidence_id'] for r in select(records,10)])
        self.assertEqual(select(records,0),[])


class ParagraphTests(unittest.TestCase):
    def test_numbered_definitions_and_later_prose_are_separate(self):
        import evidence_pipeline_v5 as module
        from unittest.mock import patch
        texts=[('This table reports income effects at age 26.',10),
               ('1) kr: Mean household income including spouse earnings.',30),
               ('2) kir: Mean individual income including own earnings.',45),
               ('The estimates are shrunk toward permanent resident outcomes.',70)]
        lines=[]
        for text,y in texts:
            lines.append([dict(text=text,x0=10,x1=500,top=y,bottom=y+10)])
        class Crop:
            def __init__(self,text):self.text=text
            def extract_text(self):return self.text
        class Page:
            page_number=1
            def crop(self,box):
                return Crop(' '.join(text for text,y in texts if box[1]<=y<box[3]))
        with patch.object(module,'word_lines',return_value=lines):
            result=paragraph_records(Page(),100)
        self.assertEqual(len(result),4)
        self.assertEqual([r.get('documented_alias') for r in result],[None,'kr','kir',None])
        self.assertIn('shrunk',result[-1]['quote'])


if __name__=='__main__':unittest.main()
