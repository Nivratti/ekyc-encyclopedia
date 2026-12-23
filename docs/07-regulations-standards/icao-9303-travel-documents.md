---
description: "ICAO Doc 9303 is the reason why a passport from any country can be read anywhere."
---

# ICAO 9303 - travel documents

**ICAO Doc 9303** is the reason why a passport from any country can be read anywhere. It defines the size, the photo, the machine-readable zone and the chip of passports, ID cards and visas.

## What it defines

| Topic | Content | Read more |
|-------|---------|-----------|
| **Size and layout** | TD1 cards, TD2 cards, TD3 passports | Figure below |
| **Machine-readable zone** | Characters, order, check digits, OCR-B font | [MRZ](../03-document-verification/mrz-parsing.md) |
| **Chip data** | Data groups DG1 to DG16 | [NFC chips](../03-document-verification/nfc-chip-reading.md) |
| **Chip security** | Passive, active and chip authentication, PACE | [NFC chips](../03-document-verification/nfc-chip-reading.md) |
| **Photo** | Frontal, neutral expression, even light | [Image quality](../02-biometrics-face/face-quality-assessment.md) |
| **Seals for paper** | Signed 2D barcodes on visas and certificates | [Barcodes](../03-document-verification/barcode-qr-reading.md) |

<figure class="ek-chart" markdown>
![Three document sizes drawn to scale: TD1 85.6 by 54 mm, TD2 105 by 74 mm and TD3 125 by 88 mm](../assets/images/document-sizes-light.svg#only-light)
![Three document sizes drawn to scale: TD1 85.6 by 54 mm, TD2 105 by 74 mm and TD3 125 by 88 mm](../assets/images/document-sizes-dark.svg#only-dark)
<figcaption>Drawn to scale. TD1 has the size of a bank card, TD3 is the photo page of a passport.</figcaption>
</figure>

## What is new

- **PACE** replaces the older BAC method for opening the chip. New passports may drop BAC, so readers must support PACE.
- **A new format for the face photo in the chip.** Passports move from ISO/IEC 19794-5 to ISO/IEC 39794-5 between 2026 and 2030. Chip readers have to understand both.
- **Digital Travel Credentials** put a signed copy of the passport data on a phone.

!!! success "Key takeaways"
    - One standard covers print, codes and chip of travel documents.
    - Support PACE and both photo formats in your chip reader.
    - The size tells you which MRZ layout to expect.

<p class="ek-sources" markdown="span">**Source:** [ICAO Doc 9303](https://www.icao.int/publications/doc-series/doc-9303), free to download in 13 parts.</p>

<div class="ek-next" markdown>
[MRZ](../03-document-verification/mrz-parsing.md)
[NFC chips](../03-document-verification/nfc-chip-reading.md)
[ID documents worldwide](../03-document-verification/id-document-types-worldwide.md)
</div>
