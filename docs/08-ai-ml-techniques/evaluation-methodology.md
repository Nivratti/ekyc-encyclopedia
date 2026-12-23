---
description: "A model is only as good as the test that says so. Most disappointments in production come from a test that was too easy, too small or accidentally contained the answers."
---

# Evaluation method

A model is only as good as the test that says so. Most disappointments in production come from a test that was too easy, too small or accidentally contained the answers.

## Split the data properly

| Split by | Because |
|----------|---------|
| **Person** | Otherwise the model recognizes the person, not the attack |
| **Recording** | Frames of one video are almost identical |
| **Device and place** | Production has other phones and rooms |
| **Time** | Test on newer data than you trained on |
| **Attack type** | Keep one type out completely, to see how it handles the unknown |

A random split by image breaks all five rules and gives beautiful numbers.

## Four sets

<ol class="ek-flow ek-flow--numbered">
<li><strong>Training</strong>The model learns from it.</li>
<li><strong>Validation</strong>You choose settings and stop training with it.</li>
<li><strong>Calibration</strong>You set the threshold with it.</li>
<li><strong>Test</strong>Used once per version. Nobody tunes on it.</li>
</ol>

Setting the threshold on the test set is a common mistake. The result then looks better than it will be.

## From scores to a threshold

```python
import numpy as np

def threshold_at_fmr(impostor_scores, target_fmr):
    """Lowest threshold at which at most target_fmr of the impostors pass."""
    scores = np.sort(np.asarray(impostor_scores))[::-1]
    allowed = int(np.floor(target_fmr * len(scores)))
    return np.nextafter(scores[allowed], np.inf)

def wilson(errors, tests, z=1.96):
    """95% confidence interval for an error rate."""
    rate, denominator = errors / tests, 1 + z**2 / tests
    center = rate + z**2 / (2 * tests)
    margin = z * np.sqrt(rate * (1 - rate) / tests + z**2 / (4 * tests**2))
    low, high = (center - margin) / denominator, (center + margin) / denominator
    return max(0.0, low), high
```

With 0 errors in 150 attacks the interval still reaches **2.5%** (the simpler [rule of three](../02-biometrics-face/biometric-performance-metrics.md#how-many-tests-are-enough) gives 2%). Report the interval, not only the rate. If several tests come from one person, count people or use a bootstrap over people, because the tests are not independent.

## Calibration

The output "0.9" of a network rarely means 90%. **Temperature scaling** fixes much of it: divide the raw outputs by one number that is fitted on the calibration set. Afterwards you can combine scores, compare with costs and explain them. Check it with a table: of all cases with a score around 0.9, how many were really positive?

## The report

- Both error rates at the real threshold, with intervals
- Results by device, document, group, attack type and quality
- The **worst** segment, not only the average
- Comparison with the current model on the same data
- Twenty examples of errors, looked at by a person
- Version of data, code and model

!!! success "Key takeaways"
    - Split by person, device and time.
    - Set the threshold on its own set.
    - Intervals and the worst segment belong in every report.

<div class="ek-next" markdown>
[Error rates explained](../02-biometrics-face/biometric-performance-metrics.md)
[Error analysis](error-analysis-ekyc.md)
[Benchmarking vendors](../10-case-studies/ekyc-benchmarking.md)
[Fairness and bias](../02-biometrics-face/biometric-fairness-bias.md)
</div>
