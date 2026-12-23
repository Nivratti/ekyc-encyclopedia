---
description: "Customer due diligence (CDD) is the standard set of checks a regulated business performs on every customer: who are they, who owns them, what do they want to do, and does it still make sense later?"
---

# Customer due diligence (CDD)

**Customer due diligence (CDD)** is the standard set of checks a regulated business performs on every customer: who are they, who owns them, what do they want to do, and does it still make sense later? The depth depends on the risk.

## Three levels

```mermaid
graph LR
    A["Risk assessment"] --> B{"Risk level"}
    B -->|Proven low| C["Simplified (SDD)<br/>fewer or later checks"]
    B -->|Normal| D["Standard (CDD)<br/>the default"]
    B -->|High| E["Enhanced (EDD)<br/>more evidence, senior approval"]
    style C fill:#10b98126,stroke:#10b981
    style D fill:#6366f126,stroke:#6366f1
    style E fill:#f43f5e26,stroke:#f43f5e
```

Read more about [simplified](sdd-simplified-due-diligence.md) and [enhanced](edd-enhanced-due-diligence.md) due diligence.

## What CDD covers

| Element | The question | How eKYC answers it |
|---------|--------------|---------------------|
| **Identify and verify the customer** | Is this person or company who it claims to be? | Document, face and register checks |
| **Beneficial owner** | Who really owns or controls it? | [Ownership checks](ubo-ultimate-beneficial-owner.md) |
| **Purpose** | Why do they want this account, and what will they do with it? | Short questions during onboarding |
| **Ongoing monitoring** | Does the activity still fit the picture? | [Transaction monitoring](kyt-know-your-transaction.md) and [re-KYC](re-kyc-periodic-reverification.md) |

These four elements come from FATF Recommendation 10 and appear in almost every national law.

## When it is required

- **Before or while** a business relationship starts
- **For one-off transactions above a limit:** €15,000 under current EU rules, €10,000 under the EU regulation from July 2027, ₹50,000 in India
- **When there is any suspicion** of money laundering or terrorism financing, whatever the amount
- **When earlier information looks wrong**
- **For existing customers,** when their situation changes and at regular intervals

## The process

<ol class="ek-flow ek-flow--numbered">
<li><strong>Collect</strong>ID, selfie, contact details, purpose, expected activity.</li>
<li><strong>Verify</strong>Document, face, registers, sanctions and PEP lists.</li>
<li><strong>Assess</strong>Risk from customer, country, product and channel.</li>
<li><strong>Decide</strong>Set the level, the limits and the next review date.</li>
</ol>

If CDD cannot be completed, do not open the account or carry out the transaction, end the relationship where the law requires it, and consider a suspicious transaction report.

## Common mistakes

- Treating CDD as finished once the account is open
- Copying the customer's answer about purpose without checking whether it is plausible
- Giving every customer the same risk level
- Letting an exemption switch off checks even though something looks suspicious

!!! success "Key takeaways"
    - CDD has four elements: identity, ownership, purpose and ongoing monitoring.
    - Risk decides the depth. Suspicion always overrides an exemption.
    - Record why you chose the level, not only the level.

<div class="ek-next" markdown>
[KYC in depth](kyc-know-your-customer.md)
[Enhanced due diligence](edd-enhanced-due-diligence.md)
[Beneficial owners](ubo-ultimate-beneficial-owner.md)
[Re-KYC](re-kyc-periodic-reverification.md)
</div>
