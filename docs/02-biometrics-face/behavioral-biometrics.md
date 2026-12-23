---
description: "Behavioral biometrics looks at how a person uses a device: typing rhythm, swipes, the way the phone is held."
---

# Behavioral biometrics

**Behavioral biometrics** looks at how a person uses a device: typing rhythm, swipes, the way the phone is held. It runs in the background and never asks the user for anything. It is a fraud signal rather than proof of identity.

## What is measured

| Signal | Shows |
|--------|-------|
| **Typing** | Rhythm, corrections, pasted text |
| **Touch** | Swipe length, speed, pressure |
| **Motion** | Whether the phone is in a hand, on a table or not a real phone |
| **Mouse** | Smooth curves of a person, straight lines of a script |
| **Navigation** | Hesitation, jumping between fields, repeated paths |

## Where it helps

**During onboarding** there is no history yet, so you compare with **typical** customers and typical fraudsters:

- Forms filled in seconds, or with the same rhythm a hundred times
- A person who pastes their own birth date, but types a stranger's address fluently
- A phone that never moves, a sign of an emulator or a phone farm

**After onboarding** you compare with the **same** customer:

- A new way of typing after a login from a new device
- Long pauses and small mouse movements during a call, as in remote-control scams

## Limits

- It takes several sessions to learn a customer.
- Injury, a new phone or walking change the pattern.
- **Assistive technology looks unusual.** A screen reader or switch control must not lead to a rejection.
- Password managers and autofill paste data. That is normal behavior.

Use it to decide whether to ask for more, not to refuse. Tell users in the privacy notice, keep the raw signals only for a short time, and check whether your use counts as biometric data in your country.

!!! success "Key takeaways"
    - A quiet signal in the background, strongest after onboarding.
    - Useful for finding bots, emulators and remote control.
    - Leads to a step-up check, never directly to a rejection.

<div class="ek-next" markdown>
[Behavioral analytics](../06-fraud-risk/behavioral-analytics-fraud.md)
[Device intelligence](../06-fraud-risk/device-intelligence.md)
[Account takeover](../06-fraud-risk/account-takeover.md)
</div>
