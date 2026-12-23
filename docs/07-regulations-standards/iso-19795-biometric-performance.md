---
description: "ISO/IEC 19795 describes how to test a biometric system and how to report the result, so that two test reports can be compared. It does not say what a good result is."
---

# ISO/IEC 19795 - testing biometric accuracy

**ISO/IEC 19795** describes how to test a biometric system and how to report the result, so that two test reports can be compared. It does not say what a good result is.

## The parts

| Part | Topic |
|------|-------|
| **1** | Principles: test design, sample sizes, error rates, reporting (2021) |
| **2** | Technology and scenario tests in a laboratory |
| **4** | Do systems of different vendors work together? |
| **5** | Access control |
| **6** | Operational tests with real users |
| **7** | Matching on a chip card |
| **9** | Mobile devices |
| **10** | Differences between groups of people (2024) |

## Three kinds of test

<ol class="ek-flow">
<li><strong>Technology test</strong>Algorithm against a fixed set of images. Repeatable, but without capture.</li>
<li><strong>Scenario test</strong>Real people use the full system in a controlled room.</li>
<li><strong>Operational test</strong>The real system with real customers.</li>
</ol>

An excellent technology test does not guarantee a good operational result. Light, phones and habits are missing in the first one.

## The terms

| Term | Meaning |
|------|---------|
| **FMR, FNMR** | Errors of one comparison |
| **FAR, FRR** | Errors of a whole attempt, including failed captures |
| **FTA** | Failure to acquire: no usable image |
| **FTE** | Failure to enroll: the person cannot be registered |
| **FPIR, FNIR** | Errors of a search in a database |

See [error rates explained](../02-biometrics-face/biometric-performance-metrics.md) for formulas and examples.

## Reading a report

- Which part of the standard was followed, and which kind of test was it?
- How many different people, not only how many images?
- At which threshold, and is it the one you will use?
- Were failed captures counted or quietly removed?
- Are results shown by age, sex and skin tone?

!!! success "Key takeaways"
    - The standard makes tests comparable. It has no pass mark.
    - Ask for scenario or operational results, not only algorithm results.
    - Part 10 from 2024 is the reference for fairness tests.

<div class="ek-next" markdown>
[Error rates explained](../02-biometrics-face/biometric-performance-metrics.md)
[NIST FRTE](../02-biometrics-face/nist-frvt.md)
[ISO/IEC 30107](iso-30107-overview.md)
[Fairness and bias](../02-biometrics-face/biometric-fairness-bias.md)
</div>
