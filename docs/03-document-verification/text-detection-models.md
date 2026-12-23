---
description: "Text detection finds where text is, before another model reads it. The result is a box or polygon around every line or word."
---

# Text detection models

Text detection finds **where** text is, before another model reads it. The result is a box or polygon around every line or word.

## Well-known models

| Model | Year | Idea |
|-------|------|------|
| **EAST** | 2017 | Predicts boxes directly in one step. Fast, older |
| **CRAFT** | 2019 | Finds single characters and the links between them. Good with curved or irregular text |
| **PSENet** | 2019 | Grows text areas from small kernels, so that close lines stay separate |
| **DBNet** and **DBNet++** | 2020, 2022 | Learns a soft threshold together with the text map. Fast and accurate, the base of many products |
| **PP-OCRv5 detector** | 2025 | Current detector in PaddleOCR, in a small and a large version |

For a straight ID card the choice hardly matters. All of them find printed lines on a good photo.

## What matters on ID documents

| Topic | Advice |
|-------|--------|
| **Resolution** | Small print disappears when the photo is scaled down. Use at least 1,000 pixels across the card |
| **Background** | Fine patterns and holograms look like text. Train with real IDs |
| **Known layout** | After classification you know where fields are. Search there first |
| **Overlapping stamps** | Common on paper documents. Test them separately |
| **Vertical text** | Some documents print numbers along the edge |
| **MRZ** | Find it with its own detector or by its fixed position |

## Tuning without training

- **Lower the box threshold** when faint text is missed.
- **Enlarge the boxes slightly.** Cut-off edges are a frequent reason for reading errors.
- **Merge** words that belong to one line, and split a line at large gaps.

Measure the effect on the **final fields**, not on the box score. A perfect box around the wrong text helps nobody.

!!! success "Key takeaways"
    - DBNet-type detectors are a solid default.
    - Resolution and box margins matter more than the model.
    - Use the known layout after you have classified the document.

<div class="ek-next" markdown>
[Text recognition](text-recognition-models.md)
[OCR pipeline](ocr-pipeline-id-documents.md)
[Many languages](multi-language-ocr.md)
</div>
