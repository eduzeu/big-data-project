import copy,csv,json,tempfile,unittest
from pathlib import Path
from pypdf import PdfWriter
from pypdf.generic import DictionaryObject,NameObject,DecodedStreamObject
import autoddg_review as tool
from local_codebook import sha


def packet():
    text='Each row is one county.'
    fact=dict(fact_id='F1',text=text,categories=['row_unit'],essential=True,priority=1,
              review_state='assistant_source_reviewed',review_note='Synthetic reviewed test fact.',evidence=[dict(page=1,quote=text)])
    return dict(dataset_id='test',baseline=text,baseline_sha256=tool.text_sha(text),reviews_description_sha256=tool.text_sha(text),
                csv_filename='data.csv',csv_sha256='csv',documentation=dict(filename='doc.pdf',sha256='pdf'),rows=1,columns=1,
                facts=[fact],sentence_reviews=[],coverage_review=[])


def receipt(p):return dict(source_files_verified=True,csv_sha256=p['csv_sha256'],documentation_sha256=p['documentation']['sha256'])


class AuditTests(unittest.TestCase):
    def test_changed_description_cannot_inherit_review(self):
        p=packet();p['coverage_review']=[dict(check_id='C1',fact_id='F1',label='supported',excerpt=p['baseline'],reason='old review')]
        a=tool.audit(p,'Each row is a city.')
        self.assertFalse(a['prior_reviews_bound_to_this_description']);self.assertEqual(a['imported_target_reviews'],[])
        self.assertEqual(a['sentence_audit'][0]['status'],'unverified_sentence')

    def test_candidate_alert_is_not_an_error_verdict(self):
        p=packet();p['facts'][0]['text']='Each row represents a commuting zone.'
        a=tool.audit(p,'This dataset has rows representing cities.')
        self.assertEqual(a['sentence_audit'][0]['status'],'unverified_sentence')
        self.assertEqual(a['sentence_audit'][0]['rule_alerts'][0]['rule'],'possible_geographic_unit_mismatch')

    def test_negation_does_not_trigger_city_warning(self):
        p=packet();p['facts'][0]['text']='Each row represents a commuting zone.'
        self.assertEqual(tool.candidate_alerts('These rows are not cities.',p['facts']),[])

    def test_calendar_warning_requires_life_expectancy_anchor(self):
        p=packet();p['facts'][0]['text']='Life expectancy by income quartile.'
        self.assertEqual(tool.candidate_alerts('The survey ran for four quarters.',p['facts']),[])
        self.assertTrue(tool.candidate_alerts('Life expectancy is reported across four quarters.',p['facts']))

    def test_compound_sentence_is_not_approved_by_one_true_clause(self):
        p=packet();a=tool.audit(p,'Each row is one county. Values are causal effects.')
        self.assertEqual([s['status'] for s in a['sentence_audit']],['exact_approved_fact','unverified_sentence'])

    def test_unverified_does_not_mean_incorrect(self):
        p=packet();a=tool.audit(p,'This data is useful.')
        self.assertEqual(a['sentence_audit'][0]['status'],'unverified_sentence')

    def test_unreviewed_evidence_cannot_edit_prose(self):
        p=packet();p['facts'][0]['review_state']='needs_review'
        r=tool.revise(p,receipt(p));self.assertEqual(r['status'],'blocked_no_reviewed_facts');self.assertIsNone(r['description'])

    def test_conflicting_source_blocks_revision(self):
        p=packet();p['facts'][0]['review_state']='source_conflict'
        r=tool.revise(p,receipt(p));self.assertEqual(r['status'],'blocked_source_conflict');self.assertIsNone(r['description'])

    def test_receipt_from_other_sources_is_rejected(self):
        p=packet();r=receipt(p);r['csv_sha256']='other'
        with self.assertRaises(ValueError):tool.revise(p,r)

    def test_essential_omissions_are_explicit(self):
        p=packet();p['facts'][0]['text']=' '.join(['County']*40)+'.'
        r=tool.revise(p,receipt(p),30)
        self.assertEqual(r['unresolved_essential_fact_ids'],['F1']);self.assertEqual(r['status'],'draft_with_unresolved_essentials')
        self.assertLessEqual(r['words'],30)

    def test_unestablished_category_is_not_marked_not_applicable(self):
        self.assertEqual(tool.audit(packet())['checklist']['uncertainty']['state'],'not_established_in_packet')

    def test_whole_sentence_attestation_preserves_exact_text(self):
        p=packet();p['baseline']='The records represent counties.';p['baseline_sha256']=tool.text_sha(p['baseline']);p['reviews_description_sha256']=p['baseline_sha256']
        p['sentence_reviews']=[dict(sentence=p['baseline'],sentence_sha256=p['baseline_sha256'],supporting_fact_ids=['F1'],complete_fact_ids=[])]
        r=tool.revise(p,receipt(p))
        self.assertIn(p['baseline'],r['description']);self.assertEqual(r['edits'][0]['operation'],'keep')


class SourceValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        (self.root/'data.csv').write_text('county\n1\n')
        writer=PdfWriter();page=writer.add_blank_page(width=300,height=200)
        font=DictionaryObject({NameObject('/Type'):NameObject('/Font'),NameObject('/Subtype'):NameObject('/Type1'),NameObject('/BaseFont'):NameObject('/Helvetica')})
        page[NameObject('/Resources')]=DictionaryObject({NameObject('/Font'):DictionaryObject({NameObject('/F1'):writer._add_object(font)})})
        stream=DecodedStreamObject();stream.set_data(b'BT /F1 12 Tf 20 100 Td (Each row is one county.) Tj ET')
        page[NameObject('/Contents')]=writer._add_object(stream)
        with (self.root/'doc.pdf').open('wb') as f:writer.write(f)
        self.p=packet();self.p['csv_sha256']=sha(self.root/'data.csv');self.p['documentation']['sha256']=sha(self.root/'doc.pdf')
    def tearDown(self):self.tmp.cleanup()
    def test_source_verification_passes_and_quote_tampering_fails(self):
        verified=tool.validate(self.p,self.root);self.assertEqual(verified['verified_quotes'],1)
        self.p['facts'][0]['evidence'][0]['quote']='Each row is a person.'
        with self.assertRaises(ValueError):tool.validate(self.p,self.root)
    def test_wrong_file_hash_is_rejected(self):
        self.p['documentation']['sha256']='changed'
        with self.assertRaises(ValueError):tool.validate(self.p,self.root)
    def test_approved_fact_without_review_note_is_rejected(self):
        self.p['facts'][0]['review_note']=''
        with self.assertRaises(ValueError):tool.validate(self.p,self.root)


if __name__=='__main__':unittest.main()
