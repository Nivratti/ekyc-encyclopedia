---
description: "Passports and many ID cards contain a chip. A phone with NFC can read it in a few seconds and gets the data signed by the issuing state, together with a good photo."
---

# NFC chip reading

Passports and many ID cards contain a chip. A phone with NFC can read it in a few seconds and gets the data **signed by the issuing state**, together with a good photo. It is the strongest check of a document that is possible from a distance.

## How it works

```mermaid
sequenceDiagram
    participant C as Customer
    participant P as Phone
    participant H as Chip
    participant S as Server
    C->>P: Photographs the MRZ<br/>or types the card number
    P->>H: Opens the chip<br/>(PACE or BAC)
    H-->>P: Protected connection
    P->>H: Challenge
    H-->>P: Answer only the<br/>real chip can give
    P->>H: Reads data and photo
    H-->>P: DG1, DG2, signature
    P->>S: Sends the raw data
    S->>S: Checks signature,<br/>certificates, expiry
    S->>S: Compares chip photo<br/>with the selfie
```

## Each step proves something different

| Step | Question it answers | What it does not prove |
|------|---------------------|------------------------|
| **BAC or PACE** | May this phone talk to the chip? | Nothing about authenticity. It only opens a protected channel |
| **Passive authentication** | Was the data signed by the state and never changed? | That the chip is the original. A copy has the same signature |
| **Active or chip authentication** | Is this the original chip and not a copy? | Who is holding it |
| **Face match with liveness** | Does the document belong to this person? | |

You need passive **and** active (or chip) authentication, plus the face match. Not every document supports the third step, so record what was possible.

## What is on the chip

| Part | Content | Readable for you? |
|------|---------|-------------------|
| **DG1** | The MRZ | Yes |
| **DG2** | Face photo | Yes |
| **DG3** | Fingerprint images | No, only for authorities |
| **DG7, DG11, DG12** | Signature, more personal and document details | Yes, if present |
| **DG14, DG15** | Keys for chip and active authentication | Yes |
| **SOD** | Signature over all data groups | Yes |

## Which documents have a chip?

- **Passports** of most countries, including India's new e-passports
- **EU ID cards** issued since August 2021 and EU residence permits
- **Some national cards** such as the Emirates ID, partly with their own rules
- **Not** Aadhaar cards, US driving licences or most older ID cards

## Building it

1. **Check on the server.** The phone sends raw data, the server verifies it. A modified app could otherwise report "all fine".
2. **Keep the certificates current.** You need the list of country certificates (from the ICAO directory or the German master list) and the revocation lists.
3. **Support PACE.** Some new documents no longer offer the older BAC.
4. **Support both photo formats,** ISO/IEC 19794-5 and the newer 39794-5.
5. **Explain the movement.** Show where the chip is, and ask to remove the phone case. On iPhones the antenna is at the top edge, on Android it is usually in the middle of the back.
6. **Offer a way back.** Without NFC or after a few failed tries, continue with photos and treat the case as less certain.

!!! success "Key takeaways"
    - Signed data and a good photo beat any analysis of an image.
    - PACE opens the chip, it does not prove that the chip is genuine.
    - Verify signatures and certificates on the server.
    - Still match the face, because a real passport can be stolen.

<div class="ek-next" markdown>
[MRZ](mrz-parsing.md)
[ICAO 9303](../07-regulations-standards/icao-9303-travel-documents.md)
[Matching and thresholds](../02-biometrics-face/face-matching-thresholds.md)
[Identity wallets](../04-digital-identity/identity-wallets.md)
</div>
