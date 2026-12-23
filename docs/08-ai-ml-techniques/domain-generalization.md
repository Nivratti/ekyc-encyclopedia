---
description: "A model learns from the data it gets, including things that do not matter: this camera, that room, this printer. When they change, it fails."
---

# Domain generalization

A model learns from the data it gets, including things that do not matter: this camera, that room, this printer. When they change, it fails. **Domain generalization** makes it work in places it has never seen.

## What changes in eKYC

| Component | Typical change |
|-----------|----------------|
| **Liveness** | New phones, screens, printers and masks |
| **Face matching** | Other age groups, other ID photos |
| **Text recognition** | New card design, other font, other light |
| **Forgery detection** | New editing tools |
| **Document type** | New version of a card |

## Three steps before you change the training

1. **Prove the problem.** Split the test by device, country and time. A model with 99% overall can have 80% on one phone.
2. **Find the shortcut.** What do the wrong cases have in common? Can a model guess the *source* of an image? Then your classifier can use it, too.
3. **Fix the data.** Record real and fake with the same devices. Add the missing variety.

## Methods

| Method | Idea |
|--------|------|
| **More variety** | Real data first, then [augmentation](data-augmentation-ekyc.md) |
| **Balanced sampling** | Each batch contains all sources equally |
| **Hide the source** | A second network tries to guess the source, the first one learns to prevent it |
| **Strong pretraining** | Features from [very large collections](foundation-models-ekyc.md) |
| **Averaging weights** | The mean of several training states is often more stable |

The first two bring the most and are often skipped.

## If you know the target

When you know where the model will work, a **few examples** from there help more than any general method. This is called domain adaptation. Collect 50 to 500 labeled cases from the new phone or country, fine-tune, and test again.

For liveness, a separate page shows [methods and benchmark results](../02-biometrics-face/domain-generalization-liveness.md).

!!! success "Key takeaways"
    - Test across devices, places and time, not on a random split.
    - Remove shortcuts from the data before you try clever training.
    - A few examples from the target are worth a lot.

<div class="ek-next" markdown>
[Liveness benchmark](../02-biometrics-face/domain-generalization-liveness.md)
[Data augmentation](data-augmentation-ekyc.md)
[Evaluation method](evaluation-methodology.md)
[Drift and retraining](model-drift-retraining.md)
</div>
