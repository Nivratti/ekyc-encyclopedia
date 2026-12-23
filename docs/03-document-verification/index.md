---
description: "These pages follow an ID document through the system: taking a good photo, reading the data, finding fakes and comparing the result with an official source."
---

# Documents

These pages follow an ID document through the system: taking a good photo, reading the data, finding fakes and comparing the result with an official source.

<div class="ek-figs ek-figs--four" markdown>
<figure class="ek-fig" markdown>
![The whole card, sharp and complete](../assets/images/doc-good.svg)
<figcaption><strong>Capture</strong>A sharp, complete photo.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![One line of text is marked](../assets/images/doc-text-edit.svg)
<figcaption><strong>Read and compare</strong>Do print and codes agree?</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A card on a computer screen](../assets/images/doc-screen.svg)
<figcaption><strong>Original?</strong>No screen, no copy.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![The photo on the card is marked](../assets/images/doc-photo-swap.svg)
<figcaption><strong>Unchanged?</strong>Photo and text are real.</figcaption>
</figure>
</div>

!!! tip "If you remember only one thing"
    Data with a digital signature, from a chip or a signed code, beats every analysis of a photo. Use it whenever the document offers it.

## Start here

<div class="ek-cards ek-cards--three" markdown>
[:lucide-camera: **Capture and quality** <span>What a usable photo looks like, with code.</span>](document-capture-quality.md){ .ek-card }
[:lucide-nfc: **NFC chips** <span>The strongest check, step by step.</span>](nfc-chip-reading.md){ .ek-card }
[:lucide-search-check: **Document forensics** <span>Kinds of fraud and the best evidence against each.</span>](document-forensics-overview.md){ .ek-card }
</div>

## All pages

**Capture**

- [Capture and quality](document-capture-quality.md), [classification](document-classification.md), [ID documents worldwide](id-document-types-worldwide.md)

**Read the text**

- [OCR pipeline](ocr-pipeline-id-documents.md): from photo to validated fields
- [Text detection](text-detection-models.md) and [text recognition](text-recognition-models.md) models
- [Document understanding](document-understanding-models.md): layout and vision-language models
- [Many languages](multi-language-ocr.md): scripts, digits, calendars, names

**Read the codes**

- [MRZ](mrz-parsing.md), [barcodes and QR codes](barcode-qr-reading.md), [NFC chips](nfc-chip-reading.md)

**Spot fakes**

- [Document forensics](document-forensics-overview.md): overview
- [Digital tampering](digital-tampering-detection.md), [document liveness](document-liveness.md), [security features](security-feature-validation.md), [AI-generated documents](synthetic-document-detection.md)

**Verify and run**

- [Check the data](document-data-verification.md) and [proof of address](address-verification.md)
- [Processing at scale](document-processing-at-scale.md) and [vendors](document-verification-vendors.md)
