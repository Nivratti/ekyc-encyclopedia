---
description: "NIST SP 800-63 tells US federal agencies how to verify and log in people online. Many companies outside government use it too, because it is precise and free."
---

# NIST SP 800-63 - digital identity guidelines

**NIST SP 800-63** tells US federal agencies how to verify and log in people online. Many companies outside government use it too, because it is precise and free. Revision 4 became final in **July 2025** and replaces revision 3.

## Three separate questions

| Volume | Question | Levels |
|--------|----------|--------|
| **63A** | How sure are we who this person is? | IAL1, IAL2, IAL3 |
| **63B** | How sure are we that the same person logs in again? | AAL1, AAL2, AAL3 |
| **63C** | Can we trust a login that comes from another service? | FAL1, FAL2, FAL3 |

eKYC belongs to the first question. A strong login says nothing about how well the person was checked at the start.

## Identity assurance levels in revision 4

| Level | What it requires | Remote without staff? |
|-------|------------------|-----------------------|
| **IAL1** | Basic identity data, checked against reliable sources | Yes |
| **IAL2** | More and stronger evidence, plus proof that it belongs to this person | Yes |
| **IAL3** | A trained agent on site, and a biometric sample is collected | No |

!!! warning "IAL1 has changed"
    In revision 3, IAL1 meant "no proofing". In revision 4 it is a real check. Old comparison tables are wrong on this point.

A typical remote eKYC with ID document, liveness and face match aims at IAL2. It only reaches it when every requirement is met, not because the steps look similar.

## Numbers for remote biometric checks

| Requirement | Value |
|-------------|-------|
| False match rate, 1:1 | 1 in 10,000 or better |
| False non-match rate, 1:1 | 1 in 100 or better |
| False hits in a duplicate search | 1 in 1,000 or better |
| Any group compared with everyone | At most 25% worse, with one fixed threshold |
| Successful presentation attacks (IAPAR) | Below 7%, tested with ISO/IEC 30107-3 |
| Automated document checks | At most 10% false accepts and 10% false rejects |

## New protections

Revision 4 also requires technical controls against **virtual cameras, emulators and jailbroken devices**, and analysis of images for manipulation. Knowledge questions such as "which street did you live on in 2015?" are no longer allowed as proof of identity.

!!! success "Key takeaways"
    - Revision 4 is final since July 2025, and IAL1 now means real proofing.
    - It gives concrete numbers that are useful even outside the USA.
    - Liveness, injection defense and fairness are all part of the requirements.

<p class="ek-sources" markdown="span">**Source:** [NIST SP 800-63A-4](https://pages.nist.gov/800-63-4/sp800-63a.html), sections 3.11 to 3.14</p>

<div class="ek-next" markdown>
[Assurance levels](../04-digital-identity/identity-assurance-levels.md)
[Matching and thresholds](../02-biometrics-face/face-matching-thresholds.md)
[ISO/IEC 30107](iso-30107-overview.md)
[USA - BSA, CIP, CDD](usa-bsa-cip-cdd.md)
</div>
