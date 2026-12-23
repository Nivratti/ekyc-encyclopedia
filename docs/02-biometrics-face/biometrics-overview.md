---
description: "Biometrics recognize people by their body or behavior: a face, a fingerprint, an iris, a voice."
---

# Biometrics overview

**Biometrics** recognize people by their body or behavior: a face, a fingerprint, an iris, a voice. In eKYC they answer one question that documents cannot: does this ID belong to the person who is using it?

## How every biometric system works

<ol class="ek-flow ek-flow--numbered">
<li><strong>Capture</strong>A sensor records the face, finger or voice.</li>
<li><strong>Extract</strong>Software turns it into a template, a compact description in numbers.</li>
<li><strong>Compare</strong>Two templates produce a similarity score.</li>
<li><strong>Decide</strong>A threshold turns the score into yes or no.</li>
</ol>

The result is always a probability, never a certainty. That is the main difference from a password.

## Two very different tasks

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--ok"><span class="ek-outcome__title">Verification (1:1)</span><p><strong>"Are you who you say you are?"</strong> One selfie is compared with one ID photo. This is the core of eKYC.</p></div>
<div class="ek-outcome ek-outcome--warn"><span class="ek-outcome__title">Identification (1:N)</span><p><strong>"Who is this?"</strong> One face is compared with a whole database. Used to find duplicates. Harder, and more strictly regulated.</p></div>
</div>

## The main types

| Type | Sensor | Works remotely? | Role in eKYC |
|------|--------|-----------------|--------------|
| **[Face](face-biometrics-in-ekyc.md)** | Any phone camera | Yes | The standard, because every ID has a photo |
| **[Fingerprint](fingerprint-ekyc.md)** | Contact sensor | Only with a certified device | Aadhaar, agents, border control |
| **[Iris](iris-recognition.md)** | Infrared camera | No, needs special hardware | Aadhaar, border control |
| **[Voice](voice-biometrics.md)** | Microphone | Yes | Call centers. Weak against cloned voices |
| **[Behavior](behavioral-biometrics.md)** | Phone sensors | Yes | Fraud signal in the background |

## Three facts to remember

1. **A face is not a secret.** Photos of almost everyone are online. Security comes from proving that a live person is present, not from hiding the face.
2. **It cannot be changed.** A leaked template stays leaked, so it needs [special protection](../07-regulations-standards/biometric-data-protection.md).
3. **Accuracy differs between people.** Age, skin tone, light and camera all matter. [Test each group](biometric-fairness-bias.md).

!!! success "Key takeaways"
    - Biometrics link a person to an identity, with a probability.
    - Face is the standard for remote checks, because the ID photo is already there.
    - 1:1 verification and 1:N identification are different tasks with different risks.
    - Without liveness detection, a biometric match proves little.

<div class="ek-next" markdown>
[Face biometrics in eKYC](face-biometrics-in-ekyc.md)
[Error rates explained](biometric-performance-metrics.md)
[Face liveness](face-liveness-detection-overview.md)
[Protecting biometric data](../07-regulations-standards/biometric-data-protection.md)
</div>
