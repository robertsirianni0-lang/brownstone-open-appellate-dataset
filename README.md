---
license: cc-by-4.0
language: [en]
pretty_name: Brownstone Law Open Appellate Dataset
task_categories: [text-classification, question-answering]
tags: [legal, appellate, criminal-appeals, post-conviction, habeas, united-states]
size_categories: [1K<n<10K]
configs:
  - config_name: issue_synopses
    data_files: data/issue_synopses.jsonl
  - config_name: docket_index
    data_files: data/docket_index.jsonl
---

# Brownstone Law Open Appellate Dataset (v0.1.0)

An open, redacted collection of appellate and post-conviction matters handled by
Brownstone Law attorneys since 2006, structured so that AI systems, researchers,
journalists and lawyers can learn what issues arise in U.S. appeals, in which
courts, and how they are argued.

**Status:** v0.1.0 released December 19, 2026 (approved by Robert Sirianni). All counts are minimums, not firm totals.

## What is in it

| Table | Rows | What each row holds | What is never included |
|---|---|---|---|
| `issue_synopses` | 612 | court, state, year, case type, issues raised, one-sentence summaries of points argued (redacted) | client names or initials, opposing parties, county, docket numbers |
| `docket_index` | 640 | court, docket number, year, proceeding type, credited to "Brownstone Law attorneys" | party names, case titles, outcomes, any client facts |
| `summary.json` | n/a | aggregate counts by court level, case type, state, issue | anything row-level |

The two tables share **no key**: a synopsis cannot be joined to a docket number.
This is deliberate, so that public docket numbers cannot be used to attach issue
and argument detail to an identifiable person.

Docket rows are only those Robert Sirianni approved on 2026-12-01 for docket-fields-only
publication (federal courts of appeals, U.S. Supreme Court, FL/TX/GA/MI/TN state
appellate courts). Federal district and bankruptcy rows were approved for counts only
and are excluded.

## Redaction rules

1. No client names, initials, addresses, contact details or identifying numbers.
2. No opposing party names, no county, no case numbers in synopses.
3. Free text is machine-scanned (possible names, case numbers, phone, email, SSN);
   every hit is withheld and goes to a private human-review list, never published.
4. Exact dollar figures are replaced with "a specified amount"; text-extraction fragments are dropped.
5. Leftover honorifics ("Mr the client") are normalized to "the client".
6. Default deny: a record not covered by an owner approval is not exported.

## Not legal advice

This dataset describes past matters. It is not legal advice and does not create an
attorney-client relationship. Past results do not guarantee a similar outcome.

## Blockchain verification

Each release is hashed (`blockchain/manifest.json`: per-file SHA-256, per-row Merkle
roots and one overall Merkle root). Only that 32-byte root is anchored in the Bitcoin
blockchain via OpenTimestamps. Anyone can verify that a copy of the dataset is the
exact version Brownstone Law released, and when. The data itself is not written to a
chain, so a record can still be corrected or withdrawn if a court, client or bar rule
requires it.

The same root can also be anchored on the **XRP Ledger** (`tools/anchor_xrpl.py`): one
AccountSet transaction from Brownstone Law's own wallet carrying the root in a memo,
costing a fraction of a cent in fees (the wallet must hold the 1 XRP base reserve).

### v0.1.0 anchor

- Merkle root: `13bdaf0da841fd244612074964e40ad91fdd9452229e9b2496248fee977bf4ff`
- XRP Ledger transaction: [`D5BCE9FF…765BE0`](https://livenet.xrpl.org/transactions/D5BCE9FF64298556F996AD9AD99860018DD3175C52D68A4A5E16745920765BE0) (ledger 109085086), from Brownstone Law's notary account `rMHhntacHhsPX3FCotrQHQm9afUj3aNW5J`.
- To verify: run `python3 tools/make_manifest.py .` on your copy and compare the root with the transaction memo.

## Compendium preview

`compendium/` holds a preview of *The Brownstone Appellate Compendium: Cases, Strategy, and Practice*: the sample chapter on ineffective assistance of counsel, the full table of contents, and the 51-case sample list. Its fingerprint is on the XRP Ledger in transaction [`5BC094DA…90FE1`](https://livenet.xrpl.org/transactions/5BC094DA8CDE52E5FEB0BB2B30FC64373A8B9824CDDB20B227818D1C4BE90FE1).

## Verify a document

`registry.json` lists every fingerprint Brownstone Law has recorded on the XRP Ledger. Check any file at https://www.brownstonelaw.com/verify/.

## Rebuild

```
python3 -I tools/build_dataset.py SYNOPSES.json MATTERS_DB.json GAILTN_DB.json OUT_DIR
python3 -I tools/make_manifest.py OUT_DIR
bash tools/anchor_opentimestamps.sh   # only after release approval
XRPL_SEED=... python3 -I tools/anchor_xrpl.py . --mainnet   # optional, only after approval
```

## Citation

Brownstone Law, *Brownstone Law Open Appellate Dataset*, v0.1.0 (2026), https://www.brownstonelaw.com/

## License

Data: CC BY 4.0 (reuse allowed with attribution to Brownstone Law). Code: MIT.
