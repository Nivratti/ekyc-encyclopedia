---
description: "A decentralized identifier (DID) is an address for a person, company or device that does not belong to a central provider."
---

# Decentralized identifiers (DIDs)

A **decentralized identifier (DID)** is an address for a person, company or device that does not belong to a central provider. It leads to a small document with public keys, so that others can check signatures.

## How it is built

```
did : web : bank.example
 │     │        └─ the identifier itself
 │     └────────── the method: how to look it up
 └──────────────── always "did"
```

| Method | Where the keys are | Used for |
|--------|--------------------|----------|
| **did:web** | On the organization's own website | Companies and authorities. Simple, but depends on domain and web server |
| **did:key, did:jwk** | Inside the identifier | Short-lived keys, tests, phones |
| **Ledger-based methods** | On a blockchain | Projects that need a shared history |

## The DID document

```json
{
  "@context": "https://www.w3.org/ns/did/v1",
  "id": "did:web:bank.example",
  "verificationMethod": [{
    "id": "did:web:bank.example#key-1",
    "type": "JsonWebKey",
    "controller": "did:web:bank.example",
    "publicKeyJwk": { "kty": "OKP", "crv": "Ed25519", "x": "11qYAYKxCrfVS..." }
  }],
  "assertionMethod": ["did:web:bank.example#key-1"]
}
```

A DID proves control of a **key**. It does not prove who stands behind it. For that you need a trust list or a credential.

## Do you need them for eKYC?

Usually not. DIDs were expected to become the base of digital identity. In practice large systems chose established tools:

- The **EUDI Wallet** uses certificates and official trust lists, not DIDs.
- **Mobile driving licences** use certificates of the issuing authority.
- Well-known ledger networks were switched off or lost support: the Sovrin main network closed in 2025, and Microsoft stopped using the Bitcoin-based method ION.

You may still meet them in education credentials, supply chains and pilot projects. When you do, `did:web` is the easiest start.

!!! success "Key takeaways"
    - A DID points to keys, not to a verified person.
    - Government identity systems mostly rely on certificates and trust lists.
    - Learn the idea, but do not make your eKYC depend on a ledger.

<div class="ek-next" markdown>
[Verifiable credentials](w3c-verifiable-credentials.md)
[Self-sovereign identity](self-sovereign-identity.md)
[EU - eIDAS and EUDI Wallet](eidas-eu-digital-identity.md)
</div>
