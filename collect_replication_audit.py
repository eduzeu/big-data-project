"""Static source audit with explicit table bindings; never runs Stata."""
import argparse,hashlib,json,re,subprocess
from pathlib import Path
from stata_context import extract_script
ROOT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def block(root,rel,start,end,url,role):
 p=root/rel;lines=p.read_text(errors='replace').splitlines()
 if not 1<=start<=end<=len(lines):raise ValueError('Invalid source span')
 return dict(source_path=rel,line_start=start,line_end=end,source_text='\n'.join(lines[start-1:end]),file_sha256=sha(p),source_url=url,role=role,executed=False)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--assets',type=Path,required=True);ap.add_argument('--health',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 if a.output.exists():raise ValueError('Choose fresh output')
 sources={}; inventory=[]
 for group,root,url in [('inventors',a.assets/'inventors','https://opportunityinsights.org/wp-content/uploads/2018/11/patents_paper_code_and_data.zip'),('college',a.assets/'college','https://opportunityinsights.org/wp-content/uploads/2018/03/replicate.zip'),('race',a.assets/'race','https://github.com/OpportunityInsights/race-and-economic-opportunity'),('health',a.health,'https://github.com/michaelstepner/healthinequality-code')]:
  commit=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip() if (root/'.git').exists() else None
  package_sha256=sha(a.assets/f'{group}.zip') if group in ['inventors','college'] else None
  count=0;statements=0
  for p in sorted(root.rglob('*')):
   if p.suffix.lower() not in {'.do','.ado'}:continue
   rel=p.relative_to(root).as_posix();commands=extract_script(p,rel,url);count+=1;statements+=len(commands)
   inventory.append(dict(group=group,path=rel,sha256=sha(p),lines=len(p.read_text(errors='replace').splitlines()),static_statements=len(commands)))
  sources[group]=dict(url=url,commit=commit,archive_sha256=package_sha256,scripts=count,static_statements=statements)
 inv=a.assets/'inventors'; race=a.assets/'race';col=a.assets/'college'; fmt='code_and_data/code/Code for Online Tables/format_online_tables_v3.do'
 invurl=sources['inventors']['url'];raceurl=sources['race']['url']+'/blob/'+sources['race']['commit']+'/'
 def ib(rel,s,e):return block(inv,rel,s,e,invurl,'construction_or_release_formatting')
 def rb(rel,s,e):return block(race,rel,s,e,raceurl+rel,'construction_or_release_assembly')
 bindings={
 'inventors_college':dict(status='construction_and_release_export',notes='Internal raw table_4 is explicitly formatted and exported as released table_3.csv; do not bind raw table numbers by filename alone. Restricted upstream data not reproduced.',excerpts=[ib(fmt,223,267),ib('code_and_data/code/Code for Online Tables/make_online_table_4.do',54,82)]),
 'inventors_childhood_cz':dict(status='construction_and_release_export',notes='Explicit table_1a.csv export plus named cleaning helper; macros and restricted microdata remain unresolved.',excerpts=[ib(fmt,16,117),ib('code_and_data/code/Code for Online Tables/make_online_table_1.do',24,105)]),
 'race_national_statistics':dict(status='release_assembly_with_filename_difference',notes='Source header explicitly names National Statistics by Parent Income Percentile, Gender and Race; output is pctile_clps_complete.csv rather than released table_1.csv. Semantic/schema-family link, not byte-for-byte lineage reproduction.',excerpts=[rb('tables/individual online tables/Online Data Table 1.do',1,44),rb('tables/individual online tables/Online Data Table 1.do',548,625),rb('tables/individual online tables/Online Data Table 1.do',628,660)]),
 'race_cz_income':dict(status='construction_with_filename_difference',notes='Explicit online CZ collapse, matching field families and definitions; output cz_collapse.csv rather than released table_4.csv. Private inputs and macros unresolved; no identity claim for recomputed output.',excerpts=[rb('build data/national analysis/indiv/cz_collapse.do',1,154)]),
 'college_access_mobility':dict(status='related_downstream_analysis_only',notes='Package replicates exhibits from already published tables; college_collapse points to mrc_table2, not our selected mrc_table1. The joint=conditional×parent-share expression is a related mathematical check, not direct construction lineage for selected table_1. Not used as construction evidence.',excerpts=[block(col,'exhibit_replication/code/header.do',38,65,sources['college']['url'],'downstream_input_bindings'),block(col,'exhibit_replication/code/figures/paper_fig_4.do',1,13,sources['college']['url'],'related_formula_not_selected_table_lineage')]),
 'college_characteristics':dict(status='selected_table_consumed_not_constructed',notes='header.do binds covariates to mrc_table10.dta; downstream code consumes covariates. No selected table10 construction source in downloaded package. Do not infer per-student units from figure code.',excerpts=[block(col,'exhibit_replication/code/header.do',62,65,sources['college']['url'],'selected_table_input_only')])}
 # Preserve previously verified exact life table export/helper source and verify it anew.
 old=json.loads((ROOT/'experiments/inputs.json').read_text())['datasets']
 for d in ['life_county_expectancy','life_national_mortality']:
  ex=[]
  for e in next(x for x in old if x['dataset_id']==d)['stata_context']:
   p=a.health/e['source_path'];assert sha(p)==e['file_sha256'];assert '\n'.join(p.read_text().splitlines()[e['line_start']-1:e['line_end']])==e['source_text']
   ex.append(dict(e,role='construction_or_release_export',executed=False))
  bindings[d]=dict(status='construction_and_release_export',notes='Exact selected online table export section; static source only, no restricted microdata or Stata execution.',excerpts=ex)
 for d in ['atlas_county_covariates','atlas_county_outcomes']:
  bindings[d]=dict(status='not_acquired',notes='Official Dataverse release contains data/codebooks, not scripts. Separate AEA deposit https://doi.org/10.3886/E232764V1 has build code listings; download requires a terms-of-use step. Not acquired; no assertion that code does not exist.',excerpts=[])
 # Lexical operation/field maps: no macro expansion or numerical execution.
 schemas={x['dataset_id']:x['columns'] for x in old}
 for d,b in bindings.items():
  for i,e in enumerate(b['excerpts'],1):
   e['evidence_id']=f'S{i:03}';e['exact_schema_tokens']=sorted(set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*',e['source_text']))&set(schemas[d]))
   e['unresolved_macros']=sorted(set(re.findall(r'\$\{[^}]+\}|\$[A-Za-z_][A-Za-z0-9_]*|`[^\n]+?\x27',e['source_text'])))
 result=dict(method='static source inspection; no interpreter or full lineage reconstruction',new_paid_calls=0,executed_scripts=0,sources=sources,inventory=inventory,datasets=bindings)
 a.output.mkdir(parents=True);(a.output/'audit.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({'sources':sources,'statuses':{d:b['status'] for d,b in bindings.items()}},indent=2))
if __name__=='__main__':main()
