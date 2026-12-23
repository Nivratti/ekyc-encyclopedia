---
description: "The US standards institute NIST tests face algorithms on millions of real photos that no developer has seen. It is the best-known independent comparison."
---

# NIST FRTE (formerly FRVT)

The US standards institute **NIST** tests face algorithms on millions of real photos that no developer has seen. It is the best-known independent comparison. In 2023 the program **FRVT** was split into **FRTE**, which measures recognition, and **FATE**, which analyzes images. Many documents still use the old name.

## What is tested

| Track | Question | Main number |
|-------|----------|-------------|
| **FRTE 1:1** | Are these two photos the same person? | False non-match rate at a fixed false match rate |
| **FRTE 1:N** | Who is this, in a gallery of millions? | Misses at a fixed rate of false alarms |
| **Demographics** | Do errors differ by sex, age and country of birth? | Ratio between groups |
| **FATE Quality** | Can software predict poor photos? | |
| **FATE PAD** | Can software detect fakes in a single image or video? | Miss rate by attack type |
| **FATE MORPH** | Can software detect two faces blended into one photo? | |
| **FATE Age** | How well does software estimate age? | |

MORPH is about **face morphing**, a passport fraud, and not about aging. The name is easily confused with the MORPH dataset.

## How good are the best?

In mid-2026 the best algorithms missed about **0.14%** of genuine pairs when a visa photo was compared with a border photo, and about **0.06%** for two visa photos. The false match rate was fixed at 1 in a million.

Two warnings before you use such numbers:

- **The photos are good.** Visa and border photos are frontal and large. A selfie against a printed ID card is harder, so expect clearly more errors.
- **The best are close together.** Differences of a few hundredths of a percent do not decide your project. Capture and document quality do.

## How it works

1. Developers send a compiled library, free of charge.
2. NIST runs it on its own computers with secret data.
3. Results appear in public tables, updated several times a year.

## Reading a vendor claim

| Claim | Ask |
|-------|-----|
| "Top 10 at NIST" | In which track, on which photos, at which date? |
| "99.9% accurate" | At which false match rate? |
| "NIST certified" | There is no NIST certificate. NIST publishes measurements |
| "Our NIST algorithm" | Is the same version inside the product you buy? |

!!! success "Key takeaways"
    - FRTE and FATE replaced the name FRVT in 2023.
    - Compare algorithms on the photo type closest to yours, at a fixed false match rate.
    - A place in the table does not replace a test with your own data.

<p class="ek-sources" markdown="span">**Sources:** [NIST FRTE 1:1](https://pages.nist.gov/frvt/html/frvt11.html), [FRTE 1:N](https://pages.nist.gov/frvt/html/frvt1N.html), [demographics](https://pages.nist.gov/frvt/html/frvt_demographics.html), [Biometric Update, August 2026](https://www.biometricupdate.com/202608/nist-frte-11-shows-facial-verification-accuracy-converging).</p>

<div class="ek-next" markdown>
[Error rates explained](biometric-performance-metrics.md)
[Fairness and bias](biometric-fairness-bias.md)
[ISO/IEC 19795](../07-regulations-standards/iso-19795-biometric-performance.md)
[Benchmarking vendors](../10-case-studies/ekyc-benchmarking.md)
</div>
