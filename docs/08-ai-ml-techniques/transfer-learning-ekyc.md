---
description: "Transfer learning starts from a model that already knows something useful and adapts it to your task."
---

# Transfer learning

**Transfer learning** starts from a model that already knows something useful and adapts it to your task. Hardly any eKYC model is trained from zero, because nobody has enough labeled IDs and attacks.

## How far to adapt

| Your data | Similar to the original task? | Do this |
|-----------|-------------------------------|---------|
| Little | Yes | Freeze the network, train only the last layer |
| Little | No | Freeze the first layers, train the rest gently, vary the images a lot |
| Much | Yes | Fine-tune everything with a small learning rate |
| Much | No | Fine-tune everything, longer |

## Good starting points

| Task | Start from |
|------|------------|
| **Liveness, document type, forgery** | ImageNet weights or [foundation models](foundation-models-ekyc.md) |
| **Face matching** | A recognition model trained on many identities |
| **Text recognition** | A model trained on synthetic text, then real document lines |
| **Field extraction** | A layout model trained on documents |

A **face recognition** model is a poor start for liveness. It was trained to ignore light, print and image quality, which are the clues that liveness needs.

## Recipe

1. Train only the new last layer for a few rounds.
2. Then release the rest with a learning rate 10 to 100 times smaller.
3. Use smaller rates for early layers than for late ones.
4. Stop when the result on the validation set no longer improves.
5. Compare with the starting model on **old** data. It may have forgotten something.

Use the same preprocessing as the original model: size, color order and scaling. A mistake here costs more accuracy than any clever schedule.

## Rights

Weights have licenses, and the images behind them have a history. Well-known face datasets were withdrawn or are limited to research. Write down the origin of every weight file that goes into a product.

!!! success "Key takeaways"
    - Never start from zero without a reason.
    - Little data: adapt little. Much data: adapt more, gently.
    - Do not build liveness on a recognition network.

<div class="ek-next" markdown>
[Self-supervised learning](self-supervised-learning.md)
[Foundation models](foundation-models-ekyc.md)
[Data augmentation](data-augmentation-ekyc.md)
</div>
