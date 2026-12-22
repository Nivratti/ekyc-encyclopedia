# W3C verifiable credentials

**Verifiable Credentials (VCs)** are a W3C standard for expressing credentials (identity claims) in a way that is cryptographically verifiable, tamper-evident, and privacy-respecting. VCs are the technical building block of digital identity wallets.

## The trust triangle

```mermaid
graph LR
    A[Issuer<br/>Government, university, bank] -->|Issues credential| B[Holder<br/>Individual with wallet]
    B -->|Presents credential| C[Verifier<br/>Bank, employer, service]
    A -.->|Publishes public key| D[Verifiable Data Registry<br/>Blockchain, DNS, web]
    C -.->|Checks issuer's key| D

    style A fill:#6366f126,stroke:#6366f1
    style B fill:#10b98126,stroke:#10b981
    style C fill:#0ea5e926,stroke:#0ea5e9
```

1. **Issuer** creates and signs a credential (e.g., government signs "Name: John, DOB: 1990-01-15, Citizen: India")
2. **Holder** stores the credential in their wallet
3. **Verifier** checks the issuer's cryptographic signature — if valid, the credential is trusted

## VC structure

```json
{
  "@context": ["https://www.w3.org/2018/credentials/v1"],
  "type": ["VerifiableCredential", "IdentityCredential"],
  "issuer": "did:web:government.example.com",
  "issuanceDate": "2024-01-15T00:00:00Z",
  "credentialSubject": {
    "id": "did:key:z6Mkf5rG...",
    "givenName": "John",
    "familyName": "Doe",
    "dateOfBirth": "1990-01-15",
    "nationality": "IN"
  },
  "proof": {
    "type": "Ed25519Signature2020",
    "verificationMethod": "did:web:government.example.com#key-1",
    "proofValue": "z58DAdFfa9..."
  }
}
```

## Selective disclosure

VCs support **Zero-Knowledge Proofs (ZKPs)** and **SD-JWT** for selective disclosure:

| Scenario | What's Shared | What's Hidden |
|----------|-------------|---------------|
| **Age verification at bar** | "Over 18: true" | Name, DOB, address, everything else |
| **Bank KYC** | Name, DOB, nationality, address | Health info, education, employment |
| **Employer check** | Degree, university, year | GPA, other courses, personal info |

!!! success "Key takeaways"
    - VCs provide **cryptographic proof** of identity claims — tamper-evident, verifiable, portable
    - The **Issuer → Holder → Verifier** trust triangle enables decentralized identity
    - **Selective disclosure** allows sharing only what's needed — huge privacy improvement
    - VCs are the **technical standard behind EUDI Wallet** and other digital identity systems
    - For eKYC: verifying a VC is **instant and mathematically certain** — no OCR, no face matching needed

<div class="ek-next" markdown>
[Decentralized Identifiers (DIDs)](decentralized-identifiers.md)
[Self-Sovereign Identity](self-sovereign-identity.md)
[eIDAS & EU Digital Identity](eidas-eu-digital-identity.md)
</div>
