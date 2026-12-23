---
description: "Image generators and online services can produce a picture of an ID card within minutes, with any name and photo, lying on a wooden table. There was never a card."
---

# AI-generated documents

Image generators and online services can produce a picture of an ID card within minutes, with any name and photo, lying on a wooden table. There was never a card. The picture is made to pass upload forms, not to fool a border officer.

## How such pictures are made

| Method | Result |
|--------|--------|
| **Template in an image editor** | Exact layout, often reused by many buyers |
| **Automated services** | Template plus generated face, background and lighting, sold cheaply in large numbers |
| **Image generators** | Realistic scene, frequent mistakes in small text and patterns |
| **Editing by AI** | A real card with a changed field that blends in perfectly |

## Defense, strongest first

1. **Do not accept uploads.** A live capture with [injection protection](../02-biometrics-face/injection-attack.md) means the picture first has to become a physical object or a fake camera stream.
2. **Read the [chip](nfc-chip-reading.md) or a signed code.** Nobody can generate the state's signature.
3. **Ask the [register](document-data-verification.md).** Invented numbers do not exist. Compare **all** fields, because criminals also use real data from leaks together with a new photo.
4. **Search for repetition.** The same background, shadow, hand or signature with different names is a strong sign of a service.
5. **Check the content.** MRZ, barcode and print must agree, and the design must fit the version.
6. **Look for signs of generation** with a trained model: strange micro text, broken patterns, too perfect surfaces, unusual frequencies.

The first three do not depend on how good the generators get. The last one does.

## Repetition as a signal

```mermaid
graph LR
    A["New ID photo"] --> B["Remove the variable fields"]
    B --> C["Compare background,<br/>lighting, position"]
    C -->|"seen before with<br/>another name"| D["Same workshop:<br/>stop and investigate"]
    C -->|new| E["Continue"]
    style D fill:#f43f5e26,stroke:#f43f5e
    style E fill:#10b98126,stroke:#10b981
```

One caught fake then helps to find all others from the same source.

!!! success "Key takeaways"
    - Signatures and registers beat every generator.
    - A number that exists is not enough. Compare name, birth date and photo.
    - Fakes come in series. Look for the series.

<div class="ek-next" markdown>
[Document forensics](document-forensics-overview.md)
[AI-powered fraud](../06-fraud-risk/ai-powered-fraud.md)
[Synthetic identities](../06-fraud-risk/synthetic-identity-fraud.md)
[Deepfake detection](../02-biometrics-face/deepfake-detection.md)
</div>
