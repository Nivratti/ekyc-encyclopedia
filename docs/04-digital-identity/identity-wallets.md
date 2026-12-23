---
description: "An identity wallet is an app that keeps signed credentials: an ID, a driving licence, a diploma. The owner decides what to show."
---

# Identity wallets

An **identity wallet** is an app that keeps signed credentials: an ID, a driving licence, a diploma. The owner decides what to show. The receiver checks the issuer's signature instead of looking at a picture.

## How a presentation works

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Request</strong>The bank asks for name, birth date and nationality.</li>
<li><strong>Consent</strong>The wallet shows who asks and for what.</li>
<li><strong>Unlock</strong>The owner confirms with PIN, finger or face.</li>
<li><strong>Prove</strong>The wallet signs a fresh challenge with a key that never leaves the phone.</li>
<li><strong>Check</strong>The bank verifies issuer, validity, revocation and challenge.</li>
<li><strong>Record</strong>The signed proof goes into the KYC file.</li>
</ol>

Step 4 is called **holder binding**. Without it a copied credential could be used by anyone.

## Wallets in use

| Wallet | Region | Status in December 2026 |
|--------|--------|--------------------------|
| **EUDI Wallet** | EU | Every member state has to offer one by the end of 2026. Several start a little later |
| **DigiLocker** | India | Hundreds of millions of users. Stores signed documents from issuers |
| **Aadhaar app** | India | Shares a verifiable credential and supports offline checks |
| **Singpass** | Singapore | Digital identity card and data sharing |
| **Mobile driving licence** | Many US states, others | In state apps and in Apple, Google and Samsung wallets |
| **UAE PASS** | UAE | National ID, signatures, documents |

DigiLocker and similar services store **documents**. A credential wallet stores **single facts** that can be shown one by one. The line between them is getting thinner.

## Formats and protocols

| Name | What it is for |
|------|----------------|
| **ISO/IEC 18013-5 (mdoc)** | Mobile driving licence and ID, made for face-to-face use, also usable online |
| **SD-JWT VC** | Compact credential for the web, with selective disclosure |
| **W3C Verifiable Credentials** | [General data model](w3c-verifiable-credentials.md) |
| **OpenID4VCI** | How a credential gets into the wallet |
| **OpenID4VP** | How it is presented to a website or app |

## Questions before you accept a wallet

- Is the issuer on the official trust list?
- Is the credential valid and not revoked?
- Is it bound to the phone, and was the challenge fresh?
- Do you ask only for data you are allowed to request?
- What do you do when the customer has no wallet?

!!! success "Key takeaways"
    - A wallet shows signed facts, and the owner chooses which.
    - Holder binding stops copied credentials.
    - Expect several formats at the same time, and hide them behind one interface.

<div class="ek-next" markdown>
[EU - eIDAS and EUDI Wallet](eidas-eu-digital-identity.md)
[Verifiable credentials](w3c-verifiable-credentials.md)
[India Stack](india-stack.md)
[NFC chips](../03-document-verification/nfc-chip-reading.md)
</div>
