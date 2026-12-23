---
description: "A selfie shows a face with several hundred pixels. The photo on an ID card is the size of a thumbnail, printed with dots, covered by plastic and photographed with a phone."
---

# Low-quality ID photos

A selfie shows a face with several hundred pixels. The photo on an ID card is the size of a thumbnail, printed with dots, covered by plastic and photographed with a phone. Matching the two is the everyday problem of eKYC.

## The gap

| | ID photo | Selfie |
|---|----------|--------|
| **Face size** | Often 80 to 200 pixels wide | 300 pixels and more |
| **Way to the file** | Studio, print, plastic, phone camera | Phone camera |
| **Typical damage** | Print dots, glare, hologram, scratches, faded colors | Motion blur, uneven light |
| **Color** | Shifted, sometimes gray | Natural |

## Four ways to close it, best first

1. **Use a better source.** The [chip photo](../03-document-verification/nfc-chip-reading.md) or a photo from a government register is digital and larger. Nothing in software beats this.
2. **Capture better.** Ask for a close, sharp photo without glare. The page on [document capture](../03-document-verification/document-capture-quality.md) shows how. A card that fills the frame at 1,000 pixels or more leaves a face of about 200 pixels.
3. **Use a model trained for mixed quality.** Quality-aware losses such as [AdaFace](face-recognition-architectures.md) and training with blurred, small and printed faces help.
4. **Measure quality and react.** When the ID photo is too poor, ask for another photo or document. Do not guess.

## Do not repair faces with AI

Tools such as GFPGAN or CodeFormer produce beautiful sharp faces from blurred ones. They fill missing details with what a typical face looks like. The result can look like someone else, or make two different people look more alike.

!!! danger "Generated detail is not evidence"
    Never use restored or upscaled faces for the match decision. Showing them to a reviewer as if they were the original is equally misleading.

Simple steps are fine: straighten the card, correct the color, resize with a normal method, reduce print dots slightly. Test whether they help. With modern models they often change little.

## Test it properly

- Build a test set of **real** selfie and ID pairs, by document type.
- Report the false non-match rate at your threshold for each document. One card design is often much worse than the rest.
- Check impostor pairs as well. A model that gives every blurred face a high score looks good only until you do.

!!! success "Key takeaways"
    - Better input beats clever processing.
    - Use a model that has seen poor photos during training.
    - AI restoration invents details and must not influence the decision.

<div class="ek-next" markdown>
[Old ID photos](cross-age-face-matching.md)
[Image quality](face-quality-assessment.md)
[Architectures and losses](face-recognition-architectures.md)
[Document capture](../03-document-verification/document-capture-quality.md)
</div>
