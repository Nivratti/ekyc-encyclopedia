---
description: "Face matching turns two photos into two lists of numbers, called embeddings, and measures how similar they are."
---

# Face matching and thresholds

Face matching turns two photos into two lists of numbers, called embeddings, and measures how similar they are. The **threshold** is the score above which the system says "same person". It decides how many impostors get in and how many genuine customers are turned away.

## From two photos to one score

Most models return an embedding of 512 numbers. The usual score is **cosine similarity**: the cosine of the angle between the two embeddings.

<figure class="ek-chart" markdown>
![Two pairs of arrows. The same person has a small angle and a cosine of 0.60, different people have a wide angle and a cosine of 0.05](../assets/images/face-angle-light.svg#only-light)
![Two pairs of arrows. The same person has a small angle and a cosine of 0.60, different people have a wide angle and a cosine of 0.05](../assets/images/face-angle-dark.svg#only-dark)
<figcaption>Example values. The score depends on the model and on both photos.</figcaption>
</figure>

```python
import numpy as np

def cosine_similarity(a, b):
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
    return float(a @ b)          # from -1 to 1
```

!!! warning "A threshold belongs to one model and one score scale"
    With ArcFace-style models, a raw cosine threshold often falls somewhere around 0.25 to 0.45. Many products rescale the raw score to 0–100 or 0–1, so a "0.65" or "80" in another product means something else. Never copy a threshold from another model, version or vendor.

## What the threshold trades off

<figure class="ek-chart" markdown>
![Two overlapping score curves, one for different people and one for the same person, cut by a threshold. Moving it changes both kinds of error](../assets/images/score-threshold-light.svg#only-light)
![Two overlapping score curves, one for different people and one for the same person, cut by a threshold. Moving it changes both kinds of error](../assets/images/score-threshold-dark.svg#only-dark)
<figcaption>Illustration, not measured data. A higher threshold shrinks the orange error and grows the purple one.</figcaption>
</figure>

| Error | What happens | Who feels it |
|-------|--------------|--------------|
| **False match** (FMR) | Two different people are accepted as one | The bank: an impostor opens an account |
| **False non-match** (FNMR) | One person is rejected as two | The customer: a genuine user must retry or wait |

The **equal error rate (EER)** is the point where both errors are the same. It is useful for comparing two models on one dataset, but no real system should run there: for eKYC a false match costs far more than a retry.

## Choose a threshold

1. **Fix the false match rate first.** Common targets for selfie-to-ID matching are 1 in 10,000 to 1 in 100,000. NIST SP 800-63A-4 asks for 1 in 10,000 or better, with a false non-match rate of 1 in 100 or better.
2. **Test on your own kind of pairs:** real selfies against real ID photos, from the countries, ages and phones you serve. Public benchmarks such as LFW are much easier.
3. **Use enough impostor pairs.** To claim a rate of 1 in 10,000 you need to see a meaningful number of errors. A common rule asks for at least 30 errors, so about 300,000 impostor pairs. With no error at all in 30,000 pairs, you can claim 1 in 10,000 at 95% confidence.
4. **Read the threshold at the target rate** and note the false non-match rate at that point.
5. **Check each group separately** (age, sex, skin tone, document type). If one group has far more errors, improve the model, the data or the capture. Keep one threshold, set so that the worst group still meets the target.
6. **Repeat after every model change.** A new model needs a new threshold.

## Use three zones, not two

| Score | Action |
|-------|--------|
| Above the threshold | Continue with the other checks |
| Slightly below | Ask for a better selfie, read the chip photo, or send to manual review |
| Far below | Reject the match and look for signs of fraud |

A high score alone is not a decision. It does not prove that a live person was present, so it always goes together with [liveness detection](face-liveness-detection-overview.md) and document checks.

## Searching a database needs a stricter threshold

A selfie-to-ID check compares one pair (1:1). A [duplicate search](face-deduplication.md) compares one face with every stored face (1:N), and each comparison can go wrong. At a false match rate of 1 in 10,000, a search in 1 million faces returns about 100 wrong people. A 1:N search therefore needs a much stricter threshold than a 1:1 check.

!!! success "Key takeaways"
    - A threshold only has meaning for one model and one score scale.
    - Choose the false match rate first, then accept the false non-match rate that follows.
    - Measure it on your own selfie and ID pairs, with hundreds of thousands of impostor pairs.
    - 1:N search needs a stricter threshold than 1:1 matching.

<p class="ek-sources" markdown="span">**Source:** [NIST SP 800-63A-4, biometric requirements](https://pages.nist.gov/800-63-4/sp800-63a.html)</p>

<div class="ek-next" markdown>
[Error rates explained](biometric-performance-metrics.md)
[Duplicate search (1:N)](face-deduplication.md)
[Fairness and bias](biometric-fairness-bias.md)
[Old ID photos](cross-age-face-matching.md)
</div>
