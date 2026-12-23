---
description: "Photos are the largest and the most sensitive part of eKYC data. They belong in object storage with encryption and clear rights, not in the database."
---

# Image and video storage

Photos are the largest and the most sensitive part of eKYC data. They belong in **object storage** with encryption and clear rights, not in the database. This page helps to plan size, format, access and deletion.

## How much space?

```
space = checks per month × size per check × months kept
```

| Example: 1 million checks per month | Per check | Per month | After five years |
|-------------------------------------|-----------|-----------|------------------|
| ID photos and selfie | 4 MB | 4 TB | 240 TB |
| The same with a short video | 9 MB | 9 TB | 540 TB |

The sizes are assumptions. Measure yours. And remember that many records stay longer, because the time starts when the relationship **ends**.

## Format and quality

- **Keep the original** exactly as the camera delivered it. Each new compression destroys traces that [forgery detection](../03-document-verification/document-forensics-overview.md) needs.
- Make a small copy for the review screen, and use the original for models.
- Convert special formats such as HEIC once, at the entrance, and keep both or note the change.
- Remove location data from copies for display. Keep it with the original only if you have a purpose for it.
- Store a **checksum**. It proves that the evidence is unchanged.

## Upload without detours

```mermaid
sequenceDiagram
    participant A as App
    participant B as Your API
    participant S as Storage
    A->>B: I want to upload an ID photo
    B-->>A: Address, valid once<br/>for five minutes
    A->>S: Sends the photo directly
    A->>B: Done
    B->>S: Checks size, type, checksum
```

The large file does not pass through your API. Limit size and type already in the address.

## Access

| Who | What |
|-----|------|
| **Models** | Read originals of open sessions |
| **Reviewers** | Small copy in the browser, with an address that expires quickly |
| **Support** | No photos |
| **Engineers** | No photos in production |
| **Auditors** | Single cases on request, logged |

Never use guessable names such as `customer-123/front.jpg`, and block public access for the whole account.

## Cheaper storage for old data

After a few months photos are hardly ever opened. Move them automatically to a cheaper class. Look at the details: archives charge for reading, for early deletion, and some need hours to answer. For small files the cost per operation can be higher than the cost of space.

Versioned storage keeps "deleted" files as old versions. Set a rule that removes them, too.

!!! success "Key takeaways"
    - Keep originals untouched, with a checksum.
    - Upload directly to storage with an address that expires.
    - Plan archive and real deletion from the start.

<div class="ek-next" markdown>
[Data pipeline](data-pipeline-architecture.md)
[Encryption](data-encryption-strategy.md)
[Document capture](../03-document-verification/document-capture-quality.md)
[Cost](cost-optimization.md)
</div>
