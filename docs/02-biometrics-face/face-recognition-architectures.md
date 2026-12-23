---
description: "A face recognition model has two parts that matter: the backbone, which turns the image into an embedding, and the loss, which teaches it what \"the same person\" means."
---

# Face recognition: architectures and losses

A face recognition model has two parts that matter: the **backbone**, which turns the image into an embedding, and the **loss**, which teaches it what "the same person" means. For most teams the data and the loss make a bigger difference than the newest backbone.

## Loss functions

All modern losses place embeddings on a sphere and push people apart by an angle.

| Loss | Year | Idea |
|------|------|------|
| **Softmax** | before 2016 | Plain classification. Separates people, but only just |
| **SphereFace** | 2017 | Multiplies the angle by a factor. Strong, but unstable to train |
| **CosFace** | 2018 | Subtracts a margin from the cosine |
| **ArcFace** | 2019 | Adds a margin to the angle. Today's common baseline |
| **MagFace** | 2021 | Longer embeddings for better photos, so the length shows the quality |
| **ElasticFace** | 2022 | Draws the margin at random for each sample |
| **AdaFace** | 2022 | Adjusts the margin to the image quality |

### Why AdaFace interests eKYC

ID photos are often small and faded. During training, AdaFace estimates quality from the length of the embedding. It focuses on hard examples when the photo is good, and does not force the model to learn from photos in which nobody could recognize the person. The gain shows mostly on low-quality benchmarks. It does not replace a test with your own ID photos.

## Backbones

The improved ResNet family (IR) is the usual choice on servers. Input is 112 × 112, output is 512 numbers.

| Backbone | Parameters | Compute (multiply-adds) | Typical use |
|----------|------------|-------------------------|-------------|
| **MobileFaceNet** | 1 million | 0.2 billion | Phones |
| **IR-18** | 24 million | 2.6 billion | Small servers |
| **IR-34** | 34 million | 4.5 billion | Balanced |
| **IR-50** | 44 million | 6.3 billion | Servers |
| **IR-100** | 65 million | 12.1 billion | Best accuracy |

Vision transformers reach similar accuracy when the training set is very large. With a few million photos, convolutional networks are easier to train and faster on normal processors.

Measure speed on your own hardware with your own runtime. Numbers from papers depend on batch size, precision and drivers.

## Training in short

```mermaid
graph LR
    A["Aligned faces<br/>with person IDs"] --> B["Light changes:<br/>flip, blur, resize, JPEG"]
    B --> C["Backbone"]
    C --> D["512-number<br/>embedding"]
    D --> E["Margin loss<br/>s = 64, m = 0.5"]
    E -->|"update"| C
```

- **Clean labels matter most.** Mixed-up identities hurt more than a smaller dataset.
- **Add low quality on purpose:** downscale, compress and blur some photos, because ID photos look like that.
- **Fine-tune with care.** A few thousand customer pairs can damage a good general model. Always compare before and after on a fixed test set.
- **The classification head is discarded** after training. Only the backbone goes into production.

## Reading benchmarks

| Benchmark | Tests | Problem |
|-----------|-------|---------|
| **LFW** | General faces | Solved, everybody has 99.8% |
| **CFP-FP, CPLFW** | Side views | Useful for selfies held at an angle |
| **AgeDB-30, CALFW** | Age differences | Useful, but good photo quality |
| **IJB-B, IJB-C** | Mixed quality | Best public indicator, look at low false match rates |
| **TinyFace** | Very small faces | Close to poor ID photos |

None of them contains photos of printed ID cards. Your own set of selfie and ID pairs decides.

!!! success "Key takeaways"
    - ArcFace is the common baseline. Quality-aware losses help with weak ID photos.
    - Good data beats a bigger backbone.
    - Ignore LFW, and test at the false match rate you will use.

<p class="ek-sources" markdown="span">**Papers:** [ArcFace](https://arxiv.org/abs/1801.07698), [AdaFace](https://arxiv.org/abs/2204.00964), [MagFace](https://arxiv.org/abs/2103.06627).</p>

<div class="ek-next" markdown>
[Face recognition](face-recognition-overview.md)
[Low-quality ID photos](cross-quality-face-matching.md)
[Transfer learning](../08-ai-ml-techniques/transfer-learning-ekyc.md)
[Optimization and quantization](../08-ai-ml-techniques/model-optimization-quantization.md)
</div>
