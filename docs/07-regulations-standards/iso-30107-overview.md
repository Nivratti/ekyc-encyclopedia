---
description: "ISO/IEC 30107 defines how to describe and test presentation attack detection (PAD), the technical name for liveness detection."
---

# ISO/IEC 30107 - testing liveness detection

**ISO/IEC 30107** defines how to describe and test **presentation attack detection (PAD)**, the technical name for liveness detection. This page explains what the standard means for contracts and compliance. The [test method](../02-biometrics-face/iso-30107-pad-testing.md) has its own page.

## The parts

| Part | Content |
|------|---------|
| **1** | Terms and concepts |
| **2** | Data formats |
| **3** | How to test and report (current edition 2023) |
| **4** | Profile for mobile devices |

## What it does and does not say

| It does | It does not |
|---------|-------------|
| Define the error rates APCER, BPCER and IAPAR | Set a pass mark |
| Describe how a test has to be reported | Define "Level 1, 2 or 3". Those belong to [iBeta](../02-biometrics-face/ibeta-certification.md) |
| Cover fakes shown **to** the camera | Cover video injected **behind** the camera. That is CEN/TS 18099 |
| Apply to face, fingerprint, iris and others | Issue certificates |

So "ISO 30107 certified" is not precise. Ask instead: which laboratory, which part, which attack types, which error rates, which product version, which date?

## Who asks for it

- **NIST SP 800-63A-4** requires testing against part 3 and an attack success rate (IAPAR) below 7% for remote proofing in the USA.
- **ETSI TS 119 461** asks for PAD tests in European identity proofing.
- **Banks and governments** name it in tenders worldwide.

!!! success "Key takeaways"
    - A test method, not a quality seal.
    - Levels and pass marks come from laboratories and buyers.
    - Injection attacks need a separate test.

<div class="ek-next" markdown>
[PAD testing in detail](../02-biometrics-face/iso-30107-pad-testing.md)
[iBeta PAD testing](../02-biometrics-face/ibeta-certification.md)
[Injection attacks](../02-biometrics-face/injection-attack.md)
[NIST SP 800-63](nist-sp-800-63.md)
</div>
