---
description: "ID documents contain features that are hard to copy: holograms, special inks, tiny print, patterns under ultraviolet light."
---

# Security features

ID documents contain features that are hard to copy: holograms, special inks, tiny print, patterns under ultraviolet light. They were designed for a person who holds the card. A phone camera sees only some of them.

## What a phone can see

| Feature | With a normal phone? | How |
|---------|----------------------|-----|
| **Hologram and similar images** | Partly | Short video while tilting |
| **Color-changing ink** | Partly | Short video while tilting |
| **Second, transparent photo** | Yes | Compare with the main photo |
| **Fine line patterns (guilloche)** | Partly | Sharp close-up |
| **Micro text** | Rarely | Needs a macro photo |
| **Raised print, laser engraving** | Hardly | Light from the side can show it |
| **Watermark, security thread** | No | Needs light from behind |
| **Ultraviolet patterns** | No | Needs a UV lamp |
| **Chip** | **Yes** | [NFC](nfc-chip-reading.md), the strongest feature of all |

Do not promise a customer or a bank that your app "checks 50 security features". Ask which of them really work on a normal phone photo.

## Checking a hologram on video

```mermaid
graph LR
    A["Customer tilts<br/>the card slowly"] --> C{"Does the hologram<br/>change?"}
    C -->|"as expected"| D["Supports a<br/>genuine card"]
    C -->|"no change"| F["Copy or poor light:<br/>try again, then review"]
    style D fill:#10b98126,stroke:#10b981
    style F fill:#f59e0b26,stroke:#f59e0b
```

A cheap sticker also shines. The model has to know the **right** pattern for this document and version, not only that something glitters.

## Knowing what should be there

Each version of a document has its own features at its own places. Good sources:

- The EU's **PRADO** collection, public and free
- **Keesing Documentchecker** and similar commercial databases
- Descriptions published by the issuing authorities

Keep one reference sheet per document version: features, position, what a camera can see, known fakes.

!!! success "Key takeaways"
    - Most features were made for hands and eyes, not for phones.
    - Video with a tilted card can support the check for holograms and inks.
    - The chip replaces almost all of them, where it exists.

<div class="ek-next" markdown>
[NFC chips](nfc-chip-reading.md)
[Document liveness](document-liveness.md)
[Video KYC](../01-identity-verification/vkyc-video-kyc.md)
[ID documents worldwide](id-document-types-worldwide.md)
</div>
