---
description: "Two forces shape the next years of eKYC: identities become digital and signed, and attacks become cheap and automated."
---

# Future trends

Two forces shape the next years of eKYC: identities become digital and signed, and attacks become cheap and automated. Dates that are already fixed in law are a better guide than predictions.

## Dates that are already set

<ol class="ek-timeline">
<li><b>Aug 2026</b><span>EU AI Act <strong>transparency duties</strong> apply, for example for deepfakes and emotion recognition.</span></li>
<li class="ek-timeline__next"><b>End of 2026</b><span>EU member states have to offer a <strong>European Digital Identity Wallet</strong>. Some will be a little late.</span></li>
<li class="ek-timeline__next"><b>Apr 2027</b><span>Japan ends remote ID checks based on <strong>photos of documents</strong>. Chip reading or the digital certificate takes over.</span></li>
<li class="ek-timeline__next"><b>May 2027</b><span>Main duties of India's <strong>data protection rules</strong> start.</span></li>
<li class="ek-timeline__next"><b>Jul 2027</b><span>The <strong>EU Anti-Money Laundering Regulation</strong> applies directly in all member states.</span></li>
<li class="ek-timeline__next"><b>Dec 2027</b><span>EU banks and similar firms must <strong>accept the wallet</strong>. AI Act duties for listed <strong>high-risk systems</strong> start.</span></li>
</ol>

## Trends worth planning for

### Signed data replaces photos

A chip or wallet credential carries a digital signature, so there is no picture to forge. Document photos remain for people and countries without them. Expect to support both for many years. See [identity wallets](../04-digital-identity/identity-wallets.md).

### Attacks move behind the camera

Generated faces and voices are cheap, and tools that feed them into an app are for sale. The defense moves from judging the picture to proving where the picture came from: device attestation, signed capture and [injection detection](../02-biometrics-face/injection-attack.md). New test standards for injection attacks make this measurable.

### Verify once, reuse later

Central KYC registers, wallets and bank identities let a customer skip repeated checks. The open questions are liability and freshness: who pays when a reused identity was wrong? See [reusable KYC](../04-digital-identity/reusable-kyc.md).

### Large models read documents

Vision-language models can read unknown layouts without training for each one. They also invent text that is not there, so numbers, dates and MRZ fields still need [validation rules](../03-document-verification/ocr-pipeline-id-documents.md).

### More happens on the phone

Quality checks and face detection already run on the device. Final decisions stay on the server, because an attacker controls the phone. See [on-device processing](../02-biometrics-face/on-device-biometric-processing.md).

### From one gate to continuous trust

Device, behavior and transaction signals after onboarding matter as much as the first check. Mule accounts pass onboarding with real documents.

## What to do now

| If you are | Start with |
|------------|------------|
| **A bank in the EU** | Wallet acceptance and AMLR gap analysis |
| **A business in India** | Consent and data mapping for the DPDP Rules, offline Aadhaar options |
| **An eKYC vendor** | Chip and wallet support, injection testing |
| **Any team** | A plan for the day your liveness check is bypassed |

!!! success "Key takeaways"
    - Plan around fixed legal dates, not predictions.
    - Identity evidence moves from pictures to signatures.
    - Proving where a video came from becomes as important as judging what it shows.

<p class="ek-sources" markdown="span">**Sources:** [Regulation (EU) 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj), [Regulation (EU) 2024/1624](https://eur-lex.europa.eu/eli/reg/2024/1624/oj), [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj), India DPDP Rules 2025, [Japan's rule change](https://www.biometricupdate.com/202506/japan-tightens-rules-for-remote-bank-account-openings-mandates-ic-chip-based-idv). Checked in December 2026.</p>

<div class="ek-next" markdown>
[EU AI Act](../07-regulations-standards/eu-ai-act-biometrics.md)
[EUDI Wallet](../04-digital-identity/eidas-eu-digital-identity.md)
[AI arms race](../11-business-strategy/ai-arms-race-strategy.md)
[Product roadmap](../11-business-strategy/ekyc-product-roadmap.md)
</div>
