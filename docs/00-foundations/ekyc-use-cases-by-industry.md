---
description: "Every industry checks identity for a different reason. A bank has to by law, a taxi platform wants safe rides, a games shop must keep children out."
---

# Use cases by industry

Every industry checks identity for a different reason. A bank has to by law, a taxi platform wants safe rides, a games shop must keep children out. The reason decides how deep the check has to go.

## Overview

| Industry | Main reason | Typical check | Special issue |
|----------|-------------|---------------|---------------|
| **Banks** | Anti-money laundering law | ID, liveness, face match, screening | Must work for every customer, also in branches |
| **Neobanks** | Same law, no branches | Fully remote onboarding | First target for remote fraud |
| **Lending and pay-later** | Law and credit risk | ID, bureau data, income | Synthetic identities that borrow and vanish |
| **Crypto exchanges** | AML law, Travel Rule | ID, liveness, screening, wallet analysis | Customers and rules in many countries |
| **Insurance** | AML law for life products, claims fraud | Risk-based ID check | Payouts to third parties |
| **Telecom** | SIM registration rules | ID or national e-ID | Agents in small shops, SIM swap |
| **Gambling** | License terms, age limits | Age, identity, source of funds | Speed: players expect to start at once |
| **Gig work and rentals** | Safety and trust | ID, face match, licence, background check | Shared accounts after onboarding |
| **Government** | Correct payments, access to records | National e-ID or remote proofing | Nobody may be excluded |
| **Health and pharmacy** | Right patient, prescription rules | ID or e-ID, face match | Very sensitive data |

## What changes from one to the next

### Depth of the check

```mermaid
graph LR
    A["Age check<br/>are you over 18?"] --> B["Trust check<br/>is this a real person?"]
    B --> C["Full KYC<br/>who are you, any sanctions?"]
    C --> D["Enhanced checks<br/>where does the money come from?"]
```

Collect only what the purpose needs. An age check does not need a stored copy of a passport. See [gaming and age checks](../10-case-studies/gaming-age-verification.md).

### One check or a repeated one

- **Banks** verify at the start and [refresh the data](../01-identity-verification/re-kyc-periodic-reverification.md) every few years.
- **Gig platforms** ask for a new selfie during the working day, because accounts are rented out to other people.
- **Telecom operators** need a fresh check when a number moves to a new SIM, the moment that [account takeover](../06-fraud-risk/account-takeover.md) starts.

### Who the attacker is

- **Lending:** people who invent an identity, build a credit history and disappear with the money.
- **Neobanks and exchanges:** groups that need many accounts to move money.
- **Gambling:** players who open many accounts to collect bonuses, and people who were excluded.
- **Government:** criminals who claim benefits in someone else's name.

!!! success "Key takeaways"
    - Start from the reason: law, credit risk, safety or age.
    - Match the depth to the risk, and do not collect data without a purpose.
    - Think about the moment after onboarding. Many attacks begin there.

<div class="ek-next" markdown>
[Banking](../10-case-studies/banking-ekyc.md)
[Fintech and neobanks](../10-case-studies/fintech-neobank.md)
[Crypto exchanges](../10-case-studies/crypto-exchange-kyc.md)
[Telecom](../10-case-studies/telecom-kyc.md)
[Insurance](../10-case-studies/insurance-kyc.md)
</div>
