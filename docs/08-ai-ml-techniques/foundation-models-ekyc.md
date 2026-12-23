---
description: "A foundation model has learned from enormous amounts of images or text and can be used for many tasks."
---

# Foundation models

A **foundation model** has learned from enormous amounts of images or text and can be used for many tasks. For a team without millions of labeled IDs this is a great shortcut, as long as you know what it can and cannot do.

## Types and use

| Type | Examples | Use in eKYC |
|------|----------|-------------|
| **Image features** | DINOv2, DINOv3 | Base for liveness, forensics, document search |
| **Image and text** | CLIP, SigLIP 2 | Sorting images by description, base for liveness |
| **Segmentation** | SAM 2 | Cutting out cards, faces and tampered areas, faster labeling |
| **Vision-language models** | Large open and commercial models | Reading unknown documents, helping reviewers |

## Three ways to use one

<ol class="ek-flow ek-flow--numbered">
<li><strong>Frozen</strong>Use the features as they are and train a small classifier. A few hundred examples can be enough.</li>
<li><strong>Adapted</strong>Train small extra parts (adapters, LoRA). Good balance.</li>
<li><strong>Fine-tuned</strong>Train everything with a small learning rate. Best result, most data and care.</li>
</ol>

Start with the first way. It shows within a day whether the features contain what you need.

## Limits

- **They do not know your attacks.** General features help, but liveness still needs real examples of fakes.
- **Size.** Too large for phones. [Distill](knowledge-distillation.md) them into a smaller model.
- **License.** "Open" weights can exclude commercial use or certain purposes. Read the terms and keep a copy.
- **Origin of the data.** Training images were collected from the web. Clarify whether your lawyers accept that.
- **Generated answers.** Vision-language models [invent text](../03-document-verification/document-understanding-models.md) and must not decide alone.
- **Sending IDs to an outside service** is a transfer of personal data. Often a model on your own servers is the only option.

!!! success "Key takeaways"
    - Frozen features and a small classifier are a strong first baseline.
    - They reduce the need for labels. They do not replace attack data.
    - Clarify license, origin and location before you build on them.

<div class="ek-next" markdown>
[Vision transformers](vision-transformers-ekyc.md)
[Knowledge distillation](knowledge-distillation.md)
[Document understanding](../03-document-verification/document-understanding-models.md)
[Few-shot and zero-shot](few-shot-zero-shot.md)
</div>
