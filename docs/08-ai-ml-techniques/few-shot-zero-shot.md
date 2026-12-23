---
description: "New ID designs appear every month, and nobody will send you ten thousand examples. Few-shot learning works with a handful."
---

# Few-shot and zero-shot learning

New ID designs appear every month, and nobody will send you ten thousand examples. **Few-shot learning** works with a handful. **Zero-shot learning** works with a description only.

## Two ideas

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Few-shot: compare</span><p>A network turns images into embeddings. A new type is stored as the average of a few samples. Recognizing means finding the nearest one.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Zero-shot: describe</span><p>A model that knows images and text compares the photo with sentences such as "a driving licence from Kenya".</p></div>
</div>

The first idea is the workhorse for documents. You add a type without any training:

```python
import numpy as np

class DocumentIndex:
    """One average embedding per document type. New types need no training."""

    def __init__(self, min_similarity=0.6):
        self.names, self.centers, self.min_similarity = [], [], min_similarity

    def add(self, name, embeddings):
        center = np.mean([e / np.linalg.norm(e) for e in embeddings], axis=0)
        self.names.append(name)
        self.centers.append(center / np.linalg.norm(center))

    def find(self, embedding):
        scores = np.array(self.centers) @ (embedding / np.linalg.norm(embedding))
        best = int(scores.argmax())
        known = scores[best] >= self.min_similarity
        return (self.names[best] if known else "unknown"), float(scores[best])
```

The `unknown` answer is essential. Without it every new card is forced into an old type.

## Where it fits in eKYC

| Task | Fits? |
|------|-------|
| **New document type or version** | Yes, 5 to 20 samples per side |
| **Finding similar fakes** | Yes. One fake as a sample finds others from the same source |
| **New script for text recognition** | Partly. Fine-tuning with synthetic text works better |
| **New attack on liveness** | Carefully. A few samples help to find it, but do not make a safe detector |
| **Zero-shot decisions about genuine or fake** | No. General models do not know what a genuine card looks like |

## Tips

- Take samples in different light and with different phones, not five photos in a row.
- Set the minimum similarity with images that belong to **no** type.
- Store several centers per type when versions differ strongly.
- Move frequent types to a trained classifier later. It is faster and more accurate.

!!! success "Key takeaways"
    - Embeddings with stored samples make new documents a matter of minutes.
    - "Unknown" must be possible.
    - Do not use zero-shot models for security decisions.

<div class="ek-next" markdown>
[Document classification](../03-document-verification/document-classification.md)
[Foundation models](foundation-models-ekyc.md)
[Active learning](active-learning.md)
</div>
