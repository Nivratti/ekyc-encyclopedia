---
description: "Identity fraud means using a false or stolen identity to get money, services or access."
---

# Identity fraud

**Identity fraud** means using a false or stolen identity to get money, services or access. For an eKYC system the first question is not "is this document fake?" but "what kind of attacker is this?", because each kind needs another defense.

## Four kinds

| Kind | Who is it? | Example | What stops it |
|------|-----------|---------|----------------|
| **Stolen identity** | A stranger with someone else's data or ID | A lost ID card and a photo from social media | [Liveness](../02-biometrics-face/face-liveness-detection-overview.md), face match, chip |
| **Invented identity** | Nobody. A mix of real and made-up data | [Synthetic identity](synthetic-identity-fraud.md) with a clean credit history | Registers, duplicate search, links |
| **Lies about oneself** | A real person | False income, hidden debts, no plan to pay back | Income data, credit checks |
| **Rented or sold identity** | A real person who lets others use the account | [Money mule](money-mule-detection.md) | Monitoring after opening |

The last two pass **every** identity check, because the identity is genuine.

## How an attack meets the eKYC flow

| Step | Attack | Control |
|------|--------|---------|
| **Data** | Bought from a leak | Compare all fields with a register, not only the number |
| **Document** | Edited, printed, generated | [Forensics](../03-document-verification/document-forensics-overview.md), chip, signed code |
| **Selfie** | Photo, screen, mask | Liveness |
| **Camera** | Virtual camera, deepfake | [Injection detection](../02-biometrics-face/injection-attack.md) |
| **Many accounts** | Same person, many names | [Duplicate search](../02-biometrics-face/face-deduplication.md), device links |
| **After opening** | Account sold or taken over | [Monitoring](../01-identity-verification/kyt-know-your-transaction.md), new selfie before risky actions |

## About the big numbers

Reports name losses in the billions, and they rarely agree. Some count attempts, others losses. Some include card fraud, others scams in which the customer pays. Before you use a number, ask who counted what, in which country and in which year.

Your **own** numbers are more useful: attempts per 1,000 applications, confirmed fraud after 90 days, loss per case. Start collecting them on the first day.

!!! success "Key takeaways"
    - Name the attacker first, then choose the control.
    - Genuine people can be part of the fraud.
    - The moment after onboarding matters as much as the check itself.

<div class="ek-next" markdown>
[Prevention framework](fraud-prevention-framework.md)
[Synthetic identities](synthetic-identity-fraud.md)
[Money mules](money-mule-detection.md)
[Account takeover](account-takeover.md)
</div>
