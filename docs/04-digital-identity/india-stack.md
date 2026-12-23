---
description: "India Stack is a set of public digital services that work together: identity with Aadhaar, payments with UPI, documents with DigiLocker and data sharing with Account Aggregator."
---

# India Stack

**India Stack** is a set of public digital services that work together: identity with **Aadhaar**, payments with **UPI**, documents with **DigiLocker** and data sharing with **Account Aggregator**. For eKYC it means that a customer can prove identity, address and income without paper.

## The layers

| Layer | Service | Use in eKYC |
|-------|---------|-------------|
| **Identity** | Aadhaar | Verify the person, get name, birth date, address, photo |
| **Documents** | DigiLocker | Signed documents directly from the issuer |
| **Data sharing** | Account Aggregator | Bank statements with consent, for income checks |
| **Payments** | UPI | More than 20 billion payments a month. A small transfer can confirm the bank account |

<ul class="ek-stats">
<li><strong>134 crore</strong>living Aadhaar holders, March 2026 (1.34 billion)</li>
<li><strong>231 crore</strong>authentications in November 2025</li>
<li><strong>47 crore</strong>e-KYC transactions in November 2025</li>
<li><strong>32.5 crore</strong>face authentications in August 2026</li>
</ul>

## Ways to use Aadhaar

| Way | What you get | Who may use it |
|-----|--------------|----------------|
| **Authentication** | Yes or no | Licensed entities |
| **e-KYC with OTP** | Data and photo, signed | Licensed entities. [Account limits](../07-regulations-standards/rbi-kyc-master-direction.md#limits-for-accounts-opened-with-otp) apply |
| **e-KYC with finger, iris or face** | Data and photo, signed | Licensed entities |
| **Secure QR code** | Signed data and small photo, offline | Anyone with consent, under the rules for offline verification |
| **Offline XML file** | Signed data and photo | The same |
| **Aadhaar credential** (since December 2025) | Selected facts from the Aadhaar app | Registered offline verification entities |

"Licensed" means an agreement with UIDAI as an authentication or e-KYC user agency (AUA or KUA), or working under one. Banks and telecom operators have this access by law. Other private companies can apply for approval since 2025, or use the offline ways.

## How an e-KYC call works

```mermaid
sequenceDiagram
    participant C as Customer
    participant B as Bank (KUA)
    participant A as Agency (ASA)
    participant U as UIDAI
    C->>B: Aadhaar number<br/>and consent
    B->>A: OTP request
    A->>U: Forward
    U->>C: OTP to the registered mobile
    C->>B: Enters the OTP
    B->>A: Encrypted<br/>e-KYC request
    A->>U: Forward
    U-->>A: Signed,<br/>encrypted data
    A-->>B: Forward
    B->>B: Check signature,<br/>screening, risk
```

## Rules to respect

- **Always voluntary.** Offer another ID and do not make Aadhaar a condition.
- **Never store** biometrics. Store the Aadhaar number only when permitted, encrypted in a separate vault, or use the reference number or masked number.
- **Consent** for each use, in a language the customer understands.
- **Registered devices** for fingers and iris. For the face UIDAI provides its own app, and since September 2026 also an SDK.

## DigiLocker

Issuers such as the transport ministry, universities and UIDAI place signed documents into the citizen's account. By law these documents have the same value as the originals (Rule 9A of the digital locker rules of 2016). Take them from the issuer through the API. A PDF that the customer uploads by hand is not the same.

## A model for other countries

The open-source platform **MOSIP**, developed in Bengaluru, brings similar ideas to other states. The Philippines, Morocco and Ethiopia are among its users. Each country runs its own system under its own law.

!!! success "Key takeaways"
    - Know your access: licensed online use or registered offline use.
    - Aadhaar is an offer, never a condition.
    - Signed data from the issuer beats every uploaded copy.

<p class="ek-sources" markdown="span">**Sources:** [UIDAI](https://uidai.gov.in/) and Press Information Bureau, figures from November 2025 to September 2026.</p>

<div class="ek-next" markdown>
[India - RBI KYC](../07-regulations-standards/rbi-kyc-master-direction.md)
[Aadhaar at scale](../10-case-studies/india-aadhaar-ekyc-scale.md)
[Barcodes and QR codes](../03-document-verification/barcode-qr-reading.md)
[India DPDP Act](../07-regulations-standards/india-dpdp-act.md)
</div>
