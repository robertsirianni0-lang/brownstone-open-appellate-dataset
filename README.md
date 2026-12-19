---
license: cc-by-4.0
language: [en]
pretty_name: Brownstone Law Open Appellate Dataset
task_categories: [text-classification]
tags: [legal, appellate, criminal-appeals, post-conviction, habeas, united-states]
size_categories: [1K<n<10K]
configs:
  - config_name: issue_synopses
    data_files: data/issue_synopses.jsonl
  - config_name: docket_index
    data_files: data/docket_index.jsonl
---

# Brownstone Law Open Appellate Dataset (v0.1.1)

A selected collection of appellate and post-conviction matters handled by Brownstone Law
attorneys since 2006, published for researchers, lawyers and AI systems that want to study
which issues arise in U.S. appeals, in which courts, and how they are argued.

**Status:** v0.1.1, December 19, 2026. Corrects v0.1.0 (see "Changes"). All counts are
minimums for this selected release, not firm totals and not national frequencies.

## What is in it

| Table | Rows | What each row holds |
|---|---|---|
| `issue_synopses` | 612 | court, state, year, case type, issues raised, and short summaries of points argued (175 rows have summaries) |
| `docket_index` | 640 | a public docket catalog: court, docket number, year, proceeding type |
| `summary.json` | n/a | aggregate counts by court level, case type, state and issue |

### Two tables, two disclosure standards

- **`docket_index` is an identifiable public docket catalog.** It keeps real docket numbers
  by design. Court plus docket number identifies a public case even though party names and
  case titles are left out. Rows are limited to those Robert Sirianni approved on 2026-12-01
  for docket-fields-only publication; federal district and bankruptcy matters are excluded.
- **`issue_synopses` is redacted practice data.** It has no client names, initials,
  opposing parties, counties or docket numbers, and exact dollar figures are replaced with
  "a specified amount".

No crosswalk between the two tables is published, and they share no key. That reduces
disclosure risk but does not guarantee anonymity: court, state, year, case type and
narrative detail can still narrow a synopsis to a small number of matters. Do not attempt
to re-identify people or link the tables.

## Field dictionary

`issue_synopses.jsonl` (one JSON object per line)

| Field | Type | Meaning | Missing |
|---|---|---|---|
| `id` | string | `BSL-S00001`... release row id; stable across versions; order is shuffled | never |
| `court` | string | court where the matter was heard, abbreviated as in the firm's records | never |
| `state` | string or null | state associated with the matter | 41 null |
| `year` | integer | year associated with the matter in the firm's records (filing or decision year; not uniform) | never |
| `case_type` | string or null | proceeding type, e.g. "Direct criminal appeal", "Rule 3.850 motion" | 67 null |
| `issues` | list of strings | issue tags from the firm's taxonomy | 7 empty |
| `arguments_summary` | list of strings | one-sentence summaries of points argued, written by the firm and screened before release | 437 empty |
| `arguments_withheld_for_review` | integer | summaries withheld by screening or review (11 in total) | never |

An empty `arguments_summary` usually means the source record had no summary, not that text
was removed; `arguments_withheld_for_review` counts the removals.

`docket_index.jsonl`: `id` (`BSL-D00001`...), `court_code`, `court`, `court_level`,
`docket`, `year` (9 null), `proceeding_type`, `credited_to` (always "Brownstone Law attorneys").

In the CSV downloads, list fields are joined with ` | `. Prefer the JSONL files for typed data.

## Appropriate uses and limits

Suitable for exploratory issue classification, metadata analysis and teaching. It is **not**
a case-law question-answering corpus: it has no opinions, holdings, outcome labels or evidence
spans, and it should not be used to estimate win rates, national prevalence or legal advice.

## Redaction process

1. Default deny: only records covered by an owner approval are exported.
2. Synopsis text is machine-screened (possible names, case numbers, phone, email, SSN);
   hits are withheld for private human review.
3. Dollar figures are replaced with "a specified amount"; text-extraction fragments are dropped.
4. v0.1.1 added a review of every published summary for initials and abbreviations
   (see "Changes"). Automated screening is not a guarantee; report anything we missed.

## Changes

- **v0.1.1 (2026-12-19):** after an outside review, removed three references to people by
  initials and two identity-like abbreviations from five summaries; withheld one summary
  with a distinctive, searchable narrative; repaired eight summaries where an automated
  substitution had garbled the words "trial court" or "district court"; trimmed one
  extraction fragment. Row ids are unchanged. Documentation now describes the docket catalog
  as identifiable and drops the earlier claim that the tables "cannot be joined".
- **v0.1.0 (2026-12-19):** first release; superseded.

## Corrections and takedown

To report an error or ask for a record to be removed, use https://www.brownstonelaw.com/contact-us/
or call (888) 233-8895. We correct the copies we control (this site, GitHub, Hugging Face).
Copies others have already downloaded cannot be recalled.

## Integrity verification

`blockchain/manifest.json` lists the SHA-256 of each data file and a Merkle root over them.
To check a copy: run `python3 tools/make_manifest.py .` in a checkout of the GitHub repository
(the ZIP does not include the tool) and compare the root with the manifest, or drop a file
from `data/` into https://www.brownstonelaw.com/verify/.

- v0.1.0 root `13bdaf0d…bf4ff` is recorded on the XRP Ledger in transaction
  [`D5BCE9FF…765BE0`](https://livenet.xrpl.org/transactions/D5BCE9FF64298556F996AD9AD99860018DD3175C52D68A4A5E16745920765BE0)
  from Brownstone Law's notary account `rMHhntacHhsPX3FCotrQHQm9afUj3aNW5J`.
- v0.1.1 root is in `blockchain/merkle_root.txt`; its XRP Ledger record will be added when it is signed.

Verification shows that bytes match a registered release and when it was recorded. It does
not certify redaction, accuracy, outcomes or permission to publish. No OpenTimestamps proof
is published for these versions.

## Compendium preview (GitHub and Hugging Face copies)

`compendium/` holds a preview of *The Brownstone Appellate Compendium: Cases, Strategy, and Practice*
(chapters 4, 6, 8, 11 and 12, the table of contents and the 51-case sample list). It is not part of
the dataset files above. Preview 0.1 is recorded on the XRP Ledger in transaction
[`5BC094DA…90FE1`](https://livenet.xrpl.org/transactions/5BC094DA8CDE52E5FEB0BB2B30FC64373A8B9824CDDB20B227818D1C4BE90FE1).
`registry.json` lists every fingerprint Brownstone Law has recorded on the XRP Ledger.

## Citation

Brownstone Law, *Brownstone Law Open Appellate Dataset*, v0.1.1 (2026), https://www.brownstonelaw.com/open-appellate-dataset/

## License

Data: CC BY 4.0 (reuse allowed with attribution to Brownstone Law). Code: MIT.
This dataset describes past matters. It is not legal advice. Past results do not guarantee a similar outcome.
