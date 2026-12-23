---
description: "A model does not change after its release, but the world does: new phones, new cards, new customers, new attacks."
---

# Drift and retraining

A model does not change after its release, but the world does: new phones, new cards, new customers, new attacks. **Drift** is the growing distance between the training data and reality.

## Kinds of drift

| Kind | Example | What to do |
|------|---------|------------|
| **Input changes** | A new phone model makes darker photos | Add examples, adjust capture |
| **Meaning changes** | A new kind of mask looks "real" to the model | New attack data, retrain |
| **Mix changes** | A campaign brings many older customers | Check errors for this group |
| **Pipeline changes** | A new SDK version compresses more | Fix the pipeline, **not** the model |

Always check the last row first. Sudden changes usually come from your own software.

## Noticing it

True answers arrive late or never, so watch signals that are available at once: the distribution of scores, quality values, share of reviews, reasons for rejection. One simple number is the **population stability index (PSI)**:

```python
import numpy as np

def psi(reference, current, bins=10):
    """Population stability index of two sets of scores."""
    edges = np.quantile(reference, np.linspace(0, 1, bins + 1))[1:-1]

    def shares(scores):
        counts = np.bincount(np.searchsorted(edges, scores), minlength=bins)
        return np.clip(counts / len(scores), 1e-4, None)

    old, new = shares(reference), shares(current)
    return float(np.sum((new - old) * np.log(new / old)))
```

| PSI | Common reading |
|-----|----------------|
| Below 0.1 | Stable |
| 0.1 to 0.25 | Look closer |
| Above 0.25 | Clear change |

These limits are a habit, not a law. Calculate the PSI **by phone, version and country**, because a problem in one segment disappears in the total. A stable PSI also does not prove that all is well: a good new attack produces perfectly normal scores. [Known test cases](../05-onboarding-workflow/ekyc-monitoring-observability.md#test-yourself-every-day) every day close this gap.

## When to retrain

| Approach | Fits |
|----------|------|
| **After an event** | New attack, new document, clear drift. The usual case |
| **On a schedule** | Every quarter, as a routine with fresh data |
| **Continuously** | Rarely suitable. Nobody can test and approve every day, and attackers could influence the training data |

## A safe update

1. Retrain with old **and** new data, so that the model forgets nothing.
2. Test on the fixed old test set and on the new cases.
3. Set a new threshold.
4. Run it silently next to the old one, and look at every case they decide differently.
5. Release to 1%, 10%, 100%, with a way back at any time.
6. New face embeddings are not comparable with old ones. Plan to create the stored templates again.

!!! success "Key takeaways"
    - First check your own pipeline, then the model.
    - Watch scores by segment, and test with known cases.
    - Every new model needs a new threshold and a way back.

<div class="ek-next" markdown>
[Monitoring](../05-onboarding-workflow/ekyc-monitoring-observability.md)
[MLOps](mlops-ekyc.md)
[Domain generalization](domain-generalization.md)
[Active learning](active-learning.md)
</div>
