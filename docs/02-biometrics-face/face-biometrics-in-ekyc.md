---
description: "A selfie check has to prove two things: a live person is in front of the camera, and it is the same person as on the ID. This page shows how the parts fit together."
---

# Face biometrics in eKYC

A selfie check has to prove two things: a **live person** is in front of the camera, and it is the **same person** as on the ID. This page shows how the parts fit together.

## The pipeline

<div class="ek-figs ek-figs--four" markdown>
<figure class="ek-fig" markdown>
![A detector draws a box around a face](../assets/images/stage-detect.svg)
<figcaption><strong>1. Detect</strong>Find exactly one face.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Five points mark the eyes, nose and mouth corners](../assets/images/stage-landmarks.svg)
<figcaption><strong>2. Landmarks</strong>Locate eyes, nose and mouth.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![The face is upright and cropped to 112 by 112 pixels](../assets/images/stage-align.svg)
<figcaption><strong>3. Align</strong>Make it upright and equal in size.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A bar pattern stands for 512 numbers](../assets/images/stage-embedding.svg)
<figcaption><strong>4. Embed</strong>Describe it with 512 numbers.</figcaption>
</figure>
</div>

The same steps run for the ID photo. Then the two embeddings are compared. In parallel, other models look at the original selfie or video:

```mermaid
graph TD
    A["Selfie or short video"] --> B["Quality check"]
    B -->|"too poor"| R["Ask for a new one"]
    B --> C["Liveness:<br/>a real face?"]
    B --> D["Integrity:<br/>a real camera?"]
    B --> E["Face match:<br/>the same person?"]
    F["ID photo or chip photo"] --> E
    C --> G{"All passed?"}
    D --> G
    E --> G
    G -->|yes| H["Continue"]
    G -->|"no or unclear"| I["Retry, review or stop"]
    style H fill:#10b98126,stroke:#10b981
    style I fill:#f59e0b26,stroke:#f59e0b
```

**All three checks have to pass on their own.** Never average them. A photo of the victim gives a perfect match and must still fail on liveness.

## What makes it difficult

| Problem | Why | Read more |
|---------|-----|-----------|
| The ID photo is small, printed and old | It was made for the human eye | [Old photos](cross-age-face-matching.md), [low quality](cross-quality-face-matching.md) |
| Fakes keep improving | Screens, masks, deepfakes | [Attack types](presentation-attack-types.md) |
| Video can be injected | The camera is never used | [Injection attacks](injection-attack.md) |
| Error rates differ between groups | Uneven training data and capture | [Fairness](biometric-fairness-bias.md) |
| One person, many accounts | Each account passes on its own | [Duplicate search](face-deduplication.md) |

## Which frame to use

- Match and liveness must use frames from the **same recording**. Otherwise an attacker can show a live face for one check and a photo for the other.
- Pick the sharpest frontal frame for matching.
- Give liveness the original image with its surroundings. A tight, aligned crop removes the edges of a phone or a sheet of paper.

!!! success "Key takeaways"
    - Detect, align, embed and compare for the match, plus liveness and capture integrity.
    - Every check is a gate. A strong match cannot repair a failed liveness check.
    - Bind all checks to one recording.

<div class="ek-next" markdown>
[Face recognition](face-recognition-overview.md)
[Matching and thresholds](face-matching-thresholds.md)
[Face liveness](face-liveness-detection-overview.md)
[Injection attacks](injection-attack.md)
</div>
