import copy,json,unittest
from autoddg_review import text_sha
from revision_policy_v2 import choose,render,revise,is_dimension_restatement


def fact(id,text,essential=True,retained=False):
    return dict(fact_id=id,review_state='assistant_source_reviewed',essential=essential,
        variants=[dict(variant_id='compact',text=text,text_sha256=text_sha(text),review_state='assistant_source_reviewed',review_note='Synthetic review.')],
        evidence=[dict(kind='pdf',page=1,quote=text)],purpose='test',retains_original_spans=[dict(text='supported original clause',baseline_sha256='b')]if retained else [])


def packet(facts):return dict(facts=facts,rows=1559,columns=49,csv_sha256='csv',documentation=dict(sha256='pdf'))
def proof(p):return dict(source_files_verified=True,csv_sha256='csv',documentation_sha256='pdf',packet_sha256=text_sha(json.dumps(p,sort_keys=True)))


class RetentionPolicyTests(unittest.TestCase):
    def test_retain_fact_from_a_mixed_sentence_without_the_wrong_clause(self):
        f=fact('F1','Population is measured in 2000.',retained=True);p=packet([f])
        r=revise(p,proof(p));self.assertIn('Population is measured in 2000.',r['description'])
        self.assertEqual(r['included_fact_ids'],['F1'])

    def test_short_reviewed_variant_fits_without_dropping_fact(self):
        f=fact('F1','County rows.')
        f['variants'].append(dict(variant_id='full',text='Each observation in this dataset represents a county.',review_state='assistant_source_reviewed'))
        self.assertEqual(choose([f],2),[('F1','compact')])

    def test_missing_essential_is_reported_not_hidden(self):
        f=fact('F1',' '.join(['County']*100)+'.');p=packet([f]);r=revise(p,proof(p),30)
        self.assertEqual(r['brief_omissions'][0]['fact_id'],'F1')
        self.assertEqual(r['full_included_fact_ids'],['F1']);self.assertIn('County',r['full_description'])
        self.assertLessEqual(r['brief_words'],30)

    def test_unreviewed_compact_cannot_replace_approved_full_text(self):
        f=fact('F1','County rows.');f['variants'][0]['review_state']='needs_review'
        p=packet([f]);self.assertEqual(revise(p,proof(p))['status'],'blocked_no_reviewed_facts')

    def test_source_conflict_blocks_both_outputs(self):
        f=fact('F1','County rows.');f['review_state']='source_conflict';p=packet([f]);r=revise(p,proof(p))
        self.assertIsNone(r['description']);self.assertIsNone(r['full_description'])

    def test_changed_packet_after_verification_is_rejected(self):
        p=packet([fact('F1','County rows.')]);v=proof(p);p['facts'][0]['variants'][0]['text']='Individual rows.'
        with self.assertRaises(ValueError):revise(p,v)

    def test_receipt_for_other_csv_is_rejected(self):
        p=packet([fact('F1','County rows.')]);v=proof(p);v['csv_sha256']='other'
        with self.assertRaises(ValueError):revise(p,v)

    def test_dimension_restatement_detects_comma_and_plain_numbers(self):
        p=packet([])
        self.assertTrue(is_dimension_restatement('1,559 rows and 49 columns.',p))
        self.assertTrue(is_dimension_restatement('1559 rows and 49 columns.',p))
        self.assertFalse(is_dimension_restatement('County populations in 2000.',p))

    def test_identical_wording_is_printed_once_with_both_provenances(self):
        fs=[fact('F1','County rows.'),fact('F2','County rows.')]
        text,trace,duplicates=render('Dimensions.',[('F1','compact'),('F2','compact')],fs)
        self.assertEqual(text.count('County rows.'),1);self.assertEqual(len(trace),2);self.assertFalse(duplicates)

    def test_required_and_retention_priority_is_explicit(self):
        fs=[fact('optional','Optional wording.',False),fact('retained','Retained wording.',False,True),fact('core','Core wording.')]
        self.assertEqual(choose(fs,4),[('retained','compact'),('core','compact')])


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        import test_autoddg_review as fixtures
        self.fixture=fixtures.SourceValidationTests('test_source_verification_passes_and_quote_tampering_fails')
        self.fixture.setUp();self.p=copy.deepcopy(self.fixture.p)
        f=self.p['facts'][0];f['variants']=[dict(variant_id='compact',text=f['text'],text_sha256=text_sha(f['text']),review_state='assistant_source_reviewed',review_note='Synthetic review.')]
        f['purpose']='test';f['retains_original_spans']=[]
    def tearDown(self):self.fixture.tearDown()
    def test_reviewed_variant_tampering_is_rejected(self):
        from revision_policy_v2 import validate_packet
        self.p['facts'][0]['variants'][0]['text']='Each row is a person.'
        with self.assertRaises(ValueError):validate_packet(self.p,self.fixture.root)
    def test_old_retention_binding_cannot_transfer(self):
        from revision_policy_v2 import validate_packet
        self.p['facts'][0]['retains_original_spans']=[dict(text='one county',baseline_sha256='different original')]
        with self.assertRaises(ValueError):validate_packet(self.p,self.fixture.root)
    def test_csv_statistic_is_recomputed(self):
        from revision_policy_v2 import validate_packet
        f=self.p['facts'][0];f['variants'][0]['text']='Unweighted stored-cell mean is one.';f['variants'][0]['text_sha256']=text_sha(f['variants'][0]['text'])
        f['evidence'].append(dict(kind='csv_statistic',operation='mean',column='county',expected=999))
        with self.assertRaises(ValueError):validate_packet(self.p,self.fixture.root)
    def test_unweighted_cell_interpretation_cannot_be_silently_dropped(self):
        from revision_policy_v2 import validate_packet
        self.p['facts'][0]['evidence'].append(dict(kind='csv_statistic',operation='mean',column='county',expected=1))
        with self.assertRaisesRegex(ValueError,'unweighted interpretation'):validate_packet(self.p,self.fixture.root)
    def test_approved_csv_fact_requires_a_review_note(self):
        from revision_policy_v2 import validate_packet
        f=fact('CSV','Mean county code is one.');f['review_note']=''
        f['evidence']=[dict(kind='csv_statistic',operation='mean',column='county',expected=1)]
        self.p['facts'].append(f)
        with self.assertRaises(ValueError):validate_packet(self.p,self.fixture.root)


if __name__=='__main__':unittest.main()
