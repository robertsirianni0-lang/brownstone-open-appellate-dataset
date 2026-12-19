# Selection methodology (v0.4.1)

## What was evaluated

Brownstone Law's records describe roughly 3,400 matters since 2006. That figure is a firm
total, not a publication target. The structured sources available for this release were:

| Source (private) | Records | Unit |
|---|---|---|
| Matters database, 2026-12-01 | 1,024 | docket records (one matter can have several) |
| GA / IL / TN matters, 2026-12-01 | 87 | docket records |
| Internal issue synopses | 612 | synopses |
| Case-study inventory, 2026-12-11 | 91 | public opinions |
| Published case studies, 2026-12-19 | 51 | case studies |

These sources overlap and use different units. **Do not add them together**: they do not sum
to a count of unique cases or clients. No case-management export was available, so most of
the ~3,400 matters have no structured record that could be reviewed for this release.

## Inclusion rules

**Collection A (public opinions).** A case study is included only if all three hold:
it is a named case study; the register says the docket or opinion was checked against the
public record ("source checked"); and attorney review is recorded as done. Result: 16 of 51.
Excluded: 11 anonymized case studies (de-identified use only), 19 whose dockets are not yet
verified, 5 awaiting attorney review. A further 27 public opinions from the 2026-12-11
case-study inventory are included: each opinion's counsel line or the court docket shows
Brownstone Law counsel, and the owner approved their publication on 2026-12-19. For these the
row carries only the inventory's court, docket, date, posture, issues and disposition; the
opinion itself is the authority. 43 rows in all; one client can appear in more than one row.

**Collection B (de-identified).** Only the 612 synopses already approved and released in
v0.1.1. Seven further argument sentences that described health or treatment details, or a
sequence of events that could be matched to a published decision, are withheld in v0.2.0. No new de-identified records exist without a case-management export, and none were
created. Privacy corrections from the 2026-12-19 outside review are carried forward.

**Docket catalog.** The 640 rows approved 2026-12-01 for docket-fields-only publication are
carried unchanged. v0.3.0 added 37, v0.3.1 added 4 and v0.4.0 added 15 (v0.4.0 also drew on the first page of court records in closed files and on the firm's 2019 case logs) and v0.4.1 adds 11 more federal appellate docket numbers (confirmed on PACER dockets) found by a names-only inventory of
the firm's files and confirmed on each court's public docket (Florida ACIS, Georgia Court of
Appeals and Supreme Court portals, Texas TAMES, Michigan Court of Appeals). A number was added
only when the public docket lists Brownstone Law counsel. Numbers that showed other counsel,
showed no counsel, or could not be found were left out. Two added cases were pending on
December 19, 2026. Rows on hold, excluded, unapproved, or approved for counts only (federal
district and bankruptcy) are not published.

## What the data cannot support

This is a selected sample of one firm's matters, chosen by publication eligibility. It is not
nationally representative, not a random sample of appeals, and not suitable for estimating
win rates or predicting outcomes. Issue tags record what was raised, not what succeeded.

## Review

Redaction review for Collection B covered the released text fields; the source synopses
carry no OCR layers, attachments, comments or document metadata, because they are typed
database text, not documents. Automated pattern checks and a manual read were done by Claude
(an AI system) for Brownstone Law; no attorney certification of redaction is recorded.
Passing the checks in `checks/` is not a certification of redaction, legal accuracy or
publication rights.
