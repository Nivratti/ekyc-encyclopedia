---
description: "The USA has no national identity card and no register that a bank could ask."
---

# United States without a national ID

The USA has no national identity card and no register that a bank could ask. It has 50 states with their own driving licences, a Social Security number that was never meant as proof of identity, and large private data collections. eKYC here means **putting several weak proofs together.**

## The pieces

| Piece | What it shows | Weak point |
|-------|---------------|-----------|
| **Credit bureau data** | Name, address, birth date and number belong together | Young people and newcomers have no file. Stolen data matches, too |
| **Social Security check (eCBSV)** | Number, name and birth date match the official record | Only yes or no, needs the customer's consent |
| **Driving licence with selfie** | The person holds a licence with this photo | Good fakes, barcode is easy to copy |
| **State licence check (AAMVA)** | The data exists at the issuing state | Not every state takes part, no photo |
| **Mobile driving licence** | Signed data directly from the state | Not in every state yet |
| **Passport with chip** | Signed data and photo | Many citizens have none |
| **Phone and device data** | The number has belonged to this person for years | Family contracts, recent changes |

Questions about old addresses or loans ("Which street did you live on?") are **no longer proof.** The answers are for sale. The federal guideline NIST SP 800-63-4 does not allow them for identity proofing.

## Combining them

<ol class="ek-flow ek-flow--numbered">
<li><strong>Quiet checks</strong>Phone, device, data match. Enough for some low-risk products.</li>
<li><strong>Official match</strong>Social Security check or state licence check.</li>
<li><strong>Strong proof</strong>Mobile licence, passport chip, or licence with selfie and liveness.</li>
<li><strong>Person</strong>Review or branch for unclear cases.</li>
</ol>

The law asks for a **reasonable belief** about the identity and leaves the method open. That gives freedom, but you have to write down why your combination is reliable.

## People without a file

Roughly one in ten adults has no credit file or only a very thin one: students, immigrants, people who never borrowed. A system that relies only on data matching rejects them. Offer document and selfie as an equal path, accept foreign passports, and explain the reason in plain words.

## Synthetic identities

The combination "number plus history" is the ideal ground for [synthetic identities](../06-fraud-risk/synthetic-identity-fraud.md). The most effective steps are the official Social Security check, a live selfie for new credit customers, and a search for repeated phones, addresses and faces.

## Where it is heading

More and more states offer a **mobile driving licence** in a phone wallet, based on the standard ISO/IEC 18013-5. For a bank this is the first widely available proof with a digital signature of a state. Plan the reader function now, even if only a part of your customers can use it.

!!! success "Key takeaways"
    - Knowing data proves nothing. Combine official match, possession and face.
    - Give people without a credit file an equal way.
    - Mobile licences bring signed state data for the first time.

<div class="ek-next" markdown>
[USA: BSA, CIP and CDD](../07-regulations-standards/usa-bsa-cip-cdd.md)
[Synthetic identities](../06-fraud-risk/synthetic-identity-fraud.md)
[Barcodes and QR codes](../03-document-verification/barcode-qr-reading.md)
[NIST SP 800-63](../07-regulations-standards/nist-sp-800-63.md)
</div>
