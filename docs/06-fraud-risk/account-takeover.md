---
description: "In an account takeover the criminal does not open an account. They steal one that has already passed KYC."
---

# Account takeover

In an **account takeover** the criminal does not open an account. They steal one that has already passed KYC. The identity check at the start does not help, unless you repeat a part of it at the right moment.

## How it happens

| Way | What the criminal does |
|-----|------------------------|
| **Reused passwords** | Tries passwords from other leaks automatically |
| **Phishing** | Fake page or message, often "update your KYC" |
| **Phone scam** | Pretends to be the bank and asks for the code, or lets the victim install a remote-control app |
| **SIM swap** | Gets the victim's number on a new SIM and receives the codes |
| **Malware** | Reads messages or controls the phone |
| **Call center** | Convinces staff to change number or email |

Many attacks need the victim's help. Technology alone does not solve that, but it can create a pause.

## The dangerous moments

```mermaid
graph LR
    A["New device<br/>logs in"] --> B["Phone, email or<br/>address changed"]
    B --> C["New payee or<br/>higher limit"]
    C --> D["Money leaves"]
    A -.-> S["Step-up check here"]
    B -.-> S
    C -.-> S
    style S fill:#10b98126,stroke:#10b981
    style D fill:#f43f5e26,stroke:#f43f5e
```

Each step alone is normal. All of them within an hour are not.

## Using eKYC again

A **selfie with liveness, compared with the photo from onboarding,** is a strong step-up check for a new device or a lost password. Rules:

- Compare with the onboarding photo or the chip photo, not with a photo that was changed last week.
- Use the same [injection protection](../02-biometrics-face/injection-attack.md) as at the start. Attackers know this step.
- Wait before large payments after a change of number or device, and inform the customer on the **old** channel.

## More protection

- **Passkeys** or app confirmation instead of codes by SMS
- **SIM change check** with the mobile operator before you trust a code
- **Warnings during a call or remote control:** "Are you on the phone with someone who says they are from the bank?"
- **Easy blocking** by the customer, day and night
- **Training for the call center.** No change of contact data on the strength of knowledge questions

!!! success "Key takeaways"
    - KYC at the start does not protect the account later.
    - Watch the chain: new device, new contact, new payee.
    - A fresh selfie against the original photo is a strong key for recovery.

<div class="ek-next" markdown>
[Behavioral analytics](behavioral-analytics-fraud.md)
[Device intelligence](device-intelligence.md)
[Telecom](../10-case-studies/telecom-kyc.md)
[Voice](../02-biometrics-face/voice-biometrics.md)
</div>
