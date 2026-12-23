---
title: eKYC Encyclopedia
hide: [navigation, toc]
---

<section class="ek-hero" markdown>
<div class="ek-hero__text" markdown>
<p class="ek-hero__eyebrow">More than 200 articles · plain language</p>
<h1>eKYC <span>Encyclopedia</span></h1>
<p class="ek-hero__lead">How do you know who is on the other side of the screen? This reference explains electronic identity checks from the first idea to the running system: documents, faces, fraud, laws, engineering and business.</p>
<div class="ek-actions" markdown="span">
[Start with the basics](00-foundations/what-is-ekyc.md){ .md-button .md-button--primary }
[See a complete check](00-foundations/ekyc-end-to-end-flow.md){ .md-button }
</div>
</div>
<figure class="ek-hero__art" markdown="span">![An ID card and a selfie on a phone lead to a verified identity](assets/images/hero.svg){ width="436" height="332" }</figure>
</section>

<h2 class="ek-section-title" id="how-a-check-works">How a check works</h2>

<ol class="ek-flow ek-flow--numbered">
<li><strong>Document</strong>Is the ID genuine, and what does it say?</li>
<li><strong>Liveness</strong>Is a real person in front of the camera now?</li>
<li><strong>Face match</strong>Is it the person on the ID?</li>
<li><strong>Data</strong>Do registers and watchlists agree?</li>
<li class="ek-flow__accent"><strong>Decision</strong>Approve, ask for more, or stop.</li>
</ol>

Each step answers a different question, and all of them must pass. A perfect face match with a photo of a photo is still fraud.

<h2 class="ek-section-title" id="topics">Topics</h2>

<div class="ek-cards ek-cards--three" markdown>
[:lucide-graduation-cap: **Basics** <span>What KYC and eKYC are, who takes part and where it is used.</span>](00-foundations/index.md){ .ek-card }
[:lucide-scale: **KYC and AML** <span>Due diligence, sanctions, company checks, Video KYC.</span>](01-identity-verification/index.md){ .ek-card }
[:lucide-landmark: **Laws and standards** <span>India, EU and USA, privacy, ISO and NIST.</span>](07-regulations-standards/index.md){ .ek-card }
[:lucide-scan-face: **Biometrics** <span>Face match, liveness, deepfakes, error rates, fairness.</span>](02-biometrics-face/index.md){ .ek-card }
[:lucide-id-card: **Documents** <span>Capture, reading, chips and forgery checks.</span>](03-document-verification/index.md){ .ek-card }
[:lucide-wallet: **Digital ID** <span>Aadhaar, Singpass, the EU wallet and verifiable credentials.</span>](04-digital-identity/index.md){ .ek-card }
[:lucide-route: **Onboarding** <span>Screens, SDK, decisions, retries and manual review.</span>](05-onboarding-workflow/index.md){ .ek-card }
[:lucide-shield-alert: **Fraud** <span>Attack types, signals and a layered defense.</span>](06-fraud-risk/index.md){ .ek-card }
[:lucide-server: **Engineering** <span>Architecture, security, performance and operation.</span>](09-infrastructure/index.md){ .ek-card }
[:lucide-brain-circuit: **Machine learning** <span>Training, testing and running the models.</span>](08-ai-ml-techniques/index.md){ .ek-card }
[:lucide-chart-column: **Business** <span>Market, prices, build or buy, selling.</span>](11-business-strategy/index.md){ .ek-card }
[:lucide-map: **Case studies** <span>Industries, regions and delivery.</span>](10-case-studies/index.md){ .ek-card }
</div>

<h2 class="ek-section-title" id="reading-paths">Reading paths</h2>

| You are | Read these first |
|---------|------------------|
| **New to the topic** | [What is KYC](00-foundations/what-is-kyc.md), [What is eKYC](00-foundations/what-is-ekyc.md), [Glossary](00-foundations/glossary.md) |
| **A developer** | [End-to-end flow](00-foundations/ekyc-end-to-end-flow.md), [API design](05-onboarding-workflow/api-design-ekyc.md), [System architecture](09-infrastructure/ekyc-system-architecture.md) |
| **Working on models** | [Error rates explained](02-biometrics-face/biometric-performance-metrics.md), [Thresholds](02-biometrics-face/face-matching-thresholds.md), [Evaluation method](08-ai-ml-techniques/evaluation-methodology.md) |
| **In compliance** | [Customer due diligence](01-identity-verification/cdd-customer-due-diligence.md), [eKYC rules by country](01-identity-verification/ekyc-electronic-kyc-deep-dive.md), [Audit logs](09-infrastructure/audit-logging-compliance.md) |
| **Fighting fraud** | [Identity fraud](06-fraud-risk/identity-fraud-overview.md), [Injection attacks](02-biometrics-face/injection-attack.md), [Prevention framework](06-fraud-risk/fraud-prevention-framework.md) |
| **Choosing a vendor** | [Vendor landscape](00-foundations/ekyc-vendor-landscape.md), [Benchmarking vendors](10-case-studies/ekyc-benchmarking.md), [Build or buy](11-business-strategy/build-vs-buy.md) |

!!! note "Please check before you rely on it"
    Laws, limits and dates change. The main legal dates and figures were last checked in **December 2026**. The pages are written for learning and are not legal advice. Found a mistake? [Open an issue](https://github.com/Nivratti/ekyc-encyclopedia/issues).
