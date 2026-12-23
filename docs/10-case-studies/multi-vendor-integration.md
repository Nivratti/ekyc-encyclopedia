---
description: "Why and when to use several vendors is described on another page."
---

# Multi-vendor integration

Why and when to use [several vendors](../05-onboarding-workflow/vendor-orchestration.md) is described on another page. This one shows how to connect them so that your application does not notice who does the work, and so that leaving a vendor takes weeks and not years.

## One language inside

```mermaid
graph LR
    A["Your application"] --> B["Your own<br/>result format"]
    B --> C["Adapter A"] --> D["Vendor A"]
    B --> E["Adapter B"] --> F["Vendor B"]
    B --> G["Adapter C"] --> H["Own model"]
    style B fill:#6366f126,stroke:#6366f1
```

Each **adapter** translates between one vendor and your own format. No vendor name, status or score appears anywhere else in your code.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Result:
    vendor: str
    check: str              # "document", "liveness" or "face_match"
    status: str             # "pass", "fail" or "unclear"
    reasons: tuple = ()
    reference: str = ""     # the vendor's own ID, for support and audits

# One table per vendor. An unknown answer becomes "unclear", never "pass".
VENDOR_A = {"clear": "pass", "consider": "unclear", "rejected": "fail"}

def from_vendor_a(check, answer):
    return Result(
        vendor="vendor-a", check=check,
        status=VENDOR_A.get(answer.get("result"), "unclear"),
        reasons=tuple(answer.get("reasons", ())),
        reference=answer.get("id", ""))
```

The default is the most important line. Vendors add new answers without asking you, and an unknown word must never open an account.

## What an adapter has to handle

| Topic | Rule |
|-------|------|
| **Scores** | Keep them for analysis, but decide with a threshold that you tested for **this** vendor |
| **Reasons** | Translate them into your own list of codes |
| **Time limit** | Shorter than the patience of the customer |
| **Repeats** | Use a key for each request, so that a repeated call does not create or cost twice |
| **Notifications** | Check the [signature](../05-onboarding-workflow/webhook-callback-architecture.md), fetch the result, ignore duplicates |
| **Raw answer** | Store it encrypted with the case, for disputes |
| **Deletion** | Pass on requests and keep the confirmation |

## Testing without the vendor

Record real answers from the test environment, remove personal data, and replay them in your automatic tests: success, rejection, unclear, time limit, error 500, a new unknown field, a duplicate notification. Run a small live test every hour as well, because vendors change things.

## Before you sign

1. Can you **export** all results and evidence, in which format, and how quickly?
2. Who owns face templates? They cannot be used with another vendor's model, so a change means creating them again from the stored photos.
3. How long are old API and SDK versions supported?
4. What happens to the price when volume moves to a second vendor?
5. Which subcontractors see the data, and in which countries?

!!! success "Key takeaways"
    - One internal format, one adapter per vendor.
    - Unknown means unclear, never approved.
    - Plan the exit before the start.

<div class="ek-next" markdown>
[Several vendors](../05-onboarding-workflow/vendor-orchestration.md)
[API design](../05-onboarding-workflow/api-design-ekyc.md)
[Benchmarking vendors](ekyc-benchmarking.md)
[Build or buy](../11-business-strategy/build-vs-buy.md)
</div>
