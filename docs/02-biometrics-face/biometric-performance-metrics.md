---
description: "Every biometric system makes two kinds of mistakes: it accepts the wrong person, or it rejects the right one."
---

# Error rates explained

Every biometric system makes two kinds of mistakes: it accepts the wrong person, or it rejects the right one. The terms differ for face matching, for liveness and for database search, but the idea is always the same.

## All terms on one page

| Task | Lets the wrong one in | Keeps the right one out |
|------|-----------------------|-------------------------|
| **Comparing two faces** | False match rate (**FMR**) | False non-match rate (**FNMR**) |
| **A whole attempt by a user** | False accept rate (**FAR**) | False reject rate (**FRR**) |
| **Liveness detection** | Attack error rate (**APCER**) | Genuine error rate (**BPCER**) |
| **Search in a database** | False alarm rate (**FPIR**) | Miss rate (**FNIR**) |

Lower is better for all of them, and lowering one raises the other.

<figure class="ek-chart" markdown>
![Two overlapping score curves cut by a threshold. The overlap on each side is one kind of error](../assets/images/score-threshold-light.svg#only-light)
![Two overlapping score curves cut by a threshold. The overlap on each side is one kind of error](../assets/images/score-threshold-dark.svg#only-dark)
<figcaption>Illustration. Moving the threshold to the right accepts fewer impostors and rejects more genuine users.</figcaption>
</figure>

## FMR or FAR?

FMR looks at one comparison of two usable photos. FAR looks at the whole attempt, including photos that could not be used at all. With a failure-to-acquire rate (**FTA**) and one try per person:

```
FAR = FMR × (1 - FTA)
FRR = FTA + FNMR × (1 - FTA)
```

**Example:** FMR 0.01%, FNMR 2%, and 3% of selfies are unusable. Then FRR = 3% + 2% × 97% = **4.9%**. Vendors who report only the 2% leave out more than half of the rejected customers.

## Liveness: always the worst attack

**APCER** is calculated **for each type of attack** separately. The reported value is the worst one, not the average.

| Attack | Attempts | Accepted | APCER |
|--------|----------|----------|-------|
| Printed photo | 200 | 0 | 0% |
| Phone screen | 200 | 2 | 1% |
| Paper mask | 200 | 14 | **7%** |
| **Reported APCER** | | | **7%** |

The average would be 2.7% and hide the problem. The number **ACER**, the mean of APCER and BPCER, has the same weakness. It is common in research papers but not part of ISO/IEC 30107-3.

**IAPAR** measures the full system: how often does an attack pass liveness **and** face match? NIST uses this one.

## Always read rates in pairs

"FRR 1%" says nothing without the FAR at the same threshold. Good reports write: *FNMR 1.2% at FMR 1 in 100,000*. The **equal error rate (EER)** is one number for the point where both are equal. It helps to compare models, but no product runs there.

## How many tests are enough?

Zero errors do not mean a zero error rate:

<figure class="ek-chart" markdown>
![Bars show the highest true error rate that still fits with zero observed errors: 5.8% for 50 tests, 2% for 150, 1% for 300, 0.3% for 1,000, 0.1% for 3,000](../assets/images/zero-errors-light.svg#only-light)
![Bars show the highest true error rate that still fits with zero observed errors: 5.8% for 50 tests, 2% for 150, 1% for 300, 0.3% for 1,000, 0.1% for 3,000](../assets/images/zero-errors-dark.svg#only-dark)
<figcaption>The "rule of three": with 0 errors in n independent tests, the true rate can still be up to about 3 / n.</figcaption>
</figure>

A report with 0 of 150 attacks accepted proves an APCER below about 2%, not 0%. The tests also have to be independent: 100 photos of one person are not 100 people.

!!! success "Key takeaways"
    - Two errors, always reported together at one threshold.
    - For liveness, look at the worst attack type, not at an average.
    - Count unusable photos, because customers experience them as a rejection.
    - Small tests can only support modest claims.

<div class="ek-next" markdown>
[Matching and thresholds](face-matching-thresholds.md)
[PAD testing](iso-30107-pad-testing.md)
[NIST FRTE](nist-frvt.md)
[Evaluation method](../08-ai-ml-techniques/evaluation-methodology.md)
</div>
