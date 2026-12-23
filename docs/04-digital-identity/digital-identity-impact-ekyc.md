---
description: "When customers can show a signed credential, some parts of eKYC lose their purpose and others become more important."
---

# Impact on eKYC

When customers can show a signed credential, some parts of eKYC lose their purpose and others become more important. The change will take years and run at a different speed in every country.

## What shrinks, stays and grows

<div class="ek-outcomes">
<div class="ek-outcome ek-outcome--warn"><span class="ek-outcome__title">Shrinks</span><p>Document photos, OCR, document classification and image forensics, wherever a credential exists.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Stays</span><p>Sanctions and PEP screening, risk assessment, monitoring, records. Liveness, whenever the person has to be confirmed again.</p></div>
<div class="ek-outcome ek-outcome--ok"><span class="ek-outcome__title">Grows</span><p>Checking signatures and revocation, wallet connections, rules that choose the best method, fraud checks around the device.</p></div>
</div>

## One flow, several entrances

```mermaid
graph TD
    A["Customer"] --> B{"What do you have?"}
    B -->|"Wallet or e-ID"| C["Check signature<br/>and validity"]
    B -->|"Document with chip"| D["Read the chip,<br/>selfie with liveness"]
    B -->|"Document without chip"| E["Photo, forensics, register,<br/>selfie with liveness"]
    B -->|"Nothing suitable"| F["Person helps"]
    C --> G["Screening, risk,<br/>decision, monitoring"]
    D --> G
    E --> G
    F --> G
    style C fill:#10b98126,stroke:#10b981
    style G fill:#6366f126,stroke:#6366f1
```

Everything after the entrance stays the same. If your system stores a **result with its evidence** instead of "an ID photo", a new entrance is easy to add.

## New attacks

A signature cannot be forged, so attackers move to the edges:

- **Getting a credential with a false identity,** where the first check was weak
- **Taking over the wallet** through a stolen phone, a stolen PIN or a tricked owner
- **Asking for too much data** as a fake shop
- **Paying people** to share their real credential, as with [mules](../06-fraud-risk/money-mule-detection.md)

## What providers and banks can do now

| Role | Next steps |
|------|------------|
| **Bank in the EU** | Prepare to accept the wallet by the end of 2027, register as a relying party, adjust records and audits |
| **Bank in India** | Offline Aadhaar and Aadhaar credentials, DigiLocker, CKYC as normal entrances |
| **eKYC vendor** | Offer wallets, chips and documents behind one API. Move effort from OCR to device and fraud signals |
| **Everyone** | Keep the document route. Visitors, migrants and people without phones will need it for a long time |

!!! success "Key takeaways"
    - Identification gets simpler, compliance does not.
    - Build one flow with several entrances.
    - Fraud moves to issuing and to the device.

<div class="ek-next" markdown>
[EU - eIDAS and EUDI Wallet](eidas-eu-digital-identity.md)
[Identity wallets](identity-wallets.md)
[Effect on the business](../11-business-strategy/digital-identity-business-impact.md)
[Future trends](../00-foundations/ekyc-future-trends.md)
</div>
