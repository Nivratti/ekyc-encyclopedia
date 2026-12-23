---
description: "Unit economics answers a simple question: do we earn or lose money with each check? For a provider it decides about the price, for a bank about build or buy."
---

# Unit economics

**Unit economics** answers a simple question: do we earn or lose money with each check? For a provider it decides about the price, for a bank about build or buy. All numbers on this page are **invented** and continue the example from the [cost](../09-infrastructure/cost-optimization.md) page.

## Cost of one check

```
cost per check = data + review rate × cost per review + storage + computing
                 + fixed costs ÷ number of checks
```

| Part | Example | Kind |
|------|---------|------|
| Registers and watchlists | 0.35 | Per check |
| Manual review: 8% × 1.50 | 0.12 | Per check |
| Storage and messages | 0.03 | Per check |
| Computing | 0.02 | Per check |
| Team, licenses, audits: 20,000 per month ÷ 100,000 checks | 0.20 | Fixed |
| **Total** | **0.72** | |

Only 85% of the checks end with an approved customer. So one **approved customer** costs 0.72 ÷ 0.85 = **0.85**.

## Volume changes everything

<figure class="ek-chart" markdown>
![Cost of one check at four volumes. With 20,000 checks per month it is 1.52 and above the price of 1.10. With 50,000 it is 0.92, with 100,000 it is 0.72, with 500,000 it is 0.56](../assets/images/cost-by-volume-light.svg#only-light)
![Cost of one check at four volumes. With 20,000 checks per month it is 1.52 and above the price of 1.10. With 50,000 it is 0.92, with 100,000 it is 0.72, with 500,000 it is 0.56](../assets/images/cost-by-volume-dark.svg#only-dark)
<figcaption>The fixed costs are shared by more checks. The other costs remain.</figcaption>
</figure>

At a price of 1.10 each check contributes 1.10 − 0.52 = 0.58 to the fixed costs. The break-even is 20,000 ÷ 0.58 = about **34,500 checks per month**.

## Which lever is strongest?

Effect on the profit per check in this example:

| Change | Effect |
|--------|--------|
| Price falls by 10% | −0.11 |
| Cheaper data source, 0.35 → 0.25 | +0.10 |
| Volume doubles from 100,000 to 200,000 | +0.10 |
| Review rate halves, 8% → 4% | +0.06 |
| Computing costs halve | +0.01 |

A discount of 10% costs more than every technical improvement in the table brings. Therefore sales and engineering should look at the same numbers.

## Do it properly

1. Separate **per check** and **fixed**. This is where most calculations go wrong.
2. Calculate per country and customer. An average hides one customer who loses money every day.
3. Count free retries, tests and support.
4. Include the cost of errors: refunds, fraud you must pay for, reviews.
5. Update it every quarter with real invoices.

!!! success "Key takeaways"
    - Data and reviews usually cost more than computing.
    - Know the volume at which you start to earn.
    - Calculate per approved customer and per country.

<div class="ek-next" markdown>
[Cost](../09-infrastructure/cost-optimization.md)
[Pricing models](ekyc-pricing-models.md)
[ROI](roi-ekyc-implementation.md)
[Fraud economics](../06-fraud-risk/fraud-economics-roi.md)
</div>
