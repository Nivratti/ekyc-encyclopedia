---
description: "No control stops every kind of fraud. A good defense has several different layers, so that an attack has to pass all of them, and it puts the cheap ones first."
---

# Prevention framework

No control stops every kind of fraud. A good defense has several **different** layers, so that an attack has to pass all of them, and it puts the cheap ones first.

## Three layers

<ol class="ek-flow ek-flow--numbered">
<li><strong>Before the check</strong>Device, network, phone, speed. Invisible, cheap, stops automation.</li>
<li><strong>During the check</strong>Document, liveness, capture integrity, face match, registers, duplicates.</li>
<li><strong>After opening</strong>Payments, behavior, links, step-up checks, reviews.</li>
</ol>

## Which layer catches what

| Attack | Before | During | After |
|--------|--------|--------|-------|
| **Bots** | **Main defense** | Limits | |
| **Stolen ID with photo or screen** | Helps | **Liveness** | |
| **Deepfake by injection** | Helps | **Capture integrity** | |
| **Forged document** | | **Chip, register, forensics** | |
| **Synthetic identity** | Helps | **Register, duplicates** | Links |
| **Fraud ring** | Helps | Duplicates | **Links** |
| **Money mule** | | Passes | **Payments, behavior** |
| **Account takeover** | Device | | **Step-up check** |
| **Scam victim** | | Passes | **Warnings, payment delay** |

Look at the empty fields. A company that invests only in the second column has no answer to mules, takeovers and scams.

## Building it

1. **List your attacks** with frequency and loss. Start with the three most expensive ones.
2. **Find the gaps** in the table above.
3. **Prefer independent controls.** Two liveness models from one vendor fail together.
4. **Make each layer switchable,** so that you can react within hours.
5. **Measure each control:** what did it stop that others missed? How many honest people did it hurt?
6. **Attack yourself** twice a year, and after every large change.

## Organization

Fraud, compliance, product and support see different parts of the same attack. A short weekly meeting with the new cases of all four finds more than another tool.

!!! success "Key takeaways"
    - Different layers, cheap ones first.
    - Mules, takeovers and scams need defense after opening.
    - Judge each control by what it alone stops.

<div class="ek-next" markdown>
[Identity fraud](identity-fraud-overview.md)
[Risk scoring](risk-scoring-engines.md)
[Fraud economics](fraud-economics-roi.md)
[Decision engine](../05-onboarding-workflow/decision-engine-architecture.md)
</div>
