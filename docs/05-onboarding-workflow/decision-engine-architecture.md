---
description: "The decision engine turns many results into one outcome: approve, review or reject. Its most important property is not intelligence."
---

# Decision engine

The **decision engine** turns many results into one outcome: approve, review or reject. Its most important property is not intelligence. It is that every decision can be explained a year later.

## Gates first, score second

```mermaid
graph TD
    A["All results"] --> B{"Every mandatory<br/>check passed?"}
    B -->|"a clear failure"| R["Reject or stop"]
    B -->|"something unclear"| M["Better evidence<br/>or manual review"]
    B -->|"possible watchlist hit"| C["Compliance"]
    B -->|yes| S["Risk score from device,<br/>data, behavior, product"]
    S -->|low| OK["Approve"]
    S -->|medium| L["Approve with limits<br/>or ask for more"]
    S -->|high| M
    style OK fill:#10b98126,stroke:#10b981
    style L fill:#10b98126,stroke:#10b981
    style M fill:#f59e0b26,stroke:#f59e0b
    style C fill:#f59e0b26,stroke:#f59e0b
    style R fill:#f43f5e26,stroke:#f43f5e
```

!!! danger "Why a weighted average is dangerous"
    Liveness 10, face match 98, document 95, register 100, sanctions 100, device 100: the average is 84 and looks good. But a liveness of 10 means that somebody held up a photo. **A failed mandatory check must stop the case, whatever the other results are.**

## Which rules belong where

| Kind | Examples | Who owns it |
|------|----------|-------------|
| **Mandatory checks** | Liveness, face match, document valid, sanctions | Compliance and security |
| **Risk rules** | New device, many attempts, unusual combination | Fraud team |
| **Product rules** | Minimum age, accepted countries, limits | Business |
| **Routing** | Which review team, which second method | Operations |

A possible sanctions hit is a **question** for compliance, not an automatic rejection. A customer from a [grey-listed country](../07-regulations-standards/fatf-mutual-evaluations.md) gets a higher risk value, not automatically an enhanced check.

## Rules or model?

Use rules for everything the law requires and everything you have to explain in one sentence. A model can rank the remaining risk. Turn its output into a few bands, and record the main reasons.

## Store with every decision

- all check results with scores and thresholds
- versions of rules, models and watchlists
- the rule that decided
- person, time and reason for manual decisions
- the message sent to the customer

## Changing a rule safely

1. Write the change and its reason. A second person approves it.
2. Replay it on last month's cases: who would be decided differently?
3. Run it silently next to the old rule.
4. Switch on for a small share, then for all.
5. Keep the old version ready.

!!! success "Key takeaways"
    - Mandatory checks are gates. Only the rest can be a score.
    - "Unclear" is a normal result with its own path.
    - Version everything, and replay before you change.

<div class="ek-next" markdown>
[Manual review](manual-review-workflow.md)
[Risk scoring](../06-fraud-risk/risk-scoring-engines.md)
[Explaining decisions](../07-regulations-standards/algorithmic-accountability.md)
[Retry and fallback](retry-fallback-strategies.md)
</div>
