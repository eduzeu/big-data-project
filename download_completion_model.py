"""Download pinned free local weights; not a paid API or inference service."""
import argparse,hashlib,json
from pathlib import Path
MODEL='Qwen/Qwen2.5-3B-Instruct'
REVISION='aa8e72537993ba99e69dfaafa59ed015b17504d1'
def main():
 from huggingface_hub import snapshot_download
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 if a.output.exists():raise ValueError('Choose a new model-info file')
 path=snapshot_download(MODEL,revision=REVISION,allow_patterns=['*.json','*.safetensors','tokenizer*','vocab*','merges*','LICENSE','README.md'])
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps({'model':MODEL,'revision':REVISION,'path':path},indent=2)+'\n');print('Pinned local weights ready. No inference/API calls.')
if __name__=='__main__':main()
