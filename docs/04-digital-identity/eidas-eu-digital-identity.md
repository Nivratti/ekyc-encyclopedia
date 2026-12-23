---
description: "eIDAS is the EU law for electronic identification and trust services. The first version from 2014 connected national e-IDs."
---

# EU: eIDAS and the EUDI Wallet

**eIDAS** is the EU law for electronic identification and trust services. The first version from 2014 connected national e-IDs. The revision of 2024 adds the **European Digital Identity Wallet (EUDI Wallet)**, which every member state has to offer and which banks will have to accept.

## Timeline

<ol class="ek-timeline">
<li><b>2014</b><span>First eIDAS regulation: states recognize each other's e-IDs for public services.</span></li>
<li><b>May 2024</b><span>The revision, Regulation (EU) 2024/1183, enters into force.</span></li>
<li class="ek-timeline__next"><b>24 Dec 2026</b><span>Deadline for member states to offer a wallet. Some have announced a delay, among them Germany (2 January 2027), Romania (14 January 2027) and Luxembourg (March 2027).</span></li>
<li class="ek-timeline__next"><b>10 Jul 2027</b><span>The new anti-money laundering regulation accepts e-IDs at level substantial or high as proof of identity.</span></li>
<li class="ek-timeline__next"><b>24 Dec 2027</b><span>Private companies that must use strong authentication, such as banks, payment and telecom firms, have to accept the wallet. Very small companies are exempt.</span></li>
</ol>

## The wallet in short

| Topic | Rule |
|-------|------|
| **For users** | Voluntary and free of charge |
| **Level** | High |
| **Identity data** | Name, birth date, place of birth, nationality, and more depending on the country |
| **Other content** | Driving licence, diplomas, signatures, bank details |
| **Sharing** | Only the selected facts, after confirmation |
| **Formats** | ISO/IEC 18013-5 (mdoc) and SD-JWT VC |
| **Trust** | Certificates and official trust lists, no blockchain |
| **Companies that ask for data** | Must register and say what they request and why |

## A bank account with the wallet

```mermaid
sequenceDiagram
    participant C as Customer
    participant W as Wallet
    participant B as Bank
    participant T as Trust list
    C->>B: Opens an account
    B->>W: Requests name,<br/>birth date, nationality
    W->>C: Shows who asks<br/>for what
    C->>W: Confirms with PIN<br/>or biometrics
    W->>B: Signed data, proof<br/>of the phone's key
    B->>T: Issuer trusted?<br/>Still valid?
    T-->>B: Yes
    B->>B: Screening, risk,<br/>record keeping
    B-->>C: Account open
```

## What does not change

- **The bank keeps its duties:** sanctions, PEPs, purpose, monitoring.
- **Records.** Identity data and the proof must be kept for five years after the relationship ends. The wallet does not remove personal data from your files.
- **Other customers.** People from outside the EU and people without a wallet need another route.
- **Missing details.** An address or a tax number may not be part of the data.

## Getting ready

1. Choose a component that speaks OpenID4VP and both formats.
2. Prepare the registration as a relying party in your country.
3. Decide which facts you really need for each product.
4. Store the original signed response, so that an auditor can check it later.
5. Test with the pilot wallets of several countries. They are similar, not identical.

!!! success "Key takeaways"
    - States offer it from the end of 2026, banks accept it by the end of 2027.
    - Identity at the highest level without a document photo.
    - All other KYC duties stay.

<p class="ek-sources" markdown="span">**Source:** [Regulation (EU) 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj). National start dates checked in December 2026.</p>

<div class="ek-next" markdown>
[Identity wallets](identity-wallets.md)
[eIDAS standards](../07-regulations-standards/eidas-technical-standards.md)
[EU - AML rules](../07-regulations-standards/eu-aml-regulations.md)
[EU case study](../10-case-studies/eu-eidas-onboarding.md)
</div>
