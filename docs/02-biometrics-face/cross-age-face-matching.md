---
description: "Many IDs are valid for ten years, and some never expire. The selfie then shows a face that has changed: weight, beard, wrinkles, glasses."
---

# Old ID photos

Many IDs are valid for ten years, and some never expire. The selfie then shows a face that has changed: weight, beard, wrinkles, glasses. The match score of the **right** person drops, and honest customers are rejected.

## How much does age matter?

There is no universal number. The drop depends on the model, the years between the photos, the age at the first photo and above all the photo quality. Three patterns are stable:

- **Adults change slowly.** With good photos, leading models still work well after ten years.
- **Children and teenagers change fast.** Two or three years can be too much.
- **Old and poor quality together are the hard case.** A small, faded print from fifteen years ago loses more to print quality than to age.

Measure it: group your genuine pairs by photo age, and plot the share that falls below the threshold.

## What to do with a borderline score

```mermaid
graph TD
    A["Score slightly below<br/>the threshold"] --> B{"Is there a better<br/>reference photo?"}
    B -->|"chip or register photo"| C["Match again with it"]
    B -->|"newer ID"| D["Ask for that document"]
    B -->|no| E["Trained reviewer or<br/>video call, plus more<br/>evidence for identity"]
    C --> F["Decide"]
    D --> F
    E --> F
    style F fill:#6366f126,stroke:#6366f1
```

!!! danger "Two common mistakes"
    **Lowering the threshold for old documents.** An impostor will choose an old stolen ID, because it is easier.

    **Asking for stronger liveness to balance a weak match.** Liveness proves that somebody is there. It says nothing about who it is.

## Improve the model

- Train with photos of the same people over many years.
- Synthetic aging can add variety. Test whether it helps with real pairs, because generated faces also change identity details.
- Keep a separate test set of old ID photos and report it with every model version.

## Public datasets

| Dataset | Content |
|---------|---------|
| **MORPH II** | 55,000 photos of 13,600 people, taken over several years |
| **CACD** | 163,000 photos of 2,000 celebrities over ten years |
| **AgeDB-30** | 6,000 test pairs with 30 years between the photos |
| **CALFW** | 6,000 test pairs with large age differences |
| **FG-NET** | 1,002 photos of 82 people from childhood to old age |

Celebrity photos are professional and sharp. They overestimate how well a model handles ID cards.

!!! success "Key takeaways"
    - The right answer to an old photo is better evidence, not a softer threshold.
    - The chip photo solves many cases, because it is larger and not printed.
    - Track the rejection rate by photo age, so you notice the problem.

<div class="ek-next" markdown>
[Low-quality ID photos](cross-quality-face-matching.md)
[Matching and thresholds](face-matching-thresholds.md)
[NFC chips](../03-document-verification/nfc-chip-reading.md)
[Manual review](../05-onboarding-workflow/manual-review-workflow.md)
</div>
