"""Replay the six previously inspected tables. This is development evaluation."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch
from structured_codebook import describe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error('Choose a new output directory; previous runs are preserved')
    args.output.mkdir(parents=True)
    summary = []
    for manifest, folder in [('test_sources.json', 'test-sources'), ('test_sources_v2.json', 'v2-test-sources')]:
        entries = json.loads((Path(__file__).parent / 'local_prototype' / manifest).read_text())
        for entry in entries:
            directory = args.sources / folder / entry['dataset_id']
            csv_path = directory / entry['csv_filename']
            pdf_path = directory / entry['documentation']['filename']
            with patch('socket.socket', side_effect=RuntimeError('Network disabled during generation')):
                result = describe(csv_path, pdf_path)
            if result['csv_sha256'] != entry['csv_sha256'] or result['documentation_sha256'] != entry['documentation']['sha256']:
                raise ValueError('Source hash mismatch: ' + entry['dataset_id'])
            (args.output / (entry['dataset_id'] + '.json')).write_text(json.dumps(result, indent=2) + '\n')
            (args.output / (entry['dataset_id'] + '.md')).write_text(result['description'] + '\n')
            summary.append(dict(dataset_id=entry['dataset_id'], records=len(result['records']),
                                mapped_columns=len(result['mapped_columns']), columns=len(result['columns']),
                                words=len(result['description'].split()), model_calls=0,
                                selected_evidence=result['selected_evidence']))
    (args.output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
