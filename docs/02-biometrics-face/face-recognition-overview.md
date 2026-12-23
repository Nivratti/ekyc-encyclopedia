---
description: "Face recognition turns a face into a list of numbers, an embedding, so that two photos of one person give similar numbers and photos of two people do not. eKYC uses it to compare a selfie with the photo on an ID."
---

# Face recognition

**Face recognition** turns a face into a list of numbers, an **embedding**, so that two photos of one person give similar numbers and photos of two people do not. eKYC uses it to compare a selfie with the photo on an ID.

## The idea in one picture

<div class="ek-figs ek-figs--two" markdown>
<figure class="ek-fig" markdown>
![Two photos of the same man, one with glasses, marked as a match](../assets/images/pair-match.svg)
<figcaption><strong><span class="ek-dot ek-dot--ok"></span>Same person</strong>Different clothes, glasses and background, but close embeddings.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Photos of a man and a woman, marked as no match](../assets/images/pair-no-match.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Different people</strong>Embeddings point in different directions.</figcaption>
</figure>
</div>

## From photo to decision

<ol class="ek-flow ek-flow--numbered" markdown>
<li markdown="span"><strong>Align</strong>[Detect](face-detection.md) and [align](face-alignment-preprocessing.md) the face to 112 × 112 pixels.</li>
<li markdown="span"><strong>Embed</strong>A neural network returns 512 numbers.</li>
<li markdown="span"><strong>Compare</strong>Cosine similarity between the two embeddings.</li>
<li markdown="span"><strong>Decide</strong>Above the [threshold](face-matching-thresholds.md) means the same person.</li>
</ol>

The network never saw your customer during training. It learned from millions of photos **what makes people different**, and applies this to new faces.

## How the network learns

Training shows the network photos of many people and asks: who is this? A **margin loss** makes the task harder on purpose. The network has to keep each person clearly apart from all others, not only slightly.

The best-known margin loss is **ArcFace** (2019). It adds a small angle *m* between a photo and its own class:

```
loss = -log( exp(s · cos(θ + m)) / ( exp(s · cos(θ + m)) + Σ exp(s · cos θ_other) ) )

θ        angle between the embedding and the center of the right person
θ_other  angles to all other people
s = 64   scale,  m = 0.5  margin in radians
```

Later methods such as **AdaFace** change the margin with the image quality. See [architectures and losses](face-recognition-architectures.md).

## Training data and the law

| Dataset | Size | Status |
|---------|------|--------|
| **CASIA-WebFace** | 0.5 million photos, 10,575 people | Research |
| **VGGFace2** | 3.3 million photos, 9,131 people | Original download withdrawn |
| **MS-Celeb-1M** and cleaned versions | 5.8 million photos, 85,000 people (MS1MV2) | Withdrawn by Microsoft in 2019, copies still circulate |
| **Glint360K** | 17 million photos, 360,000 people | Research |
| **WebFace42M** | 42 million photos, 2 million people | Research agreement |

These photos came from the internet without consent. The code of a model may be open while the weights are restricted to research. A commercial product needs licensed data or licensed weights, and a written record of where they come from.

## Where it still fails

| Case | What happens | What helps |
|------|--------------|------------|
| **Identical twins** | High score, and both are alive | Document data, chip, other biometrics. No threshold solves it |
| **Close relatives** | Higher scores than strangers | Strict false match rate |
| **Very old ID photo** | Lower score for the right person | [Step-up check](cross-age-face-matching.md) |
| **Poor print or tiny photo** | Lower score, less detail | [Chip photo](../03-document-verification/nfc-chip-reading.md), better capture |
| **Children** | Faces change quickly | Shorter validity, parent involved |
| **Some groups** | More errors than average | [Better data and testing](biometric-fairness-bias.md), one threshold for all |

!!! success "Key takeaways"
    - An embedding is a direction in space. Similar direction means similar face.
    - The score depends on the model. Never compare scores of two models.
    - Twins and relatives show why a face match alone is not an identity check.
    - Check the rights to training data and weights before commercial use.

<div class="ek-next" markdown>
[Matching and thresholds](face-matching-thresholds.md)
[Architectures and losses](face-recognition-architectures.md)
[Duplicate search (1:N)](face-deduplication.md)
[NIST FRTE](nist-frvt.md)
</div>
