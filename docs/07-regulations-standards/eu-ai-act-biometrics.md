---
description: "The EU AI Act (Regulation (EU) 2024/1689) sorts AI systems by risk."
---

# EU AI Act and biometrics

The **EU AI Act** (Regulation (EU) 2024/1689) sorts AI systems by risk. For eKYC the key question is simple: does the system **confirm** one claimed identity, or does it **search** for a person among many?

## Where eKYC functions fall

<div class="ek-outcomes">
<div class="ek-outcome ek-outcome--ok"><span class="ek-outcome__title">Not high-risk by this list</span><p><strong>1:1 verification.</strong> Comparing a selfie with the person's own ID photo to confirm who they are. The law excludes it from the biometric high-risk list.</p></div>
<div class="ek-outcome ek-outcome--warn"><span class="ek-outcome__title">High-risk</span><p><strong>Remote identification</strong> of people in a crowd or database without their active part, sorting people by sensitive traits, and emotion recognition.</p></div>
<div class="ek-outcome ek-outcome--bad"><span class="ek-outcome__title">Forbidden</span><p><strong>Building face databases by mass scraping</strong> from the internet or CCTV, guessing race, religion or politics from biometrics, live identification in public by police, with narrow exceptions.</p></div>
</div>

| eKYC function | Likely position |
|---------------|-----------------|
| Selfie against ID photo (1:1) | Excluded from the high-risk list |
| Liveness, injection and deepfake detection | Security functions, not listed |
| Fraud detection | Excluded from the credit scoring entry |
| Reading documents (OCR) | Not listed |
| Duplicate search (1:N) with the customer taking part | Unclear, because the definition speaks of people without active involvement. Get legal advice |
| Credit scoring of people | **High-risk** |
| Guessing age or emotion from the face | Check carefully. Emotion recognition is high-risk |

"Not high-risk" does not mean "no rules". GDPR still applies in full, and the face remains [special category data](gdpr-ekyc.md).

## When the rules start

<ol class="ek-timeline">
<li><b>1 Aug 2024</b><span>The act enters into force.</span></li>
<li><b>2 Feb 2025</b><span>Prohibitions apply, including the ban on scraping faces.</span></li>
<li><b>2 Aug 2026</b><span>Transparency duties apply.</span></li>
<li class="ek-timeline__next"><b>2 Dec 2027</b><span>Duties for the listed high-risk systems, including remote identification and credit scoring.</span></li>
<li class="ek-timeline__next"><b>2 Aug 2028</b><span>Duties for AI in regulated products.</span></li>
</ol>

The last two dates were moved by an amendment in July 2026, Regulation (EU) 2026/1744. Older articles still name August 2026 and 2027.

## If your system is high-risk

You need a risk management system, good and representative data, technical documentation, logs, clear instructions, human oversight, tested accuracy and security, a conformity assessment and registration. For most systems the provider carries out the assessment itself. For biometric systems an outside body is needed when harmonized standards are not fully applied.

## What to do now

1. List every AI function and write down its purpose in one sentence.
2. Mark anything that searches many people, scores credit or reads emotions.
3. Check where your **training faces** come from. Scraped datasets are a legal risk.
4. Keep test results by group, even where the act does not demand it. Customers and data protection authorities ask for them.

!!! success "Key takeaways"
    - 1:1 face verification is excluded from the high-risk biometric list.
    - Remote 1:N identification is high-risk, with duties from December 2027.
    - Scraping faces from the internet to build a database is forbidden already.
    - GDPR applies in every case.

<p class="ek-sources" markdown="span">**Sources:** [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), Article 5 and Annex III, and [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj). Checked in December 2026.</p>

<div class="ek-next" markdown>
[GDPR](gdpr-ekyc.md)
[Explaining decisions](algorithmic-accountability.md)
[Fairness and bias](../02-biometrics-face/biometric-fairness-bias.md)
[Duplicate search](../02-biometrics-face/face-deduplication.md)
</div>
