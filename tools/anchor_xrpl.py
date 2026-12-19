#!/usr/bin/env python3
"""Anchor the dataset's Merkle root on the XRP Ledger (fingerprint only).

Sends one AccountSet transaction from Brownstone Law's own wallet carrying a
Memo with the release's Merkle root. No case data goes on-chain. Cost: the
network fee (about 0.00001 XRP); the wallet must hold the 1 XRP base reserve.

The wallet secret is read from the XRPL_SEED environment variable and is never
written to disk or committed. Testnet is the default; pass --mainnet only after
rob approves the release.

  pip install xrpl-py
  XRPL_SEED=sEd... python3 -I tools/anchor_xrpl.py .            # testnet
  XRPL_SEED=sEd... python3 -I tools/anchor_xrpl.py . --mainnet  # live
Writes blockchain/xrpl-anchor.json with the transaction hash; anyone can look it
up on an XRPL explorer and compare the memo with blockchain/merkle_root.txt.
"""
import json, os, sys
from pathlib import Path
from xrpl.clients import JsonRpcClient
from xrpl.models.transactions import AccountSet, Memo
from xrpl.transaction import submit_and_wait
from xrpl.wallet import Wallet

NETS = {"testnet": "https://s.altnet.rippletest.net:51234/", "mainnet": "https://xrplcluster.com/"}

def hx(s): return s.encode().hex().upper()

def main(root, mainnet=False):
    root = Path(root)
    man = json.loads((root / "blockchain" / "manifest.json").read_text())
    net = "mainnet" if mainnet else "testnet"
    wallet = Wallet.from_seed(os.environ["XRPL_SEED"])
    tx = AccountSet(account=wallet.address, memos=[Memo(
        memo_type=hx("brownstone/dataset-merkle-root"),
        memo_format=hx("text/plain"),
        memo_data=hx(f"{man['dataset']} v{man['version']} sha256 {man['merkle_root']}"))])
    res = submit_and_wait(tx, JsonRpcClient(NETS[net]), wallet).result
    out = {"network": net, "account": wallet.address, "tx_hash": res["hash"],
           "ledger_index": res.get("ledger_index"), "result": res["meta"]["TransactionResult"],
           "version": man["version"], "merkle_root": man["merkle_root"]}
    (root / "blockchain" / f"xrpl-anchor-{net}.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main(sys.argv[1], "--mainnet" in sys.argv)
