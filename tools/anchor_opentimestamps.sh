#!/usr/bin/env bash
# Anchor the dataset's Merkle root in the Bitcoin blockchain via OpenTimestamps.
# Free, no wallet, no tokens; only the hash leaves this machine.
# Run ONLY after rob approves the release version.
#   pip install opentimestamps-client
#   bash tools/anchor_opentimestamps.sh            # creates blockchain/merkle_root.txt.ots
#   ots upgrade blockchain/merkle_root.txt.ots     # ~a few hours later, completes the Bitcoin proof
#   ots verify  blockchain/merkle_root.txt.ots     # anyone can verify
set -euo pipefail
cd "$(dirname "$0")/.."
ots stamp blockchain/merkle_root.txt
echo "Stamped. Commit blockchain/merkle_root.txt.ots and run 'ots upgrade' later."
