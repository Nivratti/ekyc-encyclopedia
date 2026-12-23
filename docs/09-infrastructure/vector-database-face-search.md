---
description: "Duplicate search compares one face embedding with all stored ones. The technical question is where to keep millions of vectors and how to search them quickly."
---

# Vector search

[Duplicate search](../02-biometrics-face/face-deduplication.md) compares one face embedding with all stored ones. The technical question is where to keep millions of vectors and how to search them quickly. The answer is often simpler than expected.

## How much memory?

```
memory = number of faces × 512 values × 4 bytes
```

| Faces | Full precision (32 bit) | 8 bit | Strongly compressed (64 bytes) |
|-------|-------------------------|-------|--------------------------------|
| **1 million** | 2 GB | 0.5 GB | 0.06 GB |
| **10 million** | 20 GB | 5 GB | 0.6 GB |
| **100 million** | 205 GB | 51 GB | 6 GB |

A graph index such as HNSW needs some extra memory for its links.

## Exact or approximate?

| Index | How it searches | Finds everything? | Use it for |
|-------|-----------------|-------------------|------------|
| **Flat** | Compares with every face | **Yes** | Up to a few million faces |
| **IVF** | Sorts faces into groups and searches the nearest groups | No | Tens of millions |
| **HNSW** | Follows links between similar faces | No | Fast answers, enough memory |
| **IVF or graph with compression** | Same, with shortened vectors | No | Hundreds of millions |

**Exact search over 1 million faces took 0.2 seconds** on two ordinary processor cores in our test with the code below. If a duplicate search may take a second, you do not need anything special for a long time.

```python
import faiss
import numpy as np

class FaceIndex:
    """Exact search over normalized embeddings, with deletion by customer ID."""

    def __init__(self, size=512):
        self.index = faiss.IndexIDMap2(faiss.IndexFlatIP(size))

    @staticmethod
    def normalize(vectors):
        vectors = np.asarray(vectors, dtype=np.float32)
        return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)

    def add(self, customer_ids, embeddings):
        ids = np.asarray(customer_ids, dtype=np.int64)
        self.index.add_with_ids(self.normalize(embeddings), ids)

    def remove(self, customer_ids):
        return self.index.remove_ids(np.asarray(customer_ids, dtype=np.int64))

    def similar(self, embedding, threshold, count=20):
        scores, ids = self.index.search(self.normalize([embedding]), count)
        hits = zip(ids[0].tolist(), scores[0].tolist())
        return [(i, s) for i, s in hits if i >= 0 and s >= threshold]
```

## If you search approximately

An approximate index can **miss** a duplicate, without telling you. So:

1. Fetch more candidates than needed, for example 100.
2. Compare these again with full precision.
3. Apply the strict threshold to the exact score.
4. Measure the **recall** every month: of the hits found by exact search, how many does the index find? Use at least 1,000 searches.

## Which product?

| Situation | Look at |
|-----------|---------|
| You already use PostgreSQL | `pgvector`. One system less to run and to protect |
| Search inside your own service | FAISS or hnswlib, both are libraries |
| Large, distributed, with filters | Milvus, Qdrant, Weaviate, OpenSearch |
| Fully managed | Services of the cloud providers, Zilliz, Pinecone. Clarify where the data is |

## Do not forget

- **Deletion.** A customer's vector must really disappear, also from copies and backups. Some indexes only mark it and need a rebuild.
- **Model version.** Embeddings from different models are not comparable. Store the version, and plan to create all vectors again.
- **Separation** by tenant and by legal purpose.
- **Protection.** Embeddings are biometric data. See [template protection](../02-biometrics-face/template-protection.md).

!!! success "Key takeaways"
    - 1 million faces need about 2 GB.
    - Exact search is fine for longer than most people think.
    - Approximate search needs a second, exact comparison and a measured recall.

<div class="ek-next" markdown>
[Duplicate search](../02-biometrics-face/face-deduplication.md)
[Template protection](../02-biometrics-face/template-protection.md)
[Fraud rings](../06-fraud-risk/fraud-rings-organized.md)
[Performance](performance-optimization.md)
</div>
