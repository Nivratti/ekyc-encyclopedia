---
description: "Different people need different numbers: operations wants to know what is stuck, compliance what was missed, management what it costs."
---

# Analytics and reporting

Different people need different numbers: operations wants to know what is stuck, compliance what was missed, management what it costs. Most confusion comes from one word with two definitions, so start with those.

## Definitions to agree on

| Number | Definition |
|--------|------------|
| **Completion rate** | Sessions with all evidence submitted / sessions started |
| **Approval rate** | Approved / submitted. By **person**, not by session |
| **Automatic rate** | Decided without a person / all decisions |
| **First-try rate** | Persons approved in their first session / all approved persons |
| **Review rate** | Sent to a person / submitted |
| **False rejection rate** | Rejected persons who were genuine. Estimate it from appeals and random checks |
| **Fraud rate** | Accounts confirmed as fraud within 90 days / accounts opened |

A person who tries three times is **one** person. Counting sessions makes the system look worse and hides repeated attackers.

## Who gets what

| Reader | Question | How often |
|--------|----------|-----------|
| **Operations** | Is something stuck, slow or unusual? | Live |
| **Fraud team** | Which patterns are new? Which accounts belong together? | Daily |
| **Compliance** | Open alerts, reports filed, overdue reviews | Weekly |
| **Model team** | Errors by phone, document and group. Drift | Weekly |
| **Management** | Cost per approved customer, completion, losses | Monthly |
| **Regulator** | Evidence for single cases, statistics on request | When asked |

## Four charts that are enough to start

1. **Steps from start to approval,** with the loss at each step
2. **Approve, review and reject over time,** by country
3. **Reasons for rejection,** the ten most frequent
4. **Fraud found later,** by month of account opening

## Privacy

Reports rarely need names or images. Work with pseudonyms and totals, hide groups with very few people, and limit who can go from a chart to a single case. Results by sex or skin tone need a legal basis and special protection, and are still necessary to find [unfair errors](../02-biometrics-face/biometric-fairness-bias.md).

!!! success "Key takeaways"
    - One written definition for each number.
    - Count persons, not sessions.
    - Show completion and fraud side by side.

<div class="ek-next" markdown>
[Monitoring](ekyc-monitoring-observability.md)
[Conversion](conversion-optimization.md)
[Compliance program](../07-regulations-standards/building-compliance-program.md)
[Unit economics](../11-business-strategy/unit-economics.md)
</div>
