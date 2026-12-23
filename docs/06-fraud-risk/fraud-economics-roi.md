---
description: "Fraud prevention is an investment. It saves losses, and it costs money, time and honest customers."
---

# Fraud economics

Fraud prevention is an investment. It saves losses, and it costs money, time and honest customers. This page shows how to calculate whether a control is worth it, with a complete example.

## Three costs, not one

<ol class="ek-flow">
<li><strong>Fraud that gets through</strong>Lost money, investigation, refunds, trouble with partners.</li>
<li><strong>The control</strong>Fees, reviewers, development.</li>
<li><strong>Honest people turned away</strong>Lost business and anger. The most forgotten cost.</li>
</ol>

The best setting is where the **sum** is lowest, and not where fraud is zero.

## Worked example

All inputs are **invented**. Replace them with your own.

| Input | Value |
|-------|-------|
| Applications per year | 100,000 |
| Fraud attempts | 1% (1,000) |
| Loss per successful fraud | 800 |
| Stopped today | 60% |
| Stopped with the new control | 90% |
| Price of the new control | 0.50 per application |
| Extra reviews | 2% of honest applicants, 5 each |
| Extra wrong rejections | 0.3% of honest applicants, 100 lost margin each |

| Result | Calculation | Amount |
|--------|-------------|--------|
| **Additional fraud stopped** | 1,000 × (90% − 60%) × 800 | **+240,000** |
| Price of the control | 100,000 × 0.50 | −50,000 |
| Reviews | 99,000 × 2% × 5 | −9,900 |
| Honest customers lost | 99,000 × 0.3% × 100 | −29,700 |
| **Net benefit per year** | | **+150,400** |

The control pays off as long as more than about **0.37%** of the applications are fraud attempts. Below that it costs more than it saves.

## When to review, when to reject?

With the same numbers, a review costs 5 and a missed fraud 800. A review is worth it as soon as the fraud risk of a case is above 5 / 800 = **0.6%**. A rejection costs 100 when it is wrong, so it only makes sense above 100 / (100 + 800) = **11%**. That is why unclear cases belong in review and not in rejection.

## Be careful with big factors

You will read "every dollar of fraud costs four dollars". Such factors come from surveys, often by companies that sell fraud tools, and mix very different businesses. Count your own investigation, refunds and lost partners.

Some costs do not fit into a formula: a fine, a lost license, trust. Treat them as **limits** that must not be crossed, not as an amount in the calculation.

!!! success "Key takeaways"
    - Add up fraud, control and lost customers.
    - Compare with what your current controls already stop.
    - Zero fraud is not the economic optimum. Legal duties apply in any case.

<div class="ek-next" markdown>
[ROI of eKYC](../11-business-strategy/roi-ekyc-implementation.md)
[Unit economics](../11-business-strategy/unit-economics.md)
[Risk scoring](risk-scoring-engines.md)
[Conversion](../05-onboarding-workflow/conversion-optimization.md)
</div>
