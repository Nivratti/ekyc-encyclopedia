---
description: "Digital tampering changes the image of a document: a new photo, another birth date, a different name."
---

# Digital tampering

**Digital tampering** changes the image of a document: a new photo, another birth date, a different name. Software can find traces of the change, but only while the traces are still in the file.

## Which file do you have?

This question decides what is possible:

| Situation | Digital traces |
|-----------|----------------|
| **Original file or PDF, uploaded** | Often present |
| **Edited image, sent through a messenger** | Weak, because it was compressed again |
| **Edited image, printed or shown on a screen, then photographed** | **Gone.** The new photo is untouched as a file |

In a live camera flow most fakes belong to the last row. Look for the [screen or the print](document-liveness.md) and for contradictions in the content there. The methods below matter most for **uploads**, for example proof of address.

## What to look for

| Method | Finds | Limits |
|--------|-------|--------|
| **File data** | Name of an editing program, impossible dates | Easy to remove. Missing data proves nothing |
| **PDF structure** | Several saved versions, replaced fonts, text over text | Only for real PDFs |
| **Compression traces** | Areas that were compressed differently from the rest | Lost after resizing or strong compression |
| **Noise** | Parts from another camera or without natural noise | Needs good quality |
| **Copied areas** | Background cloned over old text | Repeating security patterns cause false alarms |
| **Font and alignment** | One field with other letters, height or spacing | Personalized fields can differ for good reasons |
| **Learned models** | Combination of all of these, with a map of suspicious pixels | Only reliable for edits similar to the training data |

!!! note "About error level analysis (ELA)"
    ELA saves the image again and shows the differences. It produces impressive pictures, but text and edges light up in genuine images too. Use it as a hint for a person at most, never as an automatic decision.

## Models from research

| Model | Year | Idea |
|-------|------|------|
| **ManTra-Net** | 2019 | Learns traces of many different edits |
| **MVSS-Net** | 2021 | Looks at noise and edges together |
| **CAT-Net** | 2021 | Reads the compression history of JPEG files |
| **TruFor** | 2023 | Combines image and noise fingerprint, and reports how sure it is |

They were trained on general photos. For IDs you need your own examples. Good training data can be made from genuine documents: replace a digit, swap a photo, clone the background, then print, photograph and compress.

## Evaluating a detector

- Separate the result by **type of edit** and by **size** of the changed area. One digit is the hard case.
- Test after the compression that your product applies.
- Keep document types in the test that were not in the training.
- Report false alarms on genuine documents of poor quality. They decide whether the tool is usable.

!!! success "Key takeaways"
    - A photographed fake has no digital traces left.
    - Agreement between print, code and register beats pixel analysis.
    - ELA is a hint, not evidence.
    - Train and test with IDs, not with holiday photos.

<div class="ek-next" markdown>
[Document forensics](document-forensics-overview.md)
[Document liveness](document-liveness.md)
[Proof of address](address-verification.md)
[AI-generated documents](synthetic-document-detection.md)
</div>
