---
description: "An eKYC system can be online and still be broken: a new phone model produces dark photos, a watchlist stops updating, a fraud ring finds a gap."
---

# Monitoring

An eKYC system can be online and still be broken: a new phone model produces dark photos, a watchlist stops updating, a fraud ring finds a gap. Monitoring has to watch the **results**, not only the servers.

## Four things to watch

| Area | Examples | Typical alarm |
|------|----------|---------------|
| **Technology** | Error rate, response time, queue length | 95% of requests slower than agreed |
| **Flow** | Share of completed sessions per step, phone and version | Sudden drop on one app version |
| **Decisions** | Share of approve, review, reject. Reasons | Rejections double within an hour |
| **Risk** | Failed liveness, same device, same face, same document | Many sessions with one background |

Compare with the same hour of the previous weeks, not with a fixed number. Monday morning is different from Sunday night.

## Watch the scores

```mermaid
graph LR
    A["Scores of today"] --> B["Compare the distribution<br/>with a reference week"]
    B -->|"same shape"| C["Fine"]
    B -->|"shifted"| D{"Where?"}
    D --> E["One phone or version:<br/>capture problem"]
    D --> F["One document or country:<br/>new design"]
    D --> G["Failed checks in groups:<br/>attack"]
    D --> H["Everywhere:<br/>model or settings"]
    style C fill:#10b98126,stroke:#10b981
```

The average score often stays the same while something breaks in a corner. Look at the lowest 5% and at segments.

## Test yourself every day

Send **known cases** through the live system: a genuine test ID, a printed photo, a video on a screen, a test name from a sanctions list. If the printed photo passes, you know within hours and not after the next audit.

## When something happens

1. Who gets the alarm, day and night?
2. What can they do at once: block a version, switch a vendor, raise the review share, stop a country?
3. Which cases since the start of the problem have to be checked again?
4. Whom do you have to inform: management, bank partners, regulator?

Write the answers down before you need them.

!!! success "Key takeaways"
    - Watch decisions and scores by segment, not only servers.
    - Known test cases every day show whether the checks really work.
    - Prepare the switches and the contact list in advance.

<div class="ek-next" markdown>
[Drift and retraining](../08-ai-ml-techniques/model-drift-retraining.md)
[Analytics and reporting](ekyc-analytics-reporting.md)
[Disaster recovery](../09-infrastructure/disaster-recovery.md)
[Fraud rings](../06-fraud-risk/fraud-rings-organized.md)
</div>
