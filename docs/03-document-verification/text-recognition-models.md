---
description: "Text recognition reads a small image of one line and returns characters with a confidence value. It is the second step of OCR."
---

# Text recognition models

Text recognition reads a small image of one line and returns characters with a confidence value. It is the second step of [OCR](ocr-pipeline-id-documents.md).

## Well-known models

| Model | Year | Idea | Strength |
|-------|------|------|----------|
| **CRNN** | 2015 | Convolution, then a recurrent network, CTC output | Small, fast, reliable |
| **ABINet** | 2021 | Adds a language model that corrects spelling | Good with damaged words |
| **TrOCR** | 2021 | Transformer: image encoder (DeiT or BEiT), text decoder (RoBERTa or MiniLM) | Strong, also for handwriting. Slower |
| **SVTR** | 2022 | One visual model without a recurrent part | Fast and accurate, used in PaddleOCR |
| **PARSeq** | 2022 | Learns many reading orders at once | Accurate with moderate size |
| **PP-OCRv5** | 2025 | Current PaddleOCR recognizer | One model for several scripts |

!!! warning "Language models guess"
    Models with a built-in language model turn unusual names into common ones: "Jhon" becomes "John". For names and numbers on IDs that is harmful. Prefer models that read what is there, and keep correction for fields with a fixed list.

## Two ways to produce text

| | CTC | Decoder with attention |
|---|-----|------------------------|
| **How** | Reads all positions at once | Writes one character after another |
| **Speed** | Fast | Slower |
| **Typical error** | Drops a doubled letter | Repeats or invents text |
| **Good for** | Numbers, MRZ, short fields | Difficult images, handwriting |

## Tips for ID documents

- **Limit the characters.** A date field contains only digits and separators. An MRZ has 37 possible characters.
- **Train with the right fonts** and with realistic blur, print dots and patterns behind the text. [Synthetic lines](../08-ai-ml-techniques/synthetic-data-generation.md) work very well here.
- **Use the confidence per character.** One weak digit in an ID number is enough reason to ask again.
- **Read several frames** and take the value on which most of them agree.
- **MRZ** deserves its own small model for the OCR-B font, followed by the [check digits](mrz-parsing.md).

!!! success "Key takeaways"
    - Small CTC models are enough for clear print.
    - Avoid automatic spelling correction for names and numbers.
    - Restrict each field to the characters it can contain.

<div class="ek-next" markdown>
[Text detection](text-detection-models.md)
[Many languages](multi-language-ocr.md)
[OCR pipeline](ocr-pipeline-id-documents.md)
[MRZ](mrz-parsing.md)
</div>
