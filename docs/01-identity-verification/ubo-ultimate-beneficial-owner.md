---
description: "The ultimate beneficial owner (UBO) is the natural person who in the end owns or controls a company, trust or other legal structure."
---

# Beneficial owners (UBO)

The **ultimate beneficial owner (UBO)** is the natural person who in the end owns or controls a company, trust or other legal structure. Shell companies hide people, so the law asks you to look through every layer until you reach a human being.

## Limits by country

| Country | Ownership limit | Notes |
|---------|-----------------|-------|
| **FATF standard** | Set by each country, 25% at most is the usual example | Control counts as well |
| **India** | More than 10% for companies and partnerships, more than 15% for associations | Trusts: settlor, trustees, beneficiaries with 10% or more |
| **EU today** | More than 25% | National laws may differ |
| **EU from July 2027** | 25% or more | Lower limits are possible for higher-risk types of company |
| **UK** | More than 25% | Also voting rights and significant control |
| **USA, banks' own check** | 25% or more, plus one person with control | Checked at the first account, and again when there are doubts |
| **Singapore** | More than 25% | Also significant control |

India's limit was lowered to 10% in 2023. Older guides still say 25%.

## How to find the owner

```mermaid
graph TD
    A["Company"] --> B{"Does a person hold more<br/>than the limit, directly or<br/>through other companies?"}
    B -->|Yes| C["Beneficial owner found"]
    B -->|No| D{"Does a person control it<br/>in another way?"}
    D -->|Yes| C
    D -->|No| E["Record the senior<br/>managing official and<br/>explain the search"]
    C --> F["Verify the identity,<br/>screen, store the proof"]
    E --> F
    style C fill:#10b98126,stroke:#10b981
    style E fill:#f59e0b26,stroke:#f59e0b
```

Do both tests. A person with 5% of the shares and all the voting rights controls the company.

### Example

| Layer | Holding |
|-------|---------|
| Person Y owns 100% of Holding A, and Holding A owns 40% of the target | Y holds **40%** |
| Trust B owns 35% of the target | Look at settlor, trustees and beneficiaries |
| Person X owns 25% directly | X holds **25%** |

The page on [KYB](kyb-know-your-business.md) shows a chain with more layers.

## Ownership registers

| Place | Status |
|-------|--------|
| **UK** | Public register of people with significant control |
| **EU** | National registers. Since a court ruling in November 2022 they are open to authorities and to people with a legitimate interest, no longer to everyone |
| **USA** | Companies formed in the USA no longer have to report owners to FinCEN. The final rule took effect in August 2026 |
| **India** | Significant beneficial owners are declared to the company registry |

A register is a starting point. Entries are often self-declared and old, so compare them with documents and ask when they differ.

## Difficult structures

- **Long chains across several countries:** ask for a signed ownership chart and check each layer.
- **Nominees:** a person who holds shares for someone else is not the owner.
- **Trusts and foundations:** look at everyone with a role, not only at percentages.
- **Shares split just below the limit:** four relatives with 9% each deserve a question.

!!! success "Key takeaways"
    - The answer is always a natural person.
    - Test ownership and control. Percentages alone are not enough.
    - Check the limit for each country. India uses 10%, not 25%.
    - Compare declarations with registers, and repeat when ownership changes.

<p class="ek-sources" markdown="span">**Sources:** [KYC requirements in India, December 2026](https://complead.ai/blog/kyc-requirements-in-india), [Regulation (EU) 2024/1624](https://eur-lex.europa.eu/eli/reg/2024/1624/oj), [FinCEN beneficial ownership page](https://www.fincen.gov/boi).</p>

<div class="ek-next" markdown>
[Know Your Business](kyb-know-your-business.md)
[Sanctions screening](sanctions-screening.md)
[Enhanced due diligence](edd-enhanced-due-diligence.md)
[USA - BSA, CIP, CDD](../07-regulations-standards/usa-bsa-cip-cdd.md)
</div>
