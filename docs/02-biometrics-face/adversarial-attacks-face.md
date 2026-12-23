---
description: "An adversarial attack changes an input on purpose so that a neural network makes a mistake, while a person sees nothing unusual."
---

# Adversarial attacks

An **adversarial attack** changes an input on purpose so that a neural network makes a mistake, while a person sees nothing unusual. In eKYC it can target the face match, the liveness check or the face detector.

## Goals

| Goal | Target | Effect |
|------|--------|--------|
| **Impersonation** | Face match | The attacker's photo gets a high score against the victim |
| **Evasion** | Duplicate search, watchlist | The own face is no longer found |
| **Passing liveness** | Liveness model | A fake is rated as live |
| **Hiding** | Face detector | No face is found at all |

## Digital and physical

| | Digital noise | Physical object |
|---|---------------|-----------------|
| **How** | Tiny changes of pixel values | Printed glasses, stickers, make-up |
| **Needs** | A way to [inject](injection-attack.md) the image | Only the normal camera |
| **Survives** | Often destroyed by resizing and compression | Must work at every angle and light |
| **Knowledge needed** | Access to the model or many test queries | The same, plus careful production |

In practice, photos, screens and injected deepfakes are cheaper and more common. Adversarial attacks become relevant when an attacker can try very often or has a copy of your model.

## Defense

1. **Limit tries.** Without feedback and with few attempts, an attacker cannot optimize.
2. **Do not return raw scores** to the client. A pass or a neutral message is enough.
3. **Block injection.** It removes the digital variant.
4. **Protect the model file.** A model inside an app can be extracted and attacked offline. Decide on the server with a different model.
5. **Use several different models.** One pattern rarely fools all of them.
6. **Train with attacks.** It helps against known methods and may cost some accuracy.
7. **Look for the obvious:** unusual glasses, patterns on the face, stickers.

Simple input filters such as JPEG compression stop only simple attacks. Do not count on them.

!!! success "Key takeaways"
    - The attack needs many tries or your model. Deny both.
    - Digital noise needs injection. Physical patterns do not.
    - Hidden scores, few attempts and a server decision remove most of the risk.

<div class="ek-next" markdown>
[Injection attacks](injection-attack.md)
[Duplicate search](face-deduplication.md)
[Security architecture](../09-infrastructure/security-architecture.md)
[AI arms race](../11-business-strategy/ai-arms-race-strategy.md)
</div>
