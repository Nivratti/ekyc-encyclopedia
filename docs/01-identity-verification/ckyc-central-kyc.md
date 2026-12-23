---
description: "Central KYC stores one verified KYC record per customer in a shared registry, so that the next bank, insurer or fund can use it instead of starting again."
---

# Central KYC (cKYC)

**Central KYC** stores one verified KYC record per customer in a shared registry, so that the next bank, insurer or fund can use it instead of starting again. India runs the best-known example: the Central KYC Records Registry (CKYCR), operated by CERSAI since 2016.

## With and without a central record

```mermaid
graph LR
    A["First bank does<br/>the full KYC"] -->|"upload"| R["Central registry<br/>14-digit identifier"]
    R -->|"with consent"| B["Second bank"]
    R -->|"with consent"| D["Mutual fund"]
    R -->|"with consent"| E["Insurer"]
    style R fill:#6366f126,stroke:#6366f1
```

## How it works in India

1. **First KYC.** A bank or other regulated entity verifies the customer.
2. **Upload.** It files the record with the registry within 10 days after the account relationship starts.
3. **Identifier.** The registry gives the customer a 14-digit **KYC Identifier (KIN)**.
4. **Reuse.** The next institution asks for the KIN and for explicit consent, and downloads the record.
5. **Check.** If the record is current and complete, identity and address do not have to be verified again. The institution still does its own risk assessment, screening and monitoring.
6. **Update.** When a customer's data changes, the institution updates the registry within 7 days, and others who use the record are told.

## What a record contains

Name, date of birth, gender, photo, address, contact details, PAN, masked ID numbers, copies of the documents, and the type of KYC that was done.

It does not contain a decision that you may simply copy. The risk level set by another bank reflects its product, not yours.

## Central KYC and the securities market

Mutual funds and brokers have used **KYC Registration Agencies (KRAs)** since 2011, for example CAMS, CVL, KFin and NDML. The KRAs exchange records with the central registry, so an investor does not have to repeat KYC for each fund house.

## Strengths and weak points

| Strength | Weak point |
|----------|------------|
| Less repetition for the customer | A wrong or old record spreads to everyone |
| Faster opening of a second account | Quality depends on the first institution |
| Same format across the industry | A central store is an attractive target |
| Regulators see one picture | Similar names create duplicates |

A download does not prove that the person in front of you is the customer in the record. Combine it with a selfie and liveness check when the customer is remote.

## Other countries

| Approach | Example |
|----------|---------|
| Central register filled by institutions | India's CKYCR |
| Government shares its own data with consent | Singapore's Myinfo |
| Bank e-ID that others accept | BankID in Sweden and Norway |
| Utility owned by a group of banks | Several were tried, and some were closed again, such as Invidem in the Nordic countries |

!!! success "Key takeaways"
    - cKYC avoids repeated collection, not the duty to assess the customer.
    - In India the KIN has 14 digits, and records are filed within 10 days.
    - Check freshness and confirm the person before you rely on a record.

<p class="ek-sources" markdown="span">**Source:** [KYC requirements in India, December 2026](https://complead.ai/blog/kyc-requirements-in-india), a summary of the RBI Directions and the PML Rules.</p>

<div class="ek-next" markdown>
[Reusable KYC](../04-digital-identity/reusable-kyc.md)
[India - RBI KYC](../07-regulations-standards/rbi-kyc-master-direction.md)
[Re-KYC](re-kyc-periodic-reverification.md)
[India Stack](../04-digital-identity/india-stack.md)
</div>
