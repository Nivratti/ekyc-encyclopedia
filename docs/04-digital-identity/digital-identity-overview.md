---
description: "A digital identity lets a person prove who they are online, without showing a document to a camera."
---

# Digital identity

A **digital identity** lets a person prove who they are online, without showing a document to a camera. The proof is a digital signature or an answer from a trusted service, so there is nothing to photograph and nothing to forge.

## Three models

<div class="ek-outcomes">
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Central</span><p>One authority runs the identity service. Every check goes through it.<br><strong>Aadhaar, Singpass</strong></p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Federated</span><p>Several approved providers vouch for the person. Services accept all of them.<br><strong>BankID, eIDAS e-IDs</strong></p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Wallet</span><p>The person holds signed credentials on the phone and shows them directly.<br><strong>EUDI Wallet, mobile driving licence</strong></p></div>
</div>

| | Central | Federated | Wallet |
|---|---------|-----------|--------|
| **Who sees where I log in?** | The authority | The provider | Nobody but the two sides |
| **Works offline?** | No | No | Often yes |
| **When the service is down** | Everything stops | Other providers still work | Credentials still work |
| **Lost phone** | New login | New login | Credentials must be issued again |
| **Main worry** | Surveillance, one large target | Dependence on providers | Recovery, spread, device security |

Real systems mix the models. India's Aadhaar is central, but its signed QR code and the new Aadhaar credential work like a wallet.

## The building blocks

| Part | Question | Example |
|------|----------|---------|
| **Identifier** | Which person? | Aadhaar number, personal code |
| **Attributes** | What do we know? | Name, birth date, "over 18" |
| **Authentication** | Is it the same person now? | PIN, fingerprint on the phone, face |
| **Credential** | Who confirms it? | A signed driving licence |
| **Rules** | Who may issue and accept, and who pays for mistakes? | eIDAS, Aadhaar Act |

The last row is the hardest. Technology is ready in most countries. Rules and trust take years.

## What it changes for a bank

| Document photo | Digital identity |
|----------------|------------------|
| Read by OCR, with errors | Data arrives exactly |
| Forgery checks on an image | Signature check |
| Compare the face with a printed photo | Often done when the identity was issued, sometimes repeated |
| Store copies of the ID | Store the signed proof |

**It does not remove the other duties.** Sanctions screening, risk assessment, monitoring and record keeping stay. The bank must still be able to show an auditor what was checked and when.

!!! success "Key takeaways"
    - Signed data replaces pictures of documents.
    - Central, federated and wallet models differ in privacy and recovery.
    - The rules matter more than the technology.
    - KYC duties beyond identification do not change.

<div class="ek-next" markdown>
[Assurance levels](identity-assurance-levels.md)
[Identity wallets](identity-wallets.md)
[Impact on eKYC](digital-identity-impact-ekyc.md)
[Adoption by country](../00-foundations/ekyc-global-adoption.md)
</div>
