---
description: "A duplicate search compares a new face with every face already stored."
---

# Duplicate search (1:N)

A **duplicate search** compares a new face with every face already stored. It finds one person who opens many accounts under different names, something a 1:1 check can never see.

## How it works

```mermaid
graph LR
    A["Selfie becomes<br/>an embedding"] --> C["Search all<br/>stored faces"]
    C -->|"below the limit"| E["Continue"]
    C -->|"above the limit"| F["Compare the data,<br/>a person decides"]
    style E fill:#10b98126,stroke:#10b981
    style F fill:#f59e0b26,stroke:#f59e0b
```

## Why the threshold must be stricter

Every stored face is one more chance for a false match:

```
expected false matches per search = gallery size × false match rate
```

<figure class="ek-chart" markdown>
![Expected false matches per search grow in proportion to the gallery size, shown for three false match rates](../assets/images/false-hits-light.svg#only-light)
![Expected false matches per search grow in proportion to the gallery size, shown for three false match rates](../assets/images/false-hits-dark.svg#only-dark)
<figcaption>Both axes are logarithmic. FMR is the false match rate of a single comparison.</figcaption>
</figure>

### What this means for the review team

A bank has 1 million customers and adds 10,000 per day:

| False match rate | Wrong hits per search | Wrong hits per day |
|------------------|-----------------------|--------------------|
| 1 in 10,000 (fine for 1:1) | 100 | 1,000,000 |
| 1 in 1 million | 1 | 10,000 |
| 1 in 100 million | 0.01 | 100 |
| 1 in 1 billion | 0.001 | 10 |

A threshold from the selfie-to-ID check would bury the team. A stricter threshold misses some real duplicates, so combine the face with other signals.

## Make it workable

- **Narrow the search** when you can, for example to the same date of birth or region. Fewer comparisons mean fewer mistakes. Keep in mind that a fraudster changes these details.
- **Rank the hits.** Same face with another name and date of birth is urgent. Same face with the same name is probably a returning customer.
- **Expect twins and relatives.** Give reviewers a way to mark them, so that the same pair does not come back every month.
- **Never reject automatically** because of a 1:N hit. A person should look at both photos and both files.
- **Index the selfie, not the ID photo,** because it is sharper and proven to be live.

## Speed

A plain comparison with 1 million embeddings of 512 numbers takes milliseconds on a modern processor. Approximate indexes such as HNSW or IVF help from tens of millions onward, at the price of missing a few matches. See [vector search](../09-infrastructure/vector-database-face-search.md) for memory sizes and index types.

## Privacy

You are building a face database, which is one of the most sensitive things an eKYC system can hold. Decide the legal basis first, tell customers, store embeddings separately and encrypted, and delete them when the account ends unless a law says otherwise. In the EU, get legal advice on how the [AI Act](../07-regulations-standards/eu-ai-act-biometrics.md) treats your search.

Aadhaar shows the limits of faces alone: to keep more than a billion people unique, it relies on ten fingerprints and both irises.

!!! success "Key takeaways"
    - False hits grow with the size of the database. Use a much stricter threshold than for 1:1.
    - Calculate the daily review work before launch.
    - A hit is a lead for a person, not a decision.

<div class="ek-next" markdown>
[Matching and thresholds](face-matching-thresholds.md)
[Vector search](../09-infrastructure/vector-database-face-search.md)
[Fraud rings](../06-fraud-risk/fraud-rings-organized.md)
[Template protection](template-protection.md)
</div>
