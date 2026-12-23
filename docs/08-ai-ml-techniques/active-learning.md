---
description: "Labeling costs time and needs experts, above all for forgeries and liveness."
---

# Active learning

Labeling costs time and needs experts, above all for forgeries and liveness. **Active learning** chooses the images from which the model learns the most, instead of labeling everything.

## The loop

```mermaid
graph LR
    A["Many images<br/>without labels"] --> B["Model scores them"]
    B --> C["Choose the most<br/>useful ones"]
    C --> D["Experts label"]
    D --> E["Train and test"]
    E --> B
    style C fill:#6366f126,stroke:#6366f1
```

## Which images to choose

| Strategy | Takes | Watch out for |
|----------|-------|---------------|
| **Uncertain** | Scores near the threshold | Many are simply blurred |
| **Disagreement** | Cases where two models differ | Needs two different models |
| **Diverse** | Images far from those already labeled | May pick oddities |
| **Known errors** | Cases that reviewers changed | Only shows what reviewers noticed |
| **Random** | Anything | Always include it |

A good batch mixes them, for example half uncertain, a quarter diverse, a quarter random. **The random part is your honest measurement.** Without it you never learn about errors that the model makes with full confidence, and those are the dangerous ones.

## Using manual review

Reviewers label difficult cases every day anyway. Collect their decisions with the reason, but:

- check a sample a second time, because reviewers make mistakes, too
- do not treat "approved" as "genuine". It means "nothing found"
- make sure that customer data may be used for training
- keep some cases away from training forever, as a test set

## When to stop

Draw the result on the **fixed** test set against the number of labels. When the curve is flat, more of the same images do not help. Then you need other images: a new country, a new phone, a new attack.

!!! success "Key takeaways"
    - Label the useful images, plus a random share.
    - Reviewers are a source of labels, with errors.
    - A fixed test set is never used for training.

<div class="ek-next" markdown>
[Manual review](../05-onboarding-workflow/manual-review-workflow.md)
[Error analysis](error-analysis-ekyc.md)
[Few-shot and zero-shot](few-shot-zero-shot.md)
</div>
