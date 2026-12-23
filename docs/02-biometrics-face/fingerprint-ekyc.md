---
description: "Fingerprints are accurate and well understood, but they need a sensor that the checking party trusts."
---

# Fingerprint in eKYC

Fingerprints are accurate and well understood, but they need a sensor that the checking party trusts. That is why they play a role in **Aadhaar**, at agents, in branches and at borders, and hardly any role in remote onboarding on the customer's own phone.

## Where it is used

| Place | How it works |
|-------|--------------|
| **Aadhaar authentication and e-KYC** | A registered device captures the finger, encrypts it and sends it to UIDAI for comparison |
| **Aadhaar Enabled Payment System** | Cash withdrawal at an agent with Aadhaar number and finger |
| **Passports and visas** | Fingerprints in the chip or a visa database, readable only for authorities |
| **Phone unlock** | Proves that the phone's owner is present, nothing about identity |

!!! note "The sensor in the phone is not an identity check"
    Your app only learns "the finger is registered on this phone". It never receives the fingerprint and cannot compare it with an ID.

## Strengths and weak points

| Strength | Weak point |
|----------|------------|
| Ten fingers, very different between people | Worn or dry skin: manual workers, older people |
| Mature standards for images and templates | Needs a sensor, and contact with it |
| Fast comparison, also in huge databases | Copies from silicone or glue |

## Fraud with copied fingers

In India criminals made silicone copies from fingerprints in leaked documents, for example property papers, and withdrew cash at agents. The countermeasures show what matters everywhere:

- **Registered devices** that sign and encrypt the capture inside the sensor (level L1)
- **Liveness for fingers,** in the sensor and in UIDAI's own check
- **Biometric lock:** customers can lock their Aadhaar biometrics in the app
- **An alternative:** iris or face when the finger does not work

!!! success "Key takeaways"
    - Good for supervised places with certified sensors.
    - Fingerprints need liveness detection too.
    - Always offer a second method, because some people have no readable fingerprints.

<div class="ek-next" markdown>
[India Stack](../04-digital-identity/india-stack.md)
[Iris](iris-recognition.md)
[Biometrics overview](biometrics-overview.md)
[Aadhaar at scale](../10-case-studies/india-aadhaar-ekyc-scale.md)
</div>
