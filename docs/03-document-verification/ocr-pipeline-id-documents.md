---
description: "OCR turns the photo of a document into text. For eKYC that is only half of the job: you need to know which text is the name, the birth date or the number, and whether it can be right."
---

# OCR pipeline for ID documents

**OCR** turns the photo of a document into text. For eKYC that is only half of the job: you need to know **which** text is the name, the birth date or the number, and whether it can be right.

## The steps

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Prepare</strong>Straighten the card and identify the document.</li>
<li><strong>Find text</strong>Mark every line of text.</li>
<li><strong>Read</strong>Turn each line into characters.</li>
<li><strong>Assign</strong>Name, birth date, number, expiry.</li>
<li><strong>Validate</strong>Check digits, formats, agreement between fields.</li>
<li><strong>Confirm</strong>Show uncertain fields to the customer or a reviewer.</li>
</ol>

Before you start with printed text, look for something better: an [MRZ](mrz-parsing.md), a [barcode](barcode-qr-reading.md) or a [chip](nfc-chip-reading.md). They are made for machines.

## Finding and reading text

| Step | Common models | Page |
|------|---------------|------|
| **Find text** | DBNet, CRAFT, the detector inside PaddleOCR | [Text detection](text-detection-models.md) |
| **Read text** | CRNN, SVTR, PARSeq, TrOCR | [Text recognition](text-recognition-models.md) |
| **Both, ready to use** | PaddleOCR, Tesseract, cloud services | [Many languages](multi-language-ocr.md) |

## Assigning fields

| Method | How it works | Good for | Weak point |
|--------|--------------|----------|------------|
| **Template** | Fixed positions for each document version | The documents you see most | New design, new template |
| **Labels nearby** | Look for "Date of birth" and take the text beside it | Many documents | Labels in other languages |
| **Layout model** | Learns from examples (LiLT, LayoutLMv3) | Changing layouts | Needs labeled data |
| **Vision-language model** | Asks a large model for the fields | Rare documents | Can invent plausible text |

A practical mix: templates for the ten most common documents, a model for the rest.

!!! danger "Never trust a language model without a check"
    Large models fill gaps with something plausible. An unreadable digit becomes a readable one. Compare every value with a second source: check digits, a classic OCR reading, the barcode or the register.

## Validation catches most errors

| Rule | Example |
|------|---------|
| **Check digit** | MRZ, Aadhaar (Verhoeff), many national numbers |
| **Pattern** | PAN has five letters, four digits, one letter |
| **Agreement** | Birth date in print, MRZ and barcode are the same |
| **Logic** | Issue date before expiry, holder born before issue |
| **Known list** | Issuing state, country code |
| **Letter or digit** | O and 0, I and 1, B and 8, depending on the field |

**Dates need care.** 04/05/1990 has two meanings. The document type tells you which one applies. Store dates as `1990-05-04`.

## Measuring it

Count **whole fields**, not characters. A birth date with one wrong digit is a wrong birth date. Report for each document type:

- share of correct fields, per field
- share of documents with **all** required fields correct
- share of errors the system noticed itself. Silent errors are the expensive ones

Use photos from real customers' phones. Scans are far too easy.

!!! success "Key takeaways"
    - Codes and chips first, printed text second.
    - Validation rules are cheaper than a better model.
    - Measure complete fields and silent errors.
    - Let customers confirm uncertain data, but log what they changed.

<div class="ek-next" markdown>
[Document understanding](document-understanding-models.md)
[MRZ](mrz-parsing.md)
[Check the data](document-data-verification.md)
[Capture and quality](document-capture-quality.md)
</div>
