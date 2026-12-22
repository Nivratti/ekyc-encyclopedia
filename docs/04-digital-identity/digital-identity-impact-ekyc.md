# How digital identity changes eKYC

This article analyzes how the transition to digital identity — verifiable credentials, wallets, and government APIs — will reshape the eKYC industry, what technology becomes obsolete, and what new opportunities emerge.

## What disappears vs what remains

| eKYC Component | Impact of Digital Identity |
|---------------|--------------------------|
| **Document capture** | ⬇Reduced — credentials presented digitally |
| **OCR / text extraction** | ⬇Eliminated — structured data from credential |
| **Document classification** | ⬇Eliminated — credential type is metadata |
| **Document forensics** | ⬇Reduced — cryptographic verification replaces forensic analysis |
| **Face matching (doc vs selfie)** | ⬇Reduced — biometric bound to credential |
| **Face liveness** | Remains — still needed to prove holder is present |
| **Sanctions/PEP screening** | Remains — still required by regulation |
| **Risk assessment** | Remains — risk-based approach still mandatory |
| **Ongoing monitoring** | Remains — AML/KYT obligations unchanged |
| **Credential verification** | ⬆New — verify issuer signatures, check revocation |
| **Wallet integration** | ⬆New — accept credentials from EUDI/other wallets |
| **Credential issuance** | ⬆New — issue verified credentials after KYC |

## Transition timeline

```mermaid
graph LR
    A["2024-2025<br/>Pilots + early adoption"] --> B["2026-2027<br/>EUDI Wallet mandated<br/>Dual mode: document + credential"]
    B --> C["2028-2030<br/>Credential-first<br/>Documents as fallback"]
    C --> D["2030+<br/>Credential-only<br/>for digital-native populations"]

    style A fill:#f59e0b26,stroke:#f59e0b
    style B fill:#6366f126,stroke:#6366f1
    style C fill:#0ea5e926,stroke:#0ea5e9
    style D fill:#10b98126,stroke:#10b981
```

## Strategic implications for eKYC providers

| Opportunity | Details |
|-------------|---------|
| **Credential verification** | New service: verify EUDI/VC credentials for clients |
| **Credential issuance** | After completing KYC, issue reusable credential to customer |
| **Wallet infrastructure** | Build/operate wallet systems for governments or enterprises |
| **Orchestration** | Route between document eKYC and credential eKYC based on availability |
| **Compliance layer** | Screening (sanctions, PEP, adverse media) remains regardless of identity method |

| Risk | Details |
|------|---------|
| **Disintermediation** | If government provides identity directly, middleware value decreases |
| **Revenue compression** | Credential verification is cheaper than document processing |
| **Skill shift** | Cryptography + protocol expertise vs computer vision + OCR |

!!! success "Key takeaways"
    - Digital identity will **gradually replace** document-centric eKYC — but the transition takes 5-10+ years
    - **Face liveness remains essential** — proving the credential holder is present
    - **Screening (sanctions, PEP, AML)** is unaffected — still required by law
    - New opportunities: **credential issuance, wallet infrastructure, orchestration**
    - New risk: **disintermediation** if governments provide identity directly to institutions
    - Smart eKYC providers will **offer both** document and credential verification paths

<div class="ek-next" markdown>
[Digital Identity Overview](digital-identity-overview.md)
[eIDAS & EU Digital Identity](eidas-eu-digital-identity.md)
[eKYC Future Trends](../00-foundations/ekyc-future-trends.md)
</div>
