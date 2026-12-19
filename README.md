---
license: cc-by-4.0
language: [en]
pretty_name: Brownstone Law Open Appellate Dataset
task_categories: [text-classification]
tags: [legal, appellate, criminal-appeals, post-conviction, habeas, united-states]
size_categories: [1K<n<10K]
configs:
  - config_name: public_opinion_collection
    data_files: data/public_opinion_collection.jsonl
  - config_name: deidentified_issue_collection
    data_files: data/deidentified_issue_collection.jsonl
  - config_name: docket_index
    data_files: data/docket_index.jsonl
---

# Brownstone Law Open Appellate Dataset (v0.4.1)

**Status:** v0.4.1, December 19, 2026. Supersedes v0.4.0. Earlier releases stay available
unchanged in this repository's history (v0.4.0 at commit `fd77070`, v0.3.1 at commit `ceea0de`, v0.3.0 at commit `9dff5d0`, v0.2.0 at commit `632c680`, v0.1.1 at commit `e340735`, v0.1.0 at commit `1a6c212`). Publishing a new
version does not recall copies of earlier versions that were already downloaded. Each version's
fingerprint and its XRP Ledger record are listed in `registry.json`.

**What changed in v0.4.1:** 11 federal court of appeals docket numbers were added to
`docket_index` (rows BSL-D00697 to BSL-D00707): 5 Eleventh Circuit and one each from the Fourth,
Sixth, Seventh, Eighth, Tenth and Federal Circuits. They came from the firm's closed files and
2019 case logs and were confirmed on each court's PACER docket, which lists a Brownstone Law
attorney as counsel. One (Eighth Circuit) was still pending on December 19, 2026.

**What changed in v0.4.0:** 15 appellate docket numbers were added to `docket_index` (rows
BSL-D00682 to BSL-D00696): 13 Florida, 1 Georgia Court of Appeals and 1 Tennessee Court of
Criminal Appeals. They were found by reading the first page of court records in the firm's
closed files and its 2019 case logs, then confirmed on each court's public docket, which lists
Brownstone Law counsel. Eight were still pending on December 19, 2026.

**What changed in v0.3.1:** 4 more appellate docket numbers were added to `docket_index` (rows
BSL-D00678 to BSL-D00681), found by re-checking public dockets against the full list of the
firm's attorneys. Nothing else changed.

**What changed in v0.3.0:** 37 appellate docket numbers were added to `docket_index` (rows
BSL-D00641 to BSL-D00677). Each was found in the firm's own files and then checked on the
court's public docket, which lists Brownstone Law counsel. Two of them were still pending on
December 19, 2026 (Georgia Court of Appeals A27A0281 and Supreme Court of Georgia S27A0106).
The other two tables are unchanged from v0.2.0.

A selected collection of appellate and post-conviction matters handled by Brownstone Law
attorneys since 2006, for researchers, lawyers and AI systems studying which issues arise in
U.S. appeals and how they are argued. All counts are minimums for this selected release, not
firm totals and not national frequencies.

## What is in it

| Table | Rows | Standard | What each row holds |
|---|---|---|---|
| `public_opinion_collection` | 43 | Named public record | case name, court, docket numbers, decision date, posture, Brownstone Law's role, issues, disposition, source link; for the 16 drawn from case studies also argument and procedure, subsequent history, original commentary and authorities |
| `deidentified_issue_collection` | 612 | De-identified | court, court level, state, year, proceeding type, issue tags and codes, argument summaries (173 rows) |
| `docket_index` | 707 | Identifiable public docket catalog | court, docket number, year, proceeding type |
| `summary.json` | n/a | Aggregate | counts and completeness statistics |

**The tables use different units and overlap in subject matter. Do not add them together and
call the result unique cases or clients.** No crosswalk between the de-identified collection and
the identifiable tables is published, and none should be attempted. The de-identified
collection carries no names, initials, counties, docket numbers or exact dollar figures.
Removing names does not make a record anonymous: court, state, year and narrative detail can
still narrow a row to a few matters.

## Changes from v0.1.1

- New: `public_opinion_collection` (Collection A), 43 named public matters: 16 from attorney-reviewed case studies verified against the public record, and 27 public opinions whose counsel line or docket shows Brownstone Law counsel, approved for publication by the owner.
- `issue_synopses` is now `deidentified_issue_collection`: same 612 ids; seven more argument sentences withheld after privacy review (health, treatment or matchable detail); otherwise the same text, plus `court_level`, `proceeding_family`, `issue_codes`, explicit null fields for facts the source never captured, `missing_reasons`, `provenance` and `privacy_review`.
- `docket_index` unchanged (byte-identical).
- New documentation: field dictionary, issue taxonomy, selection methodology, completeness statistics, synthetic loading examples.
- CSVs and the ZIP are listed in the manifest, so they can be checked once a version is recorded.

## Documentation

- `docs/field_dictionary.md`: every field and its meaning
- `docs/issue_taxonomy.json`: 35 issue codes in 9 groups
- `docs/methodology.md`: sources evaluated, inclusion rules, limits
- `docs/completeness.md`: known and unknown counts per field
- `docs/loading_examples.md`: synthetic examples

## Appropriate uses and limits

Good for: studying which issues are raised in appeals and post-conviction proceedings, how
arguments are framed, and court and procedure coverage. Not suitable for: win-rate or outcome
prediction, national frequency estimates, or evaluating any person. The selection is driven by
publication eligibility, not sampling. `null` means unknown, never "no".

## Integrity verification

`blockchain/manifest.json` lists the SHA-256 of each file (data, CSVs, docs, ZIP) and a Merkle
root. Check any file at https://www.brownstonelaw.com/verify/ (registry: `registry.json`). A byte match shows only that a file is identical to a registered file. It does not
certify redaction, confidentiality, legal accuracy, outcomes or permission to publish.

## Compendium preview (GitHub and Hugging Face copies)

`compendium/` holds a preview of *The Brownstone Appellate Compendium: Cases, Strategy, and Practice*
(chapters 4, 6, 8, 11 and 12, the table of contents and the 51-case sample list). It is not part of
the dataset files above. Preview 0.1 is recorded on the XRP Ledger in transaction
[`5BC094DA…90FE1`](https://livenet.xrpl.org/transactions/5BC094DA8CDE52E5FEB0BB2B30FC64373A8B9824CDDB20B227818D1C4BE90FE1).
`registry.json` lists every file fingerprint Brownstone Law has registered and whether it is recorded on the XRP Ledger yet.

## Citation

Brownstone Law, *Brownstone Law Open Appellate Dataset*, v0.4.1 (2026), https://www.brownstonelaw.com/open-appellate-dataset/

## Corrections and takedown

Contact Brownstone Law at https://www.brownstonelaw.com/contact-us/ or (888) 233-8895.

## License

Data: CC BY 4.0, attribution "Brownstone Law Open Appellate Dataset". Code: MIT.
