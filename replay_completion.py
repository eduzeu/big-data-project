"""Copy validated frozen requests to a fresh destination, then run locally."""
import argparse,hashlib,json,shutil
from pathlib import Path
from run_completion_local_v3 import run
ROOT=Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--model-info',type=Path,required=True);p.add_argument('--device',choices=['cpu','mps'],default='cpu');a=p.parse_args()
 source=ROOT/'completion_experiment/local_v3';freeze=json.loads((source/'freeze.json').read_text())
 if a.output.exists():raise ValueError('Choose fresh output; existing runs are preserved')
 for job in freeze['jobs']:
  f=source/job['dataset_id']/job['condition']/'request.json'
  if hashlib.sha256(f.read_bytes()).hexdigest()!=job['request_sha256']:raise ValueError('Frozen request changed')
 a.output.mkdir(parents=True);shutil.copy2(source/'freeze.json',a.output/'freeze.json')
 for job in freeze['jobs']:
  rel=Path(job['dataset_id'])/job['condition']/'request.json';(a.output/rel).parent.mkdir(parents=True);shutil.copy2(source/rel,a.output/rel)
 run(a.output,a.model_info,a.device)
if __name__=='__main__':main()
