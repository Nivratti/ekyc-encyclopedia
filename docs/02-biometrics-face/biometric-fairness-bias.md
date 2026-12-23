---
description: "A biometric system is fair when it works about equally well for everyone. Many do not."
---

# Fairness and bias

A biometric system is fair when it works about equally well for everyone. Many do not. The first step is to understand **which** error is higher for a group, because the two errors harm people in opposite ways.

## Two errors, two kinds of harm

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--bad"><span class="ek-outcome__title">More false matches</span><p>Strangers from the same group are confused with each other. A stolen ID is easier to use, so members of this group are <strong>less protected against impostors</strong>.</p></div>
<div class="ek-outcome ek-outcome--warn"><span class="ek-outcome__title">More false rejections</span><p>The right person is turned away. Members of this group are <strong>excluded</strong>, must retry, or have to visit a branch.</p></div>
</div>

## What tests have shown

NIST tested 189 algorithms in 2019 and found for 1:1 matching:

- **False matches** differed strongly, often by a factor of 10 to 100 between groups. Many algorithms had higher rates for people from East Asia and Africa, for women, and for children and older adults.
- **False rejections** differed much less, usually by a factor below 3. Poor light on dark skin was one reason.
- **The spread between algorithms is huge.** The most accurate ones had small differences. Some developed in Asia did not show the gap for East Asian faces, which points to training data as a cause.

Newer reports still find differences, so the question for a vendor is not "is there bias?" but "how large is it, and where?".

Liveness and quality checks can be unfair as well. A brightness rule may reject dark skin, a head-turn task may exclude people with limited movement.

## How to measure it

1. Choose groups that matter for your customers: age, sex, skin tone, region, document type.
2. Collect enough people in **each** group. With 100 people you cannot see an error rate of 1%.
3. Use **one threshold** for all, the one you will really use.
4. Calculate FMR, FNMR, APCER and BPCER per group.
5. Compare the **worst group with the overall value**.

| Reference | Limit or method |
|-----------|-----------------|
| **NIST SP 800-63A-4** | No group more than 25% worse than the overall population, at one fixed threshold |
| **ISO/IEC 19795-10:2024** | How to plan, measure and report differences between groups |

## How to reduce it

| Action | Effect |
|--------|--------|
| More and better training data for the weak group | Attacks the cause |
| Better capture: light, exposure, guidance | Helps false rejections at once |
| Set the one threshold so that the **worst group** still meets the false match target | Protects everyone |
| Offer another way to verify | Limits the harm of the remaining errors |
| Test again after every model change | Differences return silently |

!!! warning "Do not use a separate threshold for each ethnic group"
    You would have to guess a person's ethnicity from the face, which is a sensitive and often forbidden kind of processing, and you would treat people differently by design. Fix the model or the capture, and keep one threshold.

!!! success "Key takeaways"
    - Say which error is higher. More false matches means less protection, not more rejection.
    - One threshold for all, chosen for the worst group.
    - Report the worst group, not only the average.

<p class="ek-sources" markdown="span">**Sources:** NIST IR 8280 (2019) and [NIST demographics page](https://pages.nist.gov/frvt/html/frvt_demographics.html), [NIST SP 800-63A-4](https://pages.nist.gov/800-63-4/sp800-63a.html), section 3.11.</p>

<div class="ek-next" markdown>
[Error rates explained](biometric-performance-metrics.md)
[Accessibility](../05-onboarding-workflow/accessibility-ekyc.md)
[Explaining decisions](../07-regulations-standards/algorithmic-accountability.md)
[NIST FRTE](nist-frvt.md)
</div>
