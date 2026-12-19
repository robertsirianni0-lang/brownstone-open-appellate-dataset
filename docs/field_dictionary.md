# Field dictionary (v0.4.1)

Every empty value is either `null` or `[]`, and every row has a `missing_reasons` object that
says why a field is empty. Nothing is inferred to fill a gap.

## public_opinion_collection.jsonl (Collection A, ids BSL-P0001...)

Named, public appellate matters in which Brownstone Law attorneys appeared: 16 taken from
Brownstone Law's published case studies after the docket or opinion was checked against the
public court record and the case study passed attorney review, and 27 public opinions whose
counsel line or docket shows Brownstone Law counsel (owner-approved). `source_url` is the case
study or the published opinion.

| Field | Type | Meaning |
|---|---|---|
| id | string | Stable row id for this collection |
| case_name | string | Public case caption as published |
| court | string | Court(s) that decided the matter on review |
| lower_court | string or null | Trial or convicting court, when the source names it |
| docket_numbers | list of strings | Public docket numbers named in the source |
| decision_date | ISO date or null | First full date in the source's decision line |
| decision_date_text | string or null | The source's decision line, verbatim |
| proceeding_posture | string or null | Posture as stated in the source |
| brownstone_role | string | Brownstone Law's role as stated in the source (always present) |
| issues_presented | string or null | Issues as described in the source |
| arguments_and_procedure | string or null | The argument and procedural history, kept separate from the result |
| disposition | string or null | What the court did (affirmed, reversed, denied...) |
| holding | null | Not separated from the disposition in this release |
| standard_of_review | null | Not captured as a separate field in this release |
| evidence_page_references | null | Opinion or record page references were not extracted |
| subsequent_history | string or null | Further review, when the source reports it |
| practice_commentary | string or null | Brownstone Law's original commentary ("What this illustrates") |
| authorities | string or null | Public filings and authorities listed by the source |
| attorney_review | string or null | Attorney review note from the source |
| last_verified | ISO date or null | Date the source says the record was checked |
| source_url | URL | The published Brownstone Law case study |
| provenance | string | Where the row came from |
| missing_reasons | object | Field name -> reason the field is empty |

## deidentified_issue_collection.jsonl (Collection B, ids BSL-S00001...)

The 612 de-identified issue synopses released in v0.1.1, same ids and same text, with added
structure. No row was added. No identifying citation was added.

| Field | Type | Meaning |
|---|---|---|
| id | string | Same id as v0.1.1 `issue_synopses` |
| court | string | Court abbreviation (as v0.1.1) |
| court_level | string | us_supreme_court, federal_court_of_appeals, federal_trial_court, state_high_court, state_intermediate_appellate, state_trial_court |
| state | string or null | State the matter arose in |
| year | integer | Year only |
| case_type | string or null | Proceeding type as tagged by staff |
| proceeding_family | string or null | civil, criminal_direct_review, discretionary_review, post_conviction_collateral |
| issues | list | Issue labels raised (not outcomes) |
| issue_codes | list | Taxonomy codes for `issues` (see issue_taxonomy.json) |
| arguments_summary | list of strings | Short summaries of points argued; not holdings |
| arguments_withheld_for_review | integer | Sentences withheld at privacy review |
| disposition, holding, standard_of_review, evidence_page_references, subsequent_history | null | Not captured in the source synopses; never inferred |
| provenance | string | Source description |
| privacy_review | string | What review the row went through. Not a certification. |
| missing_reasons | object | Field name -> reason |

## docket_index.jsonl

Identifiable public docket catalog: id, court_code, court, court_level, docket, year,
proceeding_type, credited_to. 707 rows. Rows BSL-D00001 to BSL-D00640 are byte-identical to
v0.1.1; rows BSL-D00641 to BSL-D00677 were added in v0.3.0, BSL-D00678 to BSL-D00681 in v0.3.1, BSL-D00682 to BSL-D00696 in v0.4.0 and BSL-D00697 to BSL-D00707 in v0.4.1.
