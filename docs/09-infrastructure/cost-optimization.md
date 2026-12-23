---
description: "Engineers like to save graphics cards. The larger amounts are usually elsewhere: fees for registers and lists, people in manual review, and customers who give up."
---

# Cost

Engineers like to save graphics cards. The larger amounts are usually elsewhere: fees for registers and lists, people in manual review, and customers who give up. Start with a complete list before you optimize one line.

## An example

<figure class="ek-chart" markdown>
![Cost of one check in the example: data sources 0.35, fixed costs 0.20, manual review 0.12, storage and messages 0.03, computing 0.02, together 0.72](../assets/images/cost-per-check-light.svg#only-light)
![Cost of one check in the example: data sources 0.35, fixed costs 0.20, manual review 0.12, storage and messages 0.03, computing 0.02, together 0.72](../assets/images/cost-per-check-dark.svg#only-dark)
<figcaption>Invented values for 100,000 checks per month. Fixed costs are 20,000 per month, and 8% of the cases need a review that costs 1.50.</figcaption>
</figure>

Halving the computing cost saves 0.01 per check. Halving the review rate saves 0.06. Your numbers will differ, the method stays the same. The page about [unit economics](../11-business-strategy/unit-economics.md) continues with this example.

## What saves money, in this order

1. **Check cheap things first.** A blurred photo, an expired card or a known fraudulent device should end before a paid lookup starts.
2. **Fewer tries.** Each failed attempt costs almost as much as a good one. Guide better.
3. **Fewer manual reviews,** by better evidence instead of looser limits.
4. **Ask registers only when needed,** and only once. Keep the answer as long as it is valid and allowed.
5. **Negotiate volume prices** for data sources, and compare a second supplier.
6. **Delete early.** Videos and failed attempts take the most space.
7. **Use computers better:** [batches, 8-bit models](../08-ai-ml-techniques/model-optimization-quantization.md), fewer machines at night.

## What must not be cut

- Liveness and capture integrity, because one successful fraud can cost more than thousands of checks
- Evidence and logs that the law requires
- Reviewers for unclear cases
- Reserve for the busiest hour

## Keep it visible

Calculate **cost per approved customer** every month, by country and product. Tag every machine and service with its purpose. Set alarms for spending, because an endless loop calling a paid register can become expensive over a weekend.

!!! success "Key takeaways"
    - List all costs first. Computing is often the smallest.
    - Order of checks, fewer tries and fewer reviews save the most.
    - Measure per approved customer, not per call.

<div class="ek-next" markdown>
[Unit economics](../11-business-strategy/unit-economics.md)
[Fraud economics](../06-fraud-risk/fraud-economics-roi.md)
[GPU sizing](gpu-infrastructure.md)
[Conversion](../05-onboarding-workflow/conversion-optimization.md)
</div>
