import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from description_search import rank, metrics, clean_description
from run_matched import validate_questions, RecordedClient, CONTEXT_RULES
from stata_context import statements, extract_script
from collect_matched import collect
from judge_matched import validate


class SearchChecks(unittest.TestCase):
    def test_zero_scores_do_not_receive_retrieval_credit(self):
        self.assertEqual(rank('invention', {'a':'', 'b':'mortality'}), [])
        self.assertEqual(metrics([], 'a')['mrr'], 0)

    def test_ties_are_averaged(self):
        hits=rank('college',{'a':'college','b':'college'})
        self.assertEqual(metrics(hits,'b')['hit_at_1'], .5)
        self.assertEqual(metrics(hits,'b')['mrr'], .75)

    def test_no_citation_identifier_leak(self):
        self.assertEqual(clean_description('This dataset contains 423 rows and 17 columns.\nCollege shares. [documentation:inventors_college:p1:w0]'), 'College shares.')


class ContextChecks(unittest.TestCase):
    def test_prepared_runs_cannot_be_collected_as_results(self):
        with TemporaryDirectory() as tmp:
            folder=Path(tmp);(folder/'experiment.json').write_text(json.dumps({'status':'prepared_not_generated'}))
            with self.assertRaises(ValueError):collect(folder)

    def test_judge_rejects_invented_reference_excerpt(self):
        checks=[{'check_id':str(i)} for i in range(4)]
        rows=[{'check_id':str(i),'label':'supported','rationale':'reason','reference_excerpt':'Exact source.'} for i in range(4)]
        self.assertEqual(len(validate({'checks':rows},checks,'Exact source.')),4)
        rows[0]['reference_excerpt']='Invented source.'
        with self.assertRaises(ValueError):validate({'checks':rows},checks,'Exact source.')

    def test_continuation_and_comment(self):
        lines=list(statements('* ignored\ngen rate = deaths ///\n / population\nrename old new'))
        self.assertEqual((lines[0]['line_start'],lines[0]['line_end']), (2,3))
        self.assertIn('/ population',lines[0]['command'])

    def test_data_file_is_not_parsed_as_code(self):
        with TemporaryDirectory() as tmp:
            p=Path(tmp)/'script.do';p.write_text('gen rate = deaths / population\nlabel var rate "Death rate"')
            found=extract_script(p,'script.do','https://example.org/script.do')
            self.assertEqual([f['operation'] for f in found],['gen','label'])
            self.assertEqual(found[0]['source_text'],'gen rate = deaths / population')

    def test_questions_reject_hallucinated_columns(self):
        q={'questions':[{'question':f'Question {i}?','columns':['existing']} for i in range(8)]}
        self.assertEqual(len(validate_questions(q,['existing'])),8)
        q['questions'][0]['columns']=['missing']
        with self.assertRaises(ValueError):validate_questions(q,['existing'])

    def test_autoddg_generator_and_call_recording(self):
        from autoddg import AutoDDG
        class Usage:
            prompt_tokens=10;completion_tokens=5;total_tokens=15
            def model_dump(self):return {'prompt_tokens':10,'completion_tokens':5,'total_tokens':15}
        class Response:
            model='mock-model';usage=Usage()
            choices=[SimpleNamespace(message=SimpleNamespace(role='assistant',content='A mock description.'))]
            def model_dump(self):return {'model':self.model,'usage':self.usage.model_dump(),'choices':[{'message':{'content':'A mock description.'}}]}
        provider=SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=lambda **kw:Response())))
        with TemporaryDirectory() as tmp:
            client=RecordedClient(provider,Path(tmp))
            pipeline=AutoDDG(client=client,model_name='mock-model',description_words=100,description_temperature=0.)
            prompt,desc=pipeline.describe_dataset(dataset_sample='x\n1\n',dataset_profile='profile'+CONTEXT_RULES+'paper evidence',use_profile=True,semantic_profile='same semantics',use_semantic_profile=True,use_topic=False)
            self.assertEqual(desc,'A mock description.')
            request=json.loads((Path(tmp)/'call_01.request.json').read_text())
            self.assertEqual(request['temperature'],0.)
            self.assertIn('paper evidence',request['messages'][1]['content'])
            self.assertIn('same semantics',prompt)
            self.assertNotIn('api_key',request)
            self.assertEqual(client.calls[0]['usage']['total_tokens'],15)


if __name__=='__main__':unittest.main()
