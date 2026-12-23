---
description: "A digital identity replaces the photo of a plastic card with signed data. These pages explain how it works, which countries use it and what it changes for eKYC."
---

# Digital ID

A digital identity replaces the photo of a plastic card with **signed data**. These pages explain how it works, which countries use it and what it changes for eKYC.

```mermaid
graph LR
    A["Issuer<br/>state, bank, university"] -->|"signs a credential"| B["Holder<br/>keeps it in a wallet"]
    B -->|"shows what is needed"| C["Verifier<br/>bank, shop, office"]
    C -.->|"checks the signature"| A
    style B fill:#6366f126,stroke:#6366f1
```

## Start here

<div class="ek-cards ek-cards--three" markdown>
[:lucide-id-card: **Digital identity** <span>Three models and what they mean for a bank.</span>](digital-identity-overview.md){ .ek-card }
[:lucide-wallet: **EU - eIDAS and EUDI Wallet** <span>Dates, formats and duties.</span>](eidas-eu-digital-identity.md){ .ek-card }
[:lucide-landmark: **India Stack** <span>Aadhaar, DigiLocker and UPI for eKYC.</span>](india-stack.md){ .ek-card }
</div>

## All pages

**Concepts**

- [Digital identity](digital-identity-overview.md): models, parts and limits
- [Assurance levels](identity-assurance-levels.md): how sure is sure enough?
- [Reusable KYC](reusable-kyc.md): verify once, use again, and who is liable
- [Impact on eKYC](digital-identity-impact-ekyc.md): what changes and what stays

**Wallets and credentials**

- [Identity wallets](identity-wallets.md)
- [Verifiable credentials](w3c-verifiable-credentials.md)
- [Decentralized identifiers](decentralized-identifiers.md)
- [Self-sovereign identity](self-sovereign-identity.md)

**National systems**

- [EU - eIDAS and EUDI Wallet](eidas-eu-digital-identity.md)
- [India Stack](india-stack.md)
- [Singapore - Singpass](singapore-singpass-myinfo.md)
- [Estonia - e-Residency](estonia-e-residency.md)
