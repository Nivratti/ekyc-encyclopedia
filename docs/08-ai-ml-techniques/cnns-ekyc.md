---
description: "A convolutional neural network (CNN) slides small filters over an image and combines what they find into larger patterns."
---

# CNNs

A **convolutional neural network (CNN)** slides small filters over an image and combines what they find into larger patterns. CNNs are fast, learn from moderate amounts of data and run well on phones. That is why they still do most of the image work in eKYC.

## Families and typical use

| Family | Parameters | Typical use |
|--------|------------|-------------|
| **MobileNet** V2, V3 | 2 to 5 million | Live checks on the phone |
| **EfficientNet** B0 to B4 | 5 to 19 million | Document classification, liveness, forensics |
| **ResNet** 18 to 50 | 11 to 26 million | Solid baseline for almost everything |
| **IR-ResNet** 18 to 100 | 24 to 65 million | [Face embeddings](../02-biometrics-face/face-recognition-architectures.md) |
| **ConvNeXt** Tiny, Small | 29 to 50 million | Modern design for servers |

## Strengths and limits

| Strength | Limit |
|----------|-------|
| Finds fine local patterns: edges, print dots, letters | Sees the relation between distant parts late |
| Good results with some thousand examples and pretraining | Pretrained weights are still necessary |
| Supported by every runtime and chip | Older designs waste computing time |

## Choosing one

1. Begin with a **small, pretrained** network and a clean test set.
2. Look at the errors before you take a larger one. Often the data is the problem.
3. Compare networks at the **same speed on your hardware,** not at the same number of parameters. Two networks with equal size can differ by a factor of three in speed.
4. Use a higher **input resolution** when details matter. For print dots and small text it helps more than a deeper network.
5. Compare with a [vision transformer](vision-transformers-ekyc.md) when you have a lot of data or good pretrained weights.

!!! success "Key takeaways"
    - A small pretrained CNN is the right first model.
    - Resolution and data beat depth.
    - Measure speed on the target device.

<div class="ek-next" markdown>
[Vision transformers](vision-transformers-ekyc.md)
[Transfer learning](transfer-learning-ekyc.md)
[Edge deployment](edge-ai-deployment.md)
</div>
