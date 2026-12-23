---
description: "This page follows one customer from the first tap to the final decision. Most products use the same steps, even when the order or the vendor differs."
---

# End-to-end eKYC flow

This page follows one customer from the first tap to the final decision. Most products use the same steps, even when the order or the vendor differs.

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Start</strong>Explain, get consent, create a session, check the device.</li>
<li><strong>Document</strong>Capture, read and check the ID.</li>
<li><strong>Selfie</strong>Check liveness and compare the face.</li>
<li><strong>Look up</strong>Compare with registers and watchlists.</li>
<li><strong>Decide</strong>Combine all results into one outcome.</li>
<li><strong>Follow up</strong>Store evidence, open the account, start monitoring.</li>
</ol>

## 1. Start and device check

- **Explain what is needed:** which documents, a camera, a few minutes.
- **Record consent** where the law asks for it, and show the privacy notice before any capture.
- **Create a session on the server.** The app receives a short-lived token, never a permanent key.
- **Check the device** for emulators, rooted systems, virtual cameras and tampered apps. A risky device does not have to end the session, but it should raise the level of checking.

## 2. Document

| Check | Question it answers | If it fails |
|-------|--------------------|-------------|
| Image quality | Is everything sharp, complete and free of glare? | Ask for a new photo and say why |
| Classification | Which country and document is this? | Let the customer choose, or ask for another ID |
| Reading | What do the text, MRZ, barcode or chip say? | Retry, then let a person correct it |
| Consistency | Do the printed text, MRZ and barcode agree? | Review |
| Forgery checks | Any edits, copies or screens? | Review or reject |
| Expiry | Is the document still valid today? | Ask for another document |

Chip reading comes first when the document and phone support it, because signed chip data is far harder to forge than a printed page. See [NFC chip reading](../03-document-verification/nfc-chip-reading.md).

## 3. Selfie

1. The app guides the customer until one face is large, sharp and well lit.
2. **Liveness** decides whether a real person is in front of the camera.
3. **Capture integrity** checks whether the video really came from the camera.
4. **Face match** compares the selfie with the photo on the ID or in the chip.

All of these have to pass. A strong face match cannot make up for a failed liveness check, because a photo of the victim also matches.

## 4. Look up

| Source | What it adds |
|--------|--------------|
| Government register or e-ID | Confirms that the ID number, name and date of birth belong together |
| Sanctions lists | Legal ban on doing business with the person |
| PEP and adverse media data | Signals for a higher risk level |
| Phone, email and device signals | Links to earlier fraud or many accounts |
| Duplicate search | Same face or ID number already used under another name |

## 5. Decide

```mermaid
graph TD
    A["All results"] --> B{"Did a mandatory check fail?"}
    B -->|"Clear fraud"| R["Reject and record the reason"]
    B -->|"Possible sanctions or PEP hit"| C["Compliance team decides"]
    B -->|"No"| D{"Risk and confidence"}
    D -->|"Low risk, clear results"| E["Approve"]
    D -->|"Unclear or higher risk"| F["Manual review or more evidence"]
    F --> E
    F --> R
    style E fill:#10b98126,stroke:#10b981
    style R fill:#f43f5e26,stroke:#f43f5e
    style C fill:#f59e0b26,stroke:#f59e0b
    style F fill:#f59e0b26,stroke:#f59e0b
```

Check the mandatory items one by one **before** calculating any combined score. An average can hide a failed check behind several good ones. A name match with a sanctions list is only a possible hit until a trained person has compared the details.

## 6. Follow up

- **Approved:** open the account, set limits that fit the risk, start transaction monitoring.
- **Rejected:** give a clear message and a way to appeal. Do not reveal fraud rules or a possible sanctions hit.
- **Always:** store the evidence, scores, versions and reasons, encrypted, for as long as the law requires.

## Who talks to whom

```mermaid
sequenceDiagram
    participant U as Customer
    participant A as App
    participant B as Your backend
    participant K as eKYC service
    U->>A: Start
    A->>B: Request a session
    B->>K: Create session
    K-->>B: Session token
    B-->>A: Session token
    U->>A: ID photo and selfie
    A->>K: Upload with session token
    K->>K: Document, liveness,<br/>face match, registers,<br/>watchlists
    K-->>B: Signed notice
    B->>K: Fetch the full result
    B-->>A: Next step
```

The app never decides. It only shows what the backend has read from the eKYC service.

## Retries and dead ends

- Tell the customer what went wrong in plain words: "The photo is blurred. Hold the card still."
- Limit the number of attempts. Each extra attempt gives an attacker another chance.
- Never lower a threshold after a failure. Offer another document, a video call or a branch instead.
- Let people continue later without starting again.

!!! success "Key takeaways"
    - Document, liveness, face match and data lookup answer different questions, and all of them must pass.
    - Mandatory checks come first, scores second.
    - The server decides and keeps the evidence. The app only captures and displays.
    - Every dead end needs a next step for the honest customer.

<div class="ek-next" markdown>
[What is eKYC](what-is-ekyc.md)
[Decision engine](../05-onboarding-workflow/decision-engine-architecture.md)
[System architecture](../09-infrastructure/ekyc-system-architecture.md)
[Retry and fallback](../05-onboarding-workflow/retry-fallback-strategies.md)
</div>
