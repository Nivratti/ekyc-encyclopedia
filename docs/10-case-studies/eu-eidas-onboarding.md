---
description: "A bank in one EU country may serve customers in all 27. The rules become more similar, but the ID cards, e-IDs and habits do not."
---

# European Union

A bank in one EU country may serve customers in all 27. The rules become more similar, but the ID cards, e-IDs and habits do not. This page shows how to build one onboarding for all of them, and how the wallet will change it.

## Which path for whom?

```mermaid
graph TD
    A["New customer"] --> B{"Wallet or national e-ID?"}
    B -->|"yes"| C["Signed data<br/>from the state"]
    B -->|"no"| D{"ID with chip,<br/>phone with NFC?"}
    D -->|"yes"| E["Read chip,<br/>selfie with liveness"]
    D -->|"no"| F["Video or document<br/>with selfie, if allowed"]
    C --> G["Screening and decision"]
    E --> G
    F --> G
    style C fill:#10b98126,stroke:#10b981
    style E fill:#10b98126,stroke:#10b981
    style F fill:#f59e0b26,stroke:#f59e0b
```

ID cards issued in the EU since August 2021 must have a chip, and older cards without one disappear step by step by August 2031. That makes the second path better every year.

## Differences between countries

| Country | Widely used e-ID | Habit or special rule |
|---------|------------------|------------------------|
| **Sweden** | BankID | Hardly anyone uploads documents |
| **Belgium** | itsme, ID card | e-ID first |
| **Italy** | SPID, electronic ID card (CIE) | e-ID for public and private services |
| **Germany** | ID card with online function | Known video identification, chip use is growing |
| **France** | France Identité | Remote identity providers can be certified by the security agency ANSSI |
| **Spain** | Electronic ID card | Video identification with its own rules |
| **Estonia** | ID card, Mobile-ID, Smart-ID | Digital signature for everything |

## What is coming

<ol class="ek-timeline">
<li class="ek-timeline__next"><b>End of 2026</b><span>Every state must offer a wallet. Several will be weeks or months late.</span></li>
<li class="ek-timeline__next"><b>10 July 2027</b><span>One set of anti-money laundering rules for all states. Identity is verified with a document or an e-ID at level substantial or high.</span></li>
<li class="ek-timeline__next"><b>End of 2027</b><span>Banks and other firms that need strong authentication must accept the wallet.</span></li>
</ol>

Draft rules of the new authority put e-IDs first and ask firms to justify other remote methods. They were not final in December 2026. Until then national law decides.

## A wallet is not the whole answer

The wallet proves the person's data. You still need screening, risk rating, monitoring and records. And you still need a good path for customers from outside the EU, for people without a wallet, and for days when a service is down.

## Practical advice

1. Build the paths as **modules**, so that a country can change its order without a new program.
2. Start with **chip reading.** It works in all countries and stays useful as a backup.
3. Test with real cards of your ten most important countries. Older cards and special characters in names cause most of the errors.
4. Register early as a **relying party** for the wallet in your country. The certificate is a precondition.
5. Offer every language in which you advertise.

!!! success "Key takeaways"
    - e-ID or wallet first, chip second, photo or video last.
    - 2027 is the year in which the rules become common.
    - Keep other paths. Nobody will have only wallets for a long time.

<div class="ek-next" markdown>
[eIDAS and the EUDI Wallet](../04-digital-identity/eidas-eu-digital-identity.md)
[EU AML rules](../07-regulations-standards/eu-aml-regulations.md)
[NFC chips](../03-document-verification/nfc-chip-reading.md)
[eIDAS technical standards](../07-regulations-standards/eidas-technical-standards.md)
</div>
