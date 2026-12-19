# Loading examples (synthetic data)

The rows below are synthetic and do not describe any real matter.

```python
import json
rows = [json.loads(l) for l in open("data/deidentified_issue_collection.jsonl", encoding="utf-8")]
# Synthetic example of one row's shape:
example = {"id": "BSL-S99999", "court": "Example Ct. App.", "court_level": "state_intermediate_appellate",
           "state": "Example", "year": 2020, "case_type": "Direct criminal appeal",
           "proceeding_family": "criminal_direct_review", "issues": ["Jury instructions"],
           "issue_codes": ["jury_instructions"], "arguments_summary": ["Argued that an instruction misstated the law."],
           "disposition": None, "missing_reasons": {"disposition": "not captured in the source synopses; not inferred"}}
# Count issue tags (what was raised, not what succeeded)
from collections import Counter
print(Counter(c for r in rows for c in r["issue_codes"]).most_common(5))
```

```python
# pandas
import pandas as pd
a = pd.read_json("data/public_opinion_collection.jsonl", lines=True)
known = a[a["disposition"].notna()]
```

```python
# Hugging Face datasets (after a release is published)
from datasets import load_dataset
ds = load_dataset("BrownstoneLaw/open-appellate-dataset", "deidentified_issue_collection")
```

Treat `null` as unknown, never as "no" or "zero".
