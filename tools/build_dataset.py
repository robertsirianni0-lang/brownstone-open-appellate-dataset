#!/usr/bin/env python3
"""Build the Brownstone Law Open Appellate Dataset (redacted, AI-ready).

Default deny: a record is exported only if an owner decision already cleared
it for public use. Two tables are produced and are deliberately NOT linkable
to each other (no shared keys, no docket numbers in synopses):

  data/docket_index.jsonl   docket fields only (court, docket no., year, type)
                            for rows rob approved 2026-12-01 (source_flag Yes /
                            approved_docket_fields_only). No names, no titles.
  data/issue_synopses.jsonl issue-level synopses: court, state, year, case type,
                            issues, argument summary. No names, initials,
                            opponents, counties or docket numbers.
  data/summary.json         aggregate counts (minimums).

Free text is scanned for names, case numbers, phone/email/SSN patterns; any hit
is withheld and listed in review/flagged.jsonl (private, never published).

Usage: python3 -I build_dataset.py SYNOPSES_JSON MATTERS_JSON GAILTN_JSON OUT_DIR
"""
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path

VERSION = "0.1.0"
ROLE = "Brownstone Law attorneys"

COURT_NAMES = {
    "CA-First": "U.S. Court of Appeals for the First Circuit", "CA-Second": "U.S. Court of Appeals for the Second Circuit",
    "CA-Third": "U.S. Court of Appeals for the Third Circuit", "CA-Fourth": "U.S. Court of Appeals for the Fourth Circuit",
    "CA-Fifth": "U.S. Court of Appeals for the Fifth Circuit", "CA-Sixth": "U.S. Court of Appeals for the Sixth Circuit",
    "CA-Seventh": "U.S. Court of Appeals for the Seventh Circuit", "CA-Eighth": "U.S. Court of Appeals for the Eighth Circuit",
    "CA-Ninth": "U.S. Court of Appeals for the Ninth Circuit", "CA-Tenth": "U.S. Court of Appeals for the Tenth Circuit",
    "CA-Eleventh": "U.S. Court of Appeals for the Eleventh Circuit", "CA-DC": "U.S. Court of Appeals for the D.C. Circuit",
    "CA-Federal": "U.S. Court of Appeals for the Federal Circuit", "GA-COA": "Court of Appeals of Georgia",
}

def norm_type(t):
    t = (t or "").lower()
    if "cert" in t: return "certiorari petition"
    if "11.07" in t: return "Texas Art. 11.07 habeas application"
    if "habeas" in t or "prisoner" in t or "post-conviction" in t or "collateral" in t or "2255" in t: return "post-conviction / habeas"
    if "pdr" in t or "discretionary" in t: return "petition for discretionary review"
    if "original" in t or "mandamus" in t: return "original proceeding"
    if "crim" in t: return "criminal appeal"
    if "civil" in t: return "civil appeal"
    if "appeal" in t: return "appeal"
    return "other"

# --- redaction scan -------------------------------------------------------
PATTERNS = {
    "case_number": re.compile(r"\b(\d{1,2}[-:]\d{2,4}[-:][A-Z0-9-]{2,}|[A-Z]\d{2}[A-Z]\d{3,4}|\d{2,4}-?(CF|CR|CV|DR|CA)-?\d+)\b", re.I),
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "phone": re.compile(r"\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b"),
    "ssn": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "initials": re.compile(r"\b[A-Z]\.\s?[A-Z]\.(?!\w)"),
    "honorific_name": re.compile(r"\b(Mr|Mrs|Ms|Dr|Judge|Justice)\.?\s+[A-Z][a-z]+"),
    "proper_name_v": re.compile(r"\b[A-Z][a-z]+ v\. [A-Z][a-z]+"),
}
SAFE_V = re.compile(r"\b(Strickland|Brady|Giglio|Padilla|Miranda|Apprendi|Batson|Anders|Booker|Blakely|Alleyne|Gideon|Jackson|Terry|Mapp|Faretta|Lafler|Frye|Hill|Missouri|Roe|Wainwright|Batson|Kentucky|Virginia|Florida|Texas|United|State)\b v\.")

# Capitalized words allowed mid-sentence; anything else is treated as a possible name.
VOCAB = set("""Court Courts Appellant Appellants Appellee Appellees District State States Trial Defendant Defendants USC Rule Rules
Motion Judgment Florida Georgia Texas Michigan Illinois Tennessee Ohio Virginia Acquittal Board USS Government Plaintiff Plaintiffs PSR PSI
Guidelines Count Counts United Summary Amendment BIA Strickland Criminal Procedure Sentencing Petition Petitioner Relief DefendantAppellant
DefendantAppellants PlaintiffAppellants Double Jeopardy Excessive Force II III IV V VI VII Felony Battery Statutes Title Civil Rights Act
First Second Third Fourth Fifth Sixth Seventh Eighth Fourteenth Agency Fee Agreement Counsel Section Federal PostConviction Post Conviction
New Whether CPS US EEOC Ineffective Aggravated Assault Constitution Constitutional Due Process Fourth Brady Giglio Padilla Miranda Apprendi
Batson Anders Booker Blakely Alleyne Gideon Supreme Appeals Circuit Judge Jury Evidence Code Statute Department Commission Immigration
Federal Sentencing Guideline USSG AEDPA Habeas Corpus Certiorari Order Hearing Clause Equal Protection Confrontation Eleventh Ninth Tenth
GAL Sheriff County Florida’s Prosecutor Prosecution Assistant Attorney General Secretary Administrative Bankruptcy Trustee Chapter""".split())
VOCAB |= {w.upper() for w in ["argument", "date"]}

def unknown_caps(text):
    out = []
    for m in re.finditer(r"(?<![.!?:]\s)(?<!^)\b[A-Z][a-zA-Z]+", text or ""):
        w = m.group(0)
        if w not in VOCAB and not (w.isupper() and len(w) <= 5):
            out.append(("possible_name", w))
    return out

MONEY = re.compile(r"\$\s?[\d,]+(\.\d+)?(\s?(million|billion|thousand))?", re.I)
JUNK = re.compile(r"ARGUMENT\s*[,I\d]|\bsustai\b")

def clean(text):
    t = re.sub(r"\b(Mr|Mrs|Ms|Dr)\.?,?\s+(?=the client)", "", text or "", flags=re.I)
    # exact dollar figures can make a case searchable; keep the point, drop the number
    return MONEY.sub("a specified amount", t)

def scan(text):
    hits = unknown_caps(text)
    for k, p in PATTERNS.items():
        for m in p.finditer(text or ""):
            if k == "proper_name_v" and SAFE_V.search(m.group(0)):
                continue
            hits.append((k, m.group(0)))
    return hits

def split_issues(s):
    return [i.strip() for i in (s or "").split(";") if i.strip()]

def main(syn_path, matters_path, gailtn_path, out):
    out = Path(out); (out / "data").mkdir(parents=True, exist_ok=True); (out / "review").mkdir(exist_ok=True)

    # ---- docket index -----------------------------------------------------
    dockets, seen = [], set()
    m = json.load(open(matters_path))
    for r in m["records"]:
        # District and bankruptcy rows were approved for counts only, never listing.
        if r.get("source_flag") != "Yes" or r.get("duplicate_of") or r.get("revoked") \
                or r["court_level"] in ("district", "bankruptcy"):
            continue
        key = (r["court"], r["docket"])
        if key in seen: continue
        seen.add(key)
        dockets.append({"court_code": r["court"], "court": COURT_NAMES.get(r["court"], r["court"]),
                        "court_level": r["court_level"], "docket": r["docket"], "year": r.get("year"),
                        "proceeding_type": norm_type(r.get("proceeding_type")), "credited_to": ROLE})
    g = json.load(open(gailtn_path))
    for r in g["records"]:
        if r.get("publication_status") != "approved_docket_fields_only": continue
        key = (r["court"], r["docket"])
        if key in seen: continue
        seen.add(key)
        yr = r.get("docket_year_label")
        dockets.append({"court_code": r["court"], "court": r.get("court_name") or r["court"],
                        "court_level": r["court_level"], "docket": r["docket"],
                        "year": int(yr) if str(yr).isdigit() else None,
                        "proceeding_type": norm_type(r.get("proceeding_type")), "credited_to": ROLE})
    dockets.sort(key=lambda d: (d["court_level"], d["court_code"], d["year"] or 0, d["docket"]))
    for i, d in enumerate(dockets, 1):
        d["id"] = f"BSL-D{i:05d}"

    # ---- issue synopses ---------------------------------------------------
    syn, flagged = [], []
    for i, s in enumerate(json.load(open(syn_path)), 1):
        args, withheld = [], 0
        for a in s.get("argued") or []:
            a = clean(a).replace("’", "'")
            if JUNK.search(a) or len(a) < 40:
                withheld += 1
                flagged.append({"synopsis_row": i, "hits": [["extraction_fragment", a[:60]]], "text": a})
                continue
            h = scan(a.replace("'s", ""))
            if h:
                withheld += 1
                flagged.append({"synopsis_row": i, "hits": h, "text": a})
            else:
                args.append(a)
        syn.append({"court": s.get("court") or None, "state": s.get("state") or None,
                    "year": int(s["year"]) if str(s.get("year", "")).isdigit() else None,
                    "case_type": s.get("case_type") or None, "issues": split_issues(s.get("issues")),
                    "arguments_summary": args, "arguments_withheld_for_review": withheld})
    # shuffle order deterministically so row order does not mirror the private file
    syn.sort(key=lambda r: hashlib.sha256(json.dumps(r, sort_keys=True).encode()).hexdigest())
    for i, r in enumerate(syn, 1):
        r["id"] = f"BSL-S{i:05d}"

    def dump(name, rows):
        with open(out / "data" / name, "w") as f:
            for r in rows:
                f.write(json.dumps({"id": r.pop("id"), **r}, ensure_ascii=False) + "\n")
    dump("docket_index.jsonl", dockets)
    dump("issue_synopses.jsonl", syn)
    with open(out / "review" / "flagged.jsonl", "w") as f:
        for x in flagged: f.write(json.dumps(x, ensure_ascii=False) + "\n")

    C = Counter
    summary = {
        "dataset": "Brownstone Law Open Appellate Dataset", "version": VERSION,
        "counts_are_minimums": True,
        "docket_index": {"records": len(dockets),
                         "by_court_level": dict(C(d["court_level"] for d in dockets)),
                         "by_proceeding_type": dict(C(d["proceeding_type"] for d in dockets))},
        "issue_synopses": {"records": len(syn),
                           "by_case_type": dict(C(r["case_type"] or "unspecified" for r in syn)),
                           "by_state": dict(C(r["state"] or "unspecified" for r in syn).most_common()),
                           "issue_frequency": dict(C(i for r in syn for i in r["issues"]).most_common()),
                           "argument_summaries_published": sum(len(r["arguments_summary"]) for r in syn),
                           "argument_summaries_withheld_for_review": len(flagged)},
    }
    json.dump(summary, open(out / "data" / "summary.json", "w"), indent=2)
    print(json.dumps({k: v["records"] for k, v in summary.items() if isinstance(v, dict)}),
          "flagged:", len(flagged))

if __name__ == "__main__":
    main(*sys.argv[1:5])
