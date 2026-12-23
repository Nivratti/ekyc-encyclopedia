---
description: "In multi-task learning one network learns several related tasks at the same time."
---

# Multi-task learning

In **multi-task learning** one network learns several related tasks at the same time. It has to find features that serve all of them, which makes it more robust, and at run time one network does the work of several.

## An example

```mermaid
graph LR
    A["Selfie"] --> B["Shared network"]
    B --> C["Live or fake"]
    B --> D["Depth map"]
    B --> E["Type of attack"]
    B --> F["Image quality"]
```

| Combination | Why it helps |
|-------------|--------------|
| **Liveness and depth** | Forces the network to understand shape |
| **Liveness and attack type** | "Print" and "screen" leave different traces |
| **Face detection and landmarks** | Both need the same features |
| **Document type and side** | One pass instead of two |
| **Forged or not, and where** | A map of the suspicious area also helps reviewers |

## When tasks disturb each other

Not every pair fits. Recognition wants to **ignore** light and image quality, liveness needs exactly these clues. One shared network for both usually makes both worse. Signs of a conflict: one task improves while the other falls, whatever weights you choose.

## Balancing the tasks

```
total loss = w1 × loss of task 1 + w2 × loss of task 2 + ...
```

- Bring the losses to a similar size first.
- Give the main task the largest weight.
- Train each task alone once. This is your comparison.
- Not every image needs all labels. Skip the missing part of the loss.

!!! success "Key takeaways"
    - Works well for tasks that need the same clues.
    - Keep recognition and liveness apart.
    - Always compare with single-task models.

<div class="ek-next" markdown>
[Liveness architectures](../02-biometrics-face/liveness-model-architectures.md)
[Transfer learning](transfer-learning-ekyc.md)
[Optimization and quantization](model-optimization-quantization.md)
</div>
