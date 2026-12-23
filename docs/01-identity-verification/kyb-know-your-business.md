---
description: "Know Your Business (KYB) checks a company the way KYC checks a person."
---

# Know Your Business (KYB)

**Know Your Business (KYB)** checks a company the way KYC checks a person. It is harder, because you have to verify the company, the people who run it and the people who really own it.

## What has to be checked

```mermaid
graph TD
    A["Company applies"] --> B["The company<br/>registered, active, licensed"]
    A --> C["The people in charge<br/>directors, signatories"]
    A --> D["The real owners<br/>beneficial owners"]
    A --> E["The business<br/>activity, countries, money flow"]
    B --> F["Screen the company<br/>and every person"]
    C --> F
    D --> F
    E --> F
    F --> G{"Risk decision"}
    style G fill:#6366f126,stroke:#6366f1
```

## Typical evidence

| Document or source | What it proves |
|--------------------|----------------|
| Extract from the company register | The company exists and is active |
| Articles or memorandum of association | Purpose and rules |
| Shareholder register, ownership chart | Who holds the shares |
| Declaration of beneficial owners | Who owns or controls it in the end |
| Board resolution or power of attorney | Who may act for the company |
| Tax registration, licences | It may do this business |
| Accounts | The business is real and has this size |
| KYC of directors, owners and signatories | The people are who they claim to be |

Take register data directly from the register where possible. An uploaded PDF can be edited.

## Follow the ownership chain

Multiply the shares along the chain to find the real holding:

```mermaid
graph TD
    T["Target company"]
    B["Company B<br/>holds 60% of Target"] --> T
    X["Person X<br/>holds 25% of Target"] --> T
    R["Trust T<br/>holds 15% of Target"] --> T
    C["Company C<br/>holds 80% of B"] --> B
    Y["Person Y<br/>holds 20% of B"] --> B
    Z["Person Z<br/>holds 100% of C"] --> C
    style Z fill:#6366f126,stroke:#6366f1
    style X fill:#6366f126,stroke:#6366f1
```

| Person | Calculation | Real holding | Beneficial owner? |
|--------|-------------|--------------|-------------------|
| **Z** | 100% × 80% × 60% | 48% | Yes, everywhere |
| **X** | direct | 25% | Yes where the limit is "25% or more" or lower |
| **Y** | 20% × 60% | 12% | Only with a 10% limit, as in India |
| **Trust T** | direct | 15% | Look behind the trust when it passes the limit |

Ownership is only half of the test. A person who controls the company by other means, for example through voting rights or a contract, is also a beneficial owner. See [beneficial owners](ubo-ultimate-beneficial-owner.md) for the limits in each country.

## Warning signs

- A chain of companies without a business reason
- Nominee directors or an address shared by hundreds of companies
- A new company with very large expected volume
- Owners who change shortly before the application
- A business activity that does not fit the website, the staff or the accounts

!!! success "Key takeaways"
    - KYB covers the company, the people in charge, the owners and the business itself.
    - Follow the chain until you reach a natural person.
    - Use register data directly and compare it with what the customer says.
    - Repeat the check when ownership changes, not only at fixed dates.

<div class="ek-next" markdown>
[Beneficial owners](ubo-ultimate-beneficial-owner.md)
[Enhanced due diligence](edd-enhanced-due-diligence.md)
[Sanctions screening](sanctions-screening.md)
[Source of funds and wealth](sof-sow-source-of-funds-wealth.md)
</div>
