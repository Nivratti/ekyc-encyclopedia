---
description: "An audit log answers questions that are asked a year later: why was this customer approved, which model and list were used, and who looked at the photo?"
---

# Audit logs

An **audit log** answers questions that are asked a year later: why was this customer approved, which model and list were used, and who looked at the photo? It is written for people outside the team, so it needs clear events and must be hard to change.

## What to record

| Event | Details |
|-------|---------|
| **Consent** | Text version, time, language |
| **Check** | Result, score, threshold, version of model or list |
| **Decision** | Outcome, rule or person, reason |
| **Review** | Who, what was shown, decision, reason |
| **Access** | Who opened which record, when, for which purpose |
| **Change** | Old and new value of a rule, threshold, right or setting, and who approved it |
| **Deletion** | What, when, by which rule |

## What does not belong in it

Photos, face embeddings, full ID numbers, one-time codes and passwords. Use a session ID and masked numbers. A log is copied to many places and read by many people. It must not become a second customer database.

Also keep it apart from **technical logs**. Those are for finding errors and disappear after a few weeks.

## Making changes visible

Each entry contains the hash of the one before. Whoever changes or removes an entry breaks the chain:

```python
import hashlib
import json

def seal(entry, previous):
    """Hash of an entry together with the hash of the entry before it."""
    text = json.dumps(entry, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(previous.encode() + text.encode()).hexdigest()

def append(log, entry):
    log.append({"entry": entry, "hash": seal(entry, log[-1]["hash"] if log else "")})

def first_error(log):
    """Position of the first changed, removed or inserted entry, or None."""
    previous = ""
    for position, row in enumerate(log):
        if row["hash"] != seal(row["entry"], previous):
            return position
        previous = row["hash"]
    return None
```

A person who controls the whole log could calculate a new chain, or cut off the end. Therefore write the latest hash to a **different place** regularly, for example to write-once storage in another account. A blockchain is not needed.

## How long?

As long as the KYC record: in most countries at least five years **after the relationship ends**, not after the check. Records of access can have other periods. The [law overview](../01-identity-verification/ekyc-electronic-kyc-deep-dive.md) shows details by country.

## Test it like an auditor

Take five random customers from last year. Can you show within one hour: consent, evidence, results with versions, the decision with its reason, and everyone who saw the data? If not, you know what to improve.

!!! success "Key takeaways"
    - Record decisions, access and changes, with versions and reasons.
    - No photos and no full numbers in the log.
    - Make changes visible, and keep the latest hash elsewhere.

<div class="ek-next" markdown>
[Explaining decisions](../07-regulations-standards/algorithmic-accountability.md)
[Security architecture](security-architecture.md)
[Analytics](../05-onboarding-workflow/ekyc-analytics-reporting.md)
[MLOps](../08-ai-ml-techniques/mlops-ekyc.md)
</div>
