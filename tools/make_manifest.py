#!/usr/bin/env python3
"""Hash every published file and compute a Merkle root for blockchain anchoring.

Only the 32-byte root is ever sent to a chain. The data itself stays on
GitHub / Hugging Face, so a record can still be corrected or withdrawn; the
chain only proves "this exact version existed at this time".

Usage: python3 -I make_manifest.py DATASET_DIR
Writes DATASET_DIR/blockchain/manifest.json and merkle_root.txt
"""
import hashlib, json, sys
from pathlib import Path

def sha(b): return hashlib.sha256(b).hexdigest()

def merkle(leaves):
    level = [bytes.fromhex(h) for h in leaves]
    while len(level) > 1:
        if len(level) % 2: level.append(level[-1])
        level = [hashlib.sha256(level[i] + level[i + 1]).digest() for i in range(0, len(level), 2)]
    return level[0].hex()

def main(root):
    root = Path(root); files = sorted((root / "data").glob("*"))
    entries, row_hashes = [], []
    for f in files:
        b = f.read_bytes()
        e = {"path": f"data/{f.name}", "bytes": len(b), "sha256": sha(b)}
        if f.suffix == ".jsonl":
            rows = [sha(l) for l in b.splitlines() if l.strip()]
            e["rows"] = len(rows); e["row_merkle_root"] = merkle(rows)
        entries.append(e)
    summary = json.loads((root / "data" / "summary.json").read_text())
    man = {"dataset": summary["dataset"], "version": summary["version"], "hash": "sha256",
           "files": entries, "merkle_root": merkle([e["sha256"] for e in entries])}
    (root / "blockchain").mkdir(exist_ok=True)
    (root / "blockchain" / "manifest.json").write_text(json.dumps(man, indent=2) + "\n")
    (root / "blockchain" / "merkle_root.txt").write_text(man["merkle_root"] + "\n")
    print(man["merkle_root"])

if __name__ == "__main__":
    main(sys.argv[1])
