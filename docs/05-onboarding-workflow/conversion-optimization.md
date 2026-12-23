---
description: "Conversion is the share of people who start the check and finish it successfully. Every lost customer costs money."
---

# Conversion

**Conversion** is the share of people who start the check and finish it successfully. Every lost customer costs money. But conversion alone is a dangerous goal: the easiest way to raise it is to let fraudsters in.

## Losses multiply

A flow with five steps, each of which loses only 5% of the people:

```
0.95 × 0.95 × 0.95 × 0.95 × 0.95 = 77%
```

Almost a quarter is gone, although each step looks fine. With 2% loss per step it would be 90%. So remove steps first, then improve the worst one.

## Find the leak

| Place | Typical reason | What helps |
|-------|----------------|------------|
| **First screen** | Surprise, no ID at hand | Say early what is needed, send a link for later |
| **Camera permission** | No explanation | Explain before the system asks |
| **Document photo** | Glare, unknown document | Live hints, wider document support |
| **Selfie** | Unclear instruction, poor light | Passive liveness, simple words |
| **Waiting** | Nobody knows how long | Show progress, notify later |
| **Rejection** | Honest customers rejected | Second method, human review |

Split every number by phone model, app version, document, language and age. The average hides the leak. A single phone model with a broken camera setting can cost more than any design flaw.

## Good and bad levers

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--ok"><span class="ek-outcome__title">Raise conversion safely</span><p>Fewer fields, better guidance, automatic capture, reading instead of typing, chip or e-ID, quick review, a second way.</p></div>
<div class="ek-outcome ek-outcome--bad"><span class="ek-outcome__title">Raise conversion by lowering security</span><p>Lower match or liveness thresholds, accepting blurred photos, unlimited retries, skipping checks at busy times.</p></div>
</div>

## Two numbers on one page

Always show these two together:

- **Genuine completion:** share of honest applicants who get through
- **Fraud found later:** accounts closed for fraud within 90 days, per 1,000 opened

If the first rises and the second stays flat, the change was good. If both rise, you opened the door.

!!! success "Key takeaways"
    - Small losses multiply. Remove steps.
    - Look at segments, not at the average.
    - Never report conversion without fraud.

<div class="ek-next" markdown>
[UX best practices](ekyc-ux-best-practices.md)
[A/B testing](ab-testing-ekyc.md)
[Analytics and reporting](ekyc-analytics-reporting.md)
[Fraud economics](../06-fraud-risk/fraud-economics-roi.md)
</div>
