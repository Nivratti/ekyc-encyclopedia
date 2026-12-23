---
description: "The General Data Protection Regulation (GDPR) applies whenever you process data of people in the EU. eKYC touches its strictest part, because a face used to recognize someone is a special category of data."
---

# GDPR and eKYC

The **General Data Protection Regulation (GDPR)** applies whenever you process data of people in the EU. eKYC touches its strictest part, because a face used to recognize someone is a **special category** of data.

## Two legal grounds, not one

| Question | Article | Typical answer for eKYC |
|----------|---------|-------------------------|
| Why may you process personal data at all? | 6 | Legal obligation, because anti-money laundering law requires the check |
| Why may you process biometric data? | 9 | **Explicit consent**, or a law that allows it for an important public interest |

A legal obligation to check identity does not automatically allow face recognition. Consent must be free, so people need **another way** to complete the check, for example a branch or an e-ID.

## The articles that matter most

| Article | Meaning for eKYC |
|---------|------------------|
| **5** | Collect little, use it for one purpose, delete it on time |
| **13, 14** | Explain who processes what, why, for how long and with whom it is shared |
| **15 to 17** | People can see, correct and in some cases delete their data |
| **22** | A person must be reachable when a machine makes an important decision |
| **25** | Privacy built into the design |
| **28** | Contract with the eKYC vendor as processor |
| **33, 34** | Report a data breach within 72 hours |
| **35** | Impact assessment before you start using biometrics |
| **44 to 49** | Conditions for sending data outside the EU |

## Delete or keep?

Anti-money laundering law says keep, GDPR says delete. Both are right, one after the other:

<ol class="ek-flow">
<li><strong>During the relationship</strong>Keep what the check requires.</li>
<li><strong>Five years after it ends</strong>Keep the KYC evidence, because the law requires it. A deletion request can be refused for these records.</li>
<li><strong>After that</strong>Delete, also in backups, unless another law applies.</li>
</ol>

Data that the law does **not** require, such as extra video frames or data of people who never became customers, has to go much earlier.

## Checklist

1. Write down both legal grounds for each data type.
2. Offer an alternative without biometrics.
3. Do the impact assessment before launch.
4. Sign a processor contract, and list all sub-processors and countries.
5. Set deletion dates in the system, not only in a policy.
6. Do not train models with customer data unless you have a separate legal ground.

## Fines

Up to €10 million or 2% of worldwide turnover for organizational failures, and up to €20 million or 4% for violations of the basic principles or people's rights, whichever is higher.

!!! success "Key takeaways"
    - Biometric data needs a second legal ground on top of the first.
    - Consent is only valid when there is a real alternative.
    - Keep KYC evidence for five years, and delete the rest much earlier.

<p class="ek-sources" markdown="span">**Source:** [Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj)</p>

<div class="ek-next" markdown>
[Protecting biometric data](biometric-data-protection.md)
[EU AI Act](eu-ai-act-biometrics.md)
[Privacy laws worldwide](global-privacy-laws-ekyc.md)
[Explaining decisions](algorithmic-accountability.md)
</div>
