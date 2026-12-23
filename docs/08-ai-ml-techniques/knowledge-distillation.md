---
description: "In knowledge distillation a small model (the student) learns from a large one (the teacher). It copies not only \"right\" or \"wrong\" but also how sure the teacher is."
---

# Knowledge distillation

In **knowledge distillation** a small model (the student) learns from a large one (the teacher). It copies not only "right" or "wrong" but also how sure the teacher is. The result is often better than training the small model alone.

## How it works

```mermaid
graph TD
    A["Images, also<br/>without labels"] --> T["Large teacher"]
    A --> S["Small student"]
    T -->|"soft answers"| L["Compare"]
    S -->|"own answers"| L
    L -->|"update"| S
    style S fill:#6366f126,stroke:#6366f1
```

Where labels exist, the student learns from them as well.

| Task | What the student copies |
|------|-------------------------|
| **Classification** (liveness, document type) | The probabilities, softened with a temperature |
| **Face embeddings** | The direction of the embedding: `loss = 1 - cosine(student, teacher)` |
| **Detection** | Features and boxes |

## When it is worth it

- A large model is accurate but too slow or too large for the phone
- Several models together are good, and you want one
- You have many images without labels

If student embeddings must be comparable with stored teacher embeddings, train and test for exactly that. Otherwise they live in different spaces, and your database has to be converted.

## Check the right thing

The student usually loses little on average and more in the corners: rare attacks, dark photos, small groups. Compare teacher and student **by segment**, at the real threshold, and set a **new threshold** for the student.

The rights to the teacher matter too. Some licenses forbid using the output to train another model.

!!! success "Key takeaways"
    - A good way to bring a large model to the phone.
    - Images without labels are useful for it.
    - Look for losses in rare cases, and set the threshold again.

<div class="ek-next" markdown>
[Optimization and quantization](model-optimization-quantization.md)
[Edge deployment](edge-ai-deployment.md)
[Foundation models](foundation-models-ekyc.md)
</div>
