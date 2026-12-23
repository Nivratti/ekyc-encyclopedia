---
description: "A phone number has become a second identity card. Banks send codes to it, and accounts are recovered with it."
---

# Telecom

A phone number has become a second identity card. Banks send codes to it, and accounts are recovered with it. Whoever gets a SIM card in another person's name can often get the bank account, too. That is why most countries require identification for SIM cards.

## What is special

| | Bank | Telecom |
|---|------|---------|
| **Place** | App | Small shops, millions of them |
| **Value per customer** | High | Low, so the check has to be cheap |
| **Time** | Minutes | The customer stands at the counter |
| **Main fraud** | Money laundering | SIM cards in other people's names, SIM swap |
| **Who checks** | Staff | A dealer who is paid per sale |

The last row is the weak point. The dealer earns more when fewer customers are refused.

## India as an example

- Paper forms ended in **January 2024**. Customers are registered digitally, with Aadhaar e-KYC or with a live photo and the ID captured in an app.
- **Dealers** must be registered and verified themselves.
- Nobody may have more than nine connections. In some regions the limit is six.
- The state searches all subscriber photos for **the same face under different names**, and orders the operators to block the hits after a new check.
- Citizens can see on the *Sanchar Saathi* portal which numbers are registered in their name, and report wrong ones.

The face search is a good example of a [duplicate search](../02-biometrics-face/face-deduplication.md) across a whole country. It works because wrong hits lead to a new verification and not directly to a penalty.

## SIM swap

```mermaid
graph LR
    A["Request for<br/>a new SIM"] --> B{"Same person?<br/>Selfie against<br/>stored photo"}
    B -->|"no"| C["Refuse, inform<br/>on old SIM"]
    B -->|"yes"| D["New SIM, text messages<br/>blocked for a day"]
    D --> E["Banks see the<br/>recent change"]
    style C fill:#f43f5e26,stroke:#f43f5e
    style D fill:#10b98126,stroke:#10b981
```

The pause for text messages is a rule in India. It gives the real owner time to notice, and codes do not reach a thief. Operators in many countries also offer banks a query: "When was this SIM last changed?"

## Checks for the shop

1. The dealer signs in with an own biometric check, on a registered device, at a known place.
2. The customer's photo is taken **live** in the app. Photos of photos are refused.
3. The customer confirms with a code on an existing number, where there is one.
4. Compare dealers every week: number of refusals, repeated faces, odd hours.

!!! success "Key takeaways"
    - A SIM card opens doors far beyond the phone.
    - Check the dealer as carefully as the customer.
    - A pause after a SIM swap stops many bank frauds.

<div class="ek-next" markdown>
[Account takeover](../06-fraud-risk/account-takeover.md)
[Duplicate search](../02-biometrics-face/face-deduplication.md)
[Channels](../05-onboarding-workflow/multi-channel-onboarding.md)
[India - Aadhaar at scale](india-aadhaar-ekyc-scale.md)
</div>
