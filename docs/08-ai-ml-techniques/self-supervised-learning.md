---
description: "Labels are expensive. Self-supervised learning lets a model learn from images without labels, by giving it a puzzle that the image itself can solve."
---

# Self-supervised learning

Labels are expensive. **Self-supervised learning** lets a model learn from images without labels, by giving it a puzzle that the image itself can solve. Afterwards a small labeled set is enough for the real task.

## Three kinds of puzzles

| Idea | Methods | What the model learns |
|------|---------|-----------------------|
| **Fill in the gap** | MAE, BEiT | Predict hidden parts of an image. Good for structure and texture |
| **Same or different** | SimCLR, MoCo | Two versions of one image belong together |
| **Agree with yourself** | BYOL, DINO, DINOv2 | Teacher and student versions of one network agree |

## The usual plan

<ol class="ek-flow ek-flow--numbered">
<li><strong>Pretrain</strong>With many unlabeled images from your own domain, or take existing weights.</li>
<li><strong>Fine-tune</strong>With a small labeled set.</li>
<li><strong>Evaluate</strong>On devices and attacks the model has not seen.</li>
</ol>

Ready-made weights such as DINOv2 often make step 1 unnecessary. Own pretraining is worth it when your images are very different from photos on the internet, for example infrared or document close-ups.

## A trap for liveness

Many methods teach that an image and its blurred, recolored or compressed version are **the same**. For liveness and forgery detection these differences are the evidence. Choose changes that do not erase the clues: crops and flips are fine, strong blur and color shifts are not. Masked prediction (MAE) avoids the problem.

## No labels does not mean no rules

Unlabeled customer photos are still personal and biometric data. You need a legal basis to use them for training. "We already have them" is not one.

!!! success "Key takeaways"
    - Replaces most labels, not all of them.
    - Try existing weights first.
    - Do not train the model to ignore the clues you need.

<div class="ek-next" markdown>
[Transfer learning](transfer-learning-ekyc.md)
[Active learning](active-learning.md)
[Vision transformers](vision-transformers-ekyc.md)
</div>
