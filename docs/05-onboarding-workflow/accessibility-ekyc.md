---
description: "An identity check decides who gets a bank account, a phone or a benefit. If blind people or people with a tremor cannot complete it, they are shut out of daily life."
---

# Accessibility

An identity check decides who gets a bank account, a phone or a benefit. If blind people or people with a tremor cannot complete it, they are shut out of daily life. In many countries that is illegal, and everywhere it is avoidable.

## Who struggles with what

| Situation | Problem | What helps |
|-----------|---------|------------|
| **Blind or low vision** | Cannot see frame or hints | Voice guidance, vibration, automatic capture, screen reader support |
| **Tremor or limited movement** | Blur, head turns impossible | Several frames, passive liveness, no time pressure |
| **Changed or injured face, eye conditions** | Liveness or match fails, "blink" impossible | No blink requirement, human decision |
| **Deaf or hard of hearing** | Video call | Text chat, sign language, captions |
| **Learning difficulties, little reading** | Long texts | Simple words, pictures, voice |
| **Older people** | Small buttons, short limits | Large elements, more time, a phone number |
| **No smartphone** | Cannot start | Branch, agent, a helper with consent |

## What the law says

| Place | Rule |
|-------|------|
| **EU** | The **European Accessibility Act** applies to banking services for consumers since 28 June 2025 |
| **India** | In April 2025 the Supreme Court ruled that digital KYC must be accessible, after cases of blind people and survivors of acid attacks. The RBI adapted its rules in August 2025: no rejection without a human decision, and liveness checks that do not exclude |
| **USA** | Disability law applies to banks, and courts use the WCAG guidelines as a measure |

The common technical measure is **WCAG 2.2, level AA**.

## Design rules

1. Offer **voice guidance** for camera steps: "Move the phone a little to the left. Hold still. Done."
2. Never require **one** specific movement. Offer another task or passive liveness.
3. Allow **more time,** or no limit at all.
4. Show a visible way to a **person** on every screen, not only after three failures.
5. Make sure that automatic systems do not read assistive technology as fraud.
6. Do not ask for a medical proof. "I need another way" is enough.

## Test with real people

Automatic tools find missing labels. They do not find out whether a blind person can photograph an ID card. Test with people who use a screen reader, who have a tremor, who are over 75. Pay them for their time, and measure completion for this group separately.

!!! success "Key takeaways"
    - Another way to verify is a requirement, not a favor.
    - Voice guidance and automatic capture help everybody.
    - Every rejection of a person with a disability needs a human decision.

<div class="ek-next" markdown>
[UX best practices](ekyc-ux-best-practices.md)
[Active vs passive liveness](../02-biometrics-face/active-vs-passive-liveness.md)
[Channels](multi-channel-onboarding.md)
[Fairness and bias](../02-biometrics-face/biometric-fairness-bias.md)
</div>
