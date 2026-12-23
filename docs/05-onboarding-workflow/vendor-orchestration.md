---
description: "Orchestration means that your own rules decide which vendor checks which customer. It protects against outages and lets you use the best tool for each country."
---

# Several vendors

**Orchestration** means that your own rules decide which vendor checks which customer. It protects against outages and lets you use the best tool for each country. Used carelessly, it also opens a gap for fraud.

## Good reasons

| Pattern | How it works | Benefit |
|---------|--------------|---------|
| **By country or document** | Vendor A for India, vendor B for Europe | Better coverage |
| **By function** | One for documents, one for faces, one for screening | Specialists |
| **Backup** | Second vendor when the first one is **down** | Availability |
| **Comparison** | A small share goes to both, only one decides | Facts for the next contract |
| **Two opinions** | Both must agree for risky cases | Security |

## The trap: "try until somebody says yes"

A so-called waterfall sends a **rejected** customer to the next vendor. Approval rates rise, and so does the chance for attackers. With a 1% chance to fool each vendor, and independent errors:

| Setup | Attacker gets through | Honest customers rejected (3% each) |
|-------|-----------------------|--------------------------------------|
| One vendor | 1.0% | 3.0% |
| Two, **one** yes is enough | 2.0% | 0.1% |
| Three, **one** yes is enough | 3.0% | almost 0% |
| Two, **both** must say yes | 0.01% | 5.9% |

A second vendor is fine after a **technical** failure or an "unclear". After a clear "no", the result must stay a "no" until better evidence or a person changes it.

## What you need for it

- **One common result format.** Every vendor names and scales things differently. Never compare scores of two vendors directly.
- **Own thresholds per vendor,** set with your own test data.
- **One place for consent and data protection:** which vendor got which data?
- **Monitoring by vendor, country and document.**
- **A test switch.** A backup that was never used will not work on the day you need it. Send a little real traffic to it all the time.

Ready-made platforms exist, for example Alloy. For two or three vendors, a small service of your own is often enough.

!!! success "Key takeaways"
    - Route by strength, switch on failure, compare with facts.
    - Do not ask the next vendor after a clear rejection.
    - A backup only counts when it runs every day.

<div class="ek-next" markdown>
[Decision engine](decision-engine-architecture.md)
[Multi-vendor integration](../10-case-studies/multi-vendor-integration.md)
[Benchmarking vendors](../10-case-studies/ekyc-benchmarking.md)
[Retry and fallback](retry-fallback-strategies.md)
</div>
