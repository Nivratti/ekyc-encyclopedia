---
description: "An Indian voter ID, a Thai ID card and an Emirates ID each show two scripts on one card."
---

# Many languages and scripts

An Indian voter ID, a Thai ID card and an Emirates ID each show two scripts on one card. Reading them is harder than reading English, but the second script also helps: it gives you the same name twice.

## What makes each script difficult

| Script | Difficulty |
|--------|------------|
| **Latin with accents** | é, ş, ł and ñ are easily lost. The MRZ writes them differently |
| **Devanagari and other Indian scripts** | Vowel signs above and below, joined letters, a line along the top |
| **Arabic, Persian, Urdu** | Right to left, joined letters, dots decide the letter, numbers run left to right |
| **Chinese** | Thousands of characters, many differ by one stroke |
| **Japanese** | Three scripts mixed |
| **Thai** | No spaces between words, marks above and below |
| **Cyrillic** | Letters that look Latin but are not: А, В, Е, О, Р, С |

## Tools

| Tool | Note |
|------|------|
| **PaddleOCR** | More than 100 languages, small models, active development |
| **Tesseract** | Many languages, best on clean scans, weaker on photos |
| **EasyOCR** | More than 80 languages, simple to use |
| **Cloud services** | Broad support. Check where images are processed |
| **AI4Bharat and Bhashini** | Models for Indian languages |

Always test with photos of real cards. Results on clean text say little.

## Numbers and dates

| Trap | Example |
|------|---------|
| **Other digits** | Arabic ٤ is 4, Persian ۴ is 4, Devanagari ४ is 4 |
| **Thai Buddhist calendar** | 2569 is 2026 (subtract 543) |
| **Hijri calendar** | Used on Saudi documents, often together with the Gregorian date |
| **Persian and Nepali calendars** | Year and month boundaries differ |
| **Japanese eras** | Reiwa 8 is 2026 |

Convert once, store the ISO date, and keep the original text.

## Comparing names across scripts

One name has several correct spellings in Latin letters: Mohammed, Muhammad, Mohamed. Compare step by step:

1. Use the Latin spelling on the document or in the MRZ, if there is one.
2. Otherwise convert with a standard table, and remember that the result is only a proposal.
3. Compare with a tolerant method, by word and regardless of order.
4. Send clear differences to a person who reads the script.

Do not reject a customer because two official spellings differ.

!!! success "Key takeaways"
    - Two scripts on one card are a free cross-check.
    - Digits and calendars cause more errors than letters.
    - Name comparison across scripts needs tolerance and a human fallback.

<div class="ek-next" markdown>
[Text recognition](text-recognition-models.md)
[OCR pipeline](ocr-pipeline-id-documents.md)
[ID documents worldwide](id-document-types-worldwide.md)
[Sanctions screening](../01-identity-verification/sanctions-screening.md)
</div>
