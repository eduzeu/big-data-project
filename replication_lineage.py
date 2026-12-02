"""Conservative lexical Stata def/use extraction; never evaluates expressions."""
import argparse,json,re
from pathlib import Path
from stata_context import statements
ROOT=Path(__file__).resolve().parent
ASSIGN=re.compile(r'^(?:(?:cap(?:ture)?|qui(?:etly)?|noi(?:sily)?)\s+)*(g(?:en(?:erate)?)?|egen|replace)\s+(?:(?:byte|int|long|float|double|str\d+)\s+)?([A-Za-z_][A-Za-z0-9_`\x27]*)\s*=\s*(.+)$',re.I)

def parse_excerpt(excerpt,columns):
 records=[]
 for st in statements(excerpt['source_text']):
  cmd=st['command'];match=ASSIGN.match(cmd)
  if match:
   op,out,expr=match.groups();tokens=set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b',expr))
   records.append({'operation':op.lower(),'output_expression':out,'rhs_expression':expr,'exact_output_column':out if out in columns else None,'exact_input_columns':sorted(tokens&set(columns)),'lexical_dependency_tokens':sorted(tokens),'contains_macros':bool(re.search(r'\$|`',out+' '+expr)),'scope':'lexical assignment; functions, if restrictions and macros not evaluated'})
  elif re.match(r'^(?:g?collapse|rename|ren|renvars|merge|reshape|export|outsheet|save)\b',cmd,re.I):
   records.append({'operation':cmd.split()[0].lower(),'source_expression':cmd,'exact_schema_tokens':sorted(set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b',cmd))&set(columns)),'scope':'construction/assembly operation; no automatic wildcard/macro expansion or implied field definition'})
  else:continue
  records[-1].update(evidence_id=excerpt['evidence_id'],source_path=excerpt['source_path'],source_url=excerpt['source_url'],file_sha256=excerpt['file_sha256'],line_start=excerpt['line_start']+st['line_start']-1,line_end=excerpt['line_start']+st['line_end']-1,raw_source=st['source_text'],source_role=excerpt['role'])
 return records

def main():
 p=argparse.ArgumentParser();p.add_argument('--audit',type=Path,default=ROOT/'completion_experiment/replication/audit.json');p.add_argument('--output',type=Path,default=ROOT/'completion_experiment/replication/lineage.json');a=p.parse_args()
 schemas={d['dataset_id']:d['columns'] for d in json.loads((ROOT/'experiments/inputs.json').read_text())['datasets']};audit=json.loads(a.audit.read_text());result={}
 for d,b in audit['datasets'].items():
  records=[r for e in b['excerpts'] for r in parse_excerpt(e,schemas[d])]
  outputs=sorted({r['exact_output_column'] for r in records if r.get('exact_output_column')})
  result[d]={'binding_status':b['status'],'records':records,'exact_assigned_columns':outputs,'columns_without_exact_assignment_in_selected_excerpts':[c for c in schemas[d] if c not in outputs],'limitation':'Exact assignment presence is not complete lineage; absent assignments may be renames, carried inputs or macro families. Related/downstream operations must not be treated as released-variable construction.'}
 a.output.write_text(json.dumps({'method':'static lexical def/use; no Stata execution, macro expansion or end-to-end lineage proof','datasets':result},indent=2)+'\n');print('Recorded',sum(len(v['records']) for v in result.values()),'static operations across',len(result),'table audits')
if __name__=='__main__':main()
