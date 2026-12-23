---
description: "A roadmap for an eKYC product has two sources: what customers need next, and dates that are fixed by law."
---

# Product roadmap

A roadmap for an eKYC product has two sources: what customers need next, and **dates that are fixed by law**. The second group is easy to plan and surprisingly often forgotten.

## Fixed dates

<ol class="ek-timeline">
<li class="ek-timeline__next"><b>Dec 2026</b><span><strong>EU:</strong> states must offer the digital identity wallet. Some will be late.</span></li>
<li class="ek-timeline__next"><b>1 Apr 2027</b><span><strong>Japan:</strong> photos of IDs are no longer accepted for remote customers. Chips are needed.</span></li>
<li class="ek-timeline__next"><b>13 May 2027</b><span><strong>India:</strong> main duties of the DPDP Act, such as notice, consent and breach reports.</span></li>
<li class="ek-timeline__next"><b>10 Jul 2027</b><span><strong>EU:</strong> common anti-money laundering rules for all states.</span></li>
<li class="ek-timeline__next"><b>2 Dec 2027</b><span><strong>EU:</strong> duties for high-risk AI. A 1:1 face check of a customer is not in this group.</span></li>
<li class="ek-timeline__next"><b>Dec 2027</b><span><strong>EU:</strong> banks and others must accept the wallet.</span></li>
</ol>

Dates can still move. Check them every quarter.

## What to work on now

| Topic | Why now | Page |
|-------|---------|------|
| **Injection detection** with a test report | Deepfakes come through the data stream, not in front of the camera | [Injection attacks](../02-biometrics-face/injection-attack.md) |
| **Chip reading** | Strongest proof without a state service. Required in more countries | [NFC chips](../03-document-verification/nfc-chip-reading.md) |
| **Wallets and signed data** | Dates above | [Identity wallets](../04-digital-identity/identity-wallets.md) |
| **New selfie for risky actions** | Accounts are taken over after onboarding | [Account takeover](../06-fraud-risk/account-takeover.md) |
| **Results by group** | Buyers and guidelines ask for error rates by age, sex and skin tone | [Fairness and bias](../02-biometrics-face/biometric-fairness-bias.md) |

## Stages of a product

<ol class="ek-flow ek-flow--numbered">
<li><strong>One thing that works</strong>One country, one document or liveness only. Two paying customers.</li>
<li><strong>Complete check</strong>Document, face, screening, simple review tool. Lab report.</li>
<li><strong>Reliable service</strong>Monitoring, second region, updates within days.</li>
<li><strong>Platform</strong>Rules, partners, several countries, life after onboarding.</li>
</ol>

Go to the next stage when customers push, not when the calendar says so.

## How to choose

For each idea write down: how many customers ask for it, what they would pay, which risk it removes and how long it takes. Keep about a fifth of the time free for new attacks, because they never appear in the plan. And remove something for every large thing you add.

!!! success "Key takeaways"
    - Put legal dates into the plan first.
    - Injection detection, chips and signed data are the topics for 2027.
    - Reserve time for attacks that nobody expects.

<div class="ek-next" markdown>
[Future trends](../00-foundations/ekyc-future-trends.md)
[EU AML rules](../07-regulations-standards/eu-aml-regulations.md)
[AI arms race](ai-arms-race-strategy.md)
[Platform or point solution](platform-vs-point-solution.md)
</div>
