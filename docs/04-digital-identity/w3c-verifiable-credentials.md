---
description: "A verifiable credential (VC) is a statement with a digital signature: \"The government of X confirms that this person was born on 15 January 1990.\" Anyone can check the signature without calling the issuer."
---

# Verifiable credentials

A **verifiable credential (VC)** is a statement with a digital signature: "The government of X confirms that this person was born on 15 January 1990." Anyone can check the signature without calling the issuer.

## The three roles

```mermaid
graph LR
    A["Issuer"] -->|"1. signs and issues"| B["Holder"]
    B -->|"2. presents, with proof<br/>of ownership"| C["Verifier"]
    A -->|"publishes keys and<br/>revocation status"| D["Trust list<br/>or register"]
    D -->|"3. checks"| C
    style B fill:#6366f126,stroke:#6366f1
```

The issuer does not learn where the credential is used, unless the verifier asks it directly. That is the main privacy gain over a central login.

## What it looks like

The W3C data model version 2.0 became a standard in May 2025. Example with invented data:

```json
{
  "@context": ["https://www.w3.org/ns/credentials/v2"],
  "type": ["VerifiableCredential", "IdentityCredential"],
  "issuer": "did:web:government.example",
  "validFrom": "2026-01-15T00:00:00Z",
  "validUntil": "2031-01-15T00:00:00Z",
  "credentialSubject": {
    "id": "did:key:z6Mkf5rG...",
    "givenName": "Asha",
    "familyName": "Verma",
    "birthDate": "1990-01-15"
  },
  "credentialStatus": {
    "type": "BitstringStatusListEntry",
    "statusPurpose": "revocation",
    "statusListIndex": "94567",
    "statusListCredential": "https://government.example/status/3"
  },
  "proof": {
    "type": "DataIntegrityProof",
    "cryptosuite": "eddsa-rdfc-2022",
    "verificationMethod": "did:web:government.example#key-1",
    "proofPurpose": "assertionMethod",
    "proofValue": "z58DAdFfa9..."
  }
}
```

Version 1.1 used other names, for example `issuanceDate` instead of `validFrom`. Check which version a partner sends.

## Showing only what is needed

| Situation | Shown | Hidden |
|-----------|-------|--------|
| Buying alcohol | "Over 18: yes" | Name, birth date, address |
| Bank account | Name, birth date, nationality, address | Everything else |
| Job application | Degree, university | Birth date, address |

Two techniques make it possible: **selective disclosure** (SD-JWT, mdoc), where each fact is protected separately, and **zero-knowledge proofs**, which prove a statement without revealing the value. The first is in use, the second is still rare in practice.

## What a valid signature does not tell you

- **Who is holding the phone.** Check holder binding, and use a selfie with liveness when the risk is high.
- **Whether the issuer checked properly.** Trust depends on the issuer's rules.
- **Whether it is still true.** Look at validity and revocation.

!!! note "Many formats, one idea"
    The EUDI Wallet does not use the format shown above for identity data. It uses ISO mdoc and SD-JWT VC. The roles and checks are the same.

!!! success "Key takeaways"
    - Issuer signs, holder shows, verifier checks.
    - Verify four things: signature, trusted issuer, status, holder.
    - Support for version 2.0, mdoc and SD-JWT will be needed side by side.

<p class="ek-sources" markdown="span">**Source:** [W3C Verifiable Credentials Data Model v2.0](https://www.w3.org/TR/vc-data-model-2.0/)</p>

<div class="ek-next" markdown>
[Identity wallets](identity-wallets.md)
[Decentralized identifiers](decentralized-identifiers.md)
[EU - eIDAS and EUDI Wallet](eidas-eu-digital-identity.md)
</div>
