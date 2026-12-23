---
description: "Two offers can have the same price per check and still differ by half on the invoice."
---

# Pricing models

Two offers can have the same price per check and still differ by half on the invoice. What matters is **what counts as a check**, what is included, and what happens at small or very large volume.

## The common models

| Model | How it works | Fits |
|-------|--------------|------|
| **Per check** | Fixed price for each started check | Unknown or varying volume |
| **Per result or approved customer** | Retries are included | Buyers who want a predictable cost per customer |
| **Volume steps** | Lower price from certain volumes | Growing customers |
| **Package with minimum** | Monthly fee includes a number of checks | Steady volume |
| **License** | Yearly fee per server, installation or face | On-premise, very large volume |
| **By module** | Liveness, document, screening priced separately | Buyers who combine vendors |

## Compare two offers

**Invented example.** Customers need 1.4 attempts on average.

| | Offer A | Offer B |
|---|---------|---------|
| **Price** | 0.80 per attempt | 1.00 per customer, retries free |
| **Minimum per month** | None | 5,000 |
| **3,000 customers** | 3,000 × 1.4 × 0.80 = **3,360** | Minimum: 5,000 |
| **10,000 customers** | 10,000 × 1.4 × 0.80 = 11,200 | **10,000** |

A is cheaper below about 4,500 customers per month, B above. The higher price per unit wins at higher volume, because it includes the retries.

## Questions about every offer

1. Does a blurred photo count? A canceled session? An outage?
2. Are data sources and lists included or charged in addition?
3. What does manual review cost, and who does it?
4. How long is evidence stored, and what does an export cost?
5. Which price applies when the volume **falls**?
6. Are test environment, support at night and new countries included?

## For sellers

- **Price what the customer values:** approved genuine customers and stopped fraud, not server time.
- Know your [cost per check](unit-economics.md) before you give a discount.
- Do not reward yourself for failures. When you earn more with every retry, the customer will notice sooner or later.
- Offer a small, simple entry price and clear steps. Complicated price lists delay decisions.
- Fix the price for a year, but allow yourself to pass on higher prices of registers.

!!! success "Key takeaways"
    - Define "a check" before you compare prices.
    - Calculate with your real volume and number of attempts.
    - Compare the cost per approved customer.

<div class="ek-next" markdown>
[Unit economics](unit-economics.md)
[Vendor landscape](../00-foundations/ekyc-vendor-landscape.md)
[Benchmarking vendors](../10-case-studies/ekyc-benchmarking.md)
[ROI](roi-ekyc-implementation.md)
</div>
