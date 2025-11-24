#!/usr/bin/env python3
import argparse
from huggingface_hub import snapshot_download

parser = argparse.ArgumentParser()
parser.add_argument('--vlm', type=str, required=False, help='VLM model id (HF)')
parser.add_argument('--llm', type=str, required=False, help='LLM model id (HF)')
parser.add_argument('--cache-dir', type=str, default='./model-cache', help='Where to download models')
args = parser.parse_args()

if args.vlm:
    print('Downloading VLM', args.vlm)
    snapshot_download(repo_id=args.vlm, cache_dir=args.cache_dir)
if args.llm:
    print('Downloading LLM', args.llm)
    snapshot_download(repo_id=args.llm, cache_dir=args.cache_dir)
print('Done. Models saved to', args.cache_dir)
