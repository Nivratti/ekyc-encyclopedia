---
description: "An A/B test gives two random groups of customers two versions and compares the results. It is the best way to improve texts and screens."
---

# A/B testing

An **A/B test** gives two random groups of customers two versions and compares the results. It is the best way to improve texts and screens. For security settings it is the wrong tool.

## What to test live and what not

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--ok"><span class="ek-outcome__title">Good for a live test</span><p>Wording, order of steps, help pictures, button or automatic capture, time of the camera request, waiting screen.</p></div>
<div class="ek-outcome ek-outcome--bad"><span class="ek-outcome__title">Not in a live test</span><p>Match and liveness thresholds, skipping checks, weaker document rules. Nobody may be the group with less protection.</p></div>
</div>

Test thresholds with **recorded and labeled data** instead: genuine customers and known attacks. You see both error rates at once, and nobody gets hurt. Afterwards run the new setting silently next to the old one before you switch.

## How many customers do you need?

The number depends on how small the difference is that you want to see:

| Question | Customers per group |
|----------|---------------------|
| Completion rises from 80% to 85% | about 900 |
| Completion rises from 80% to 82% | about 6,000 |
| Fraud rises from 0.10% to 0.15% | about 78,000 |

(80% power, 5% significance.) The last row shows the problem: a normal test is far too small to notice that a change lets more fraud in. Watch fraud separately and for months.

## Doing it right

1. Write down the question, the main number and the length **before** you start.
2. Divide by customer, not by session. Nobody should see both versions.
3. Run whole weeks. Weekends are different.
4. Do not stop at the first good day. Early peeks produce false winners.
5. Check groups: a version can be better on average and worse for older people.
6. Look at the whole path. More finished photos are useless if more cases go to review.

!!! success "Key takeaways"
    - Test words and screens live, thresholds offline.
    - Small improvements need thousands of customers.
    - Fraud is too rare for a short test.

<div class="ek-next" markdown>
[Conversion](conversion-optimization.md)
[Evaluation method](../08-ai-ml-techniques/evaluation-methodology.md)
[Matching and thresholds](../02-biometrics-face/face-matching-thresholds.md)
</div>
