---
description: "A vision transformer (ViT) cuts an image into small squares and lets every square look at every other one."
---

# Vision transformers

A **vision transformer (ViT)** cuts an image into small squares and lets every square look at every other one. It understands relations across the whole image early, for example between a face and the edge of a phone around it.

## Compared with CNNs

| | CNN | Vision transformer |
|---|-----|--------------------|
| **Sees first** | Small details | The whole image |
| **Needs** | Moderate data | Much data, or good pretraining |
| **On phones** | Fast | Slower, small versions work |
| **Pretrained weights** | ImageNet and similar | Very strong: DINOv2, CLIP, SigLIP |
| **Good at** | Texture, speed | Context, difficult and new situations |

The gap is small when both start from good weights. Many modern networks mix both ideas.

## Where they help in eKYC

| Task | Why |
|------|-----|
| **Liveness on unknown devices** | Pretrained transformers lead [cross-dataset tests](../02-biometrics-face/domain-generalization-liveness.md) |
| **Document understanding** | Text, position and image in one model |
| **Forgery detection** | Compares distant regions: is this font the same as over there? |
| **Text recognition** | Used in SVTR, PARSeq and TrOCR |

## Practical notes

- **Patch size matters.** Squares of 16 × 16 pixels lose print dots. Use a higher resolution or smaller patches.
- **Compute grows quickly with the resolution:** twice the width and height means four times as many squares and up to sixteen times as much attention work.
- **Train carefully:** small learning rate, warm-up, strong augmentation. Fine-tuning only the last blocks or using adapters (LoRA) saves memory.
- **Attention maps** look like an explanation but are only a hint. See [explainable AI](explainable-ai-ekyc.md).

!!! success "Key takeaways"
    - The strength comes from pretraining on huge collections.
    - Good for context and for unknown situations.
    - Check resolution, patch size and speed before you commit.

<div class="ek-next" markdown>
[CNNs](cnns-ekyc.md)
[Foundation models](foundation-models-ekyc.md)
[Self-supervised learning](self-supervised-learning.md)
</div>
