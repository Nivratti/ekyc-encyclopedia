---
description: "Most liveness models are ordinary image networks trained for one question: real or fake?"
---

# Liveness model architectures

Most liveness models are ordinary image networks trained for one question: real or fake? The differences lie in **what** they are asked to predict during training and **how much** data they have seen before. Both matter more than the name of the network.

## Four families

| Family | Idea | Good for |
|--------|------|----------|
| **Plain classifier** | A normal network (ResNet, MobileNet, EfficientNet) with one output | Simple start, easy to run on a phone |
| **Extra supervision** | The network also predicts a depth map, a mask of fake pixels or the attack type | Better use of little data |
| **Domain generalization** | Training forces the network to ignore the camera and the room | Unknown phones and places |
| **Pretrained large models** | A vision transformer or CLIP, trained on huge image collections, is fine-tuned | Best results in cross-dataset tests, higher cost |

## Extra supervision in one picture

```mermaid
graph LR
    A["Face with some<br/>background"] --> B["Shared network"]
    B --> C["Real or fake"]
    B --> D["Depth map:<br/>face or flat"]
    B --> E["Where is the<br/>fake material?"]
    C --> F["Combined loss"]
    D --> F
    E --> F
```

The extra outputs are used for training only. They push the network to look at real clues instead of the background, and they can help a reviewer to understand a decision.

## Well-known designs

| Design | Year | Main idea |
|--------|------|-----------|
| **Auxiliary supervision** (Liu and others) | 2018 | Depth and pulse signal as extra targets |
| **CDCN** | 2020 | Central difference convolution finds fine patterns |
| **SSDG** | 2020 | Real faces from all sources form one group, fakes may spread |
| **ViT with adapters** (ViTAF) | 2022 | Transformer that adapts with very few examples |
| **FLIP** | 2023 | Image and text encoder of CLIP, with descriptions of real and fake faces |

Compare them on [cross-dataset tests](domain-generalization-liveness.md), not on results within one dataset. There, almost every network is nearly perfect.

## Choosing for production

1. **Start with a small pretrained network** and good, diverse data. It is often enough.
2. **Use several crops or scales:** one of the face, one with surroundings. Fakes show in both.
3. **Combine frames.** Three to five frames of one recording give a steadier score than one.
4. **Combine models only when their errors differ.** Two copies of the same idea add cost without safety.
5. **Measure on the phone** you want to support, with the real camera pipeline.

A small model on the device can guide the user. The **decision** belongs on the server, where nobody can tamper with it.

!!! success "Key takeaways"
    - Data and supervision matter more than the network's name.
    - Extra tasks such as depth help when data is limited.
    - Large pretrained models generalize best and cost most.
    - Decide on the server.

<p class="ek-sources" markdown="span">**Papers:** [CDCN](https://arxiv.org/abs/2003.04092), [SSDG](https://arxiv.org/abs/2004.14043), [FLIP](https://arxiv.org/abs/2309.16649).</p>

<div class="ek-next" markdown>
[What models look for](face-anti-spoofing-features.md)
[Domain generalization](domain-generalization-liveness.md)
[Vision transformers](../08-ai-ml-techniques/vision-transformers-ekyc.md)
[Edge deployment](../08-ai-ml-techniques/edge-ai-deployment.md)
</div>
