---
description: "Singpass is Singapore's national digital identity. Myinfo shares verified personal data from government sources when the user agrees."
---

# Singapore: Singpass and Myinfo

**Singpass** is Singapore's national digital identity. **Myinfo** shares verified personal data from government sources when the user agrees. Together they let a bank open an account without a single document photo.

## How it works

```mermaid
sequenceDiagram
    participant C as Customer
    participant B as Bank app
    participant S as Singpass
    participant G as Government data
    C->>B: Apply with Singpass
    B->>S: Request for selected data
    S->>C: Shows the bank and the data items
    C->>S: Confirms in the Singpass app
    S->>G: Collects the data
    G-->>S: Verified data
    S-->>B: Signed and encrypted data
    B->>B: Screening, risk, decision
    B-->>C: Account open
```

## What a bank can receive

| Group | Examples |
|-------|----------|
| **Person** | Name, birth date, nationality, ID number |
| **Contact** | Registered address, mobile number |
| **Income** | Tax assessment, contributions to the provident fund |
| **Property, vehicles, family** | Where the product needs it and the user agrees |

**Myinfo business** does the same for companies, with data on directors and shareholders.

## Other parts of Singpass

- **Face verification:** compares a live face with the government's photo, for services with a higher risk
- **Digital identity card** in the app
- **Digital signature**

## Why it works so well

1. Almost every adult resident uses Singpass, so banks could rely on it early.
2. The data comes from the source and is current.
3. One clear consent screen replaces a long form.
4. The financial regulator said openly that banks may use it.

## Limits

- It covers citizens, permanent residents and holders of long-term passes. Visitors need another way.
- Banks still do [screening](../01-identity-verification/sanctions-screening.md), risk assessment and monitoring.
- Criminals attack the **account holder**: phishing for logins, or paying people for their access. Banks added checks on the device and cooling-off periods.
- The model needs good registers and high trust in the state. It cannot simply be copied.

!!! success "Key takeaways"
    - Verified data from the source replaces documents.
    - Consent is clear and limited to selected items.
    - The remaining risk is the takeover or sale of the digital identity.

<div class="ek-next" markdown>
[Reusable KYC](reusable-kyc.md)
[Digital identity](digital-identity-overview.md)
[Government services](../10-case-studies/government-digital-services.md)
[Account takeover](../06-fraud-risk/account-takeover.md)
</div>
