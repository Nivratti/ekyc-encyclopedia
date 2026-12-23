---
description: "Before you can read a document you have to know what it is: which country, which type, which version and which side."
---

# Document classification

Before you can read a document you have to know what it is: which **country**, which **type**, which **version** and which **side**. The answer decides where each field is, which checks apply and whether you accept the document at all.

## From general to specific

<ol class="ek-flow ek-flow--numbered">
<li><strong>Type</strong>Passport, ID card or licence.</li>
<li><strong>Country</strong>Who issued it?</li>
<li><strong>Version</strong>Old or new design.</li>
<li><strong>Side</strong>Front or back.</li>
</ol>

Now the right template, rules and checks can be loaded. If one step is not sure, the answer is **unknown**.

Going step by step keeps each decision small, and a mistake is easier to find.

## Use every clue

| Clue | Tells you |
|------|-----------|
| **MRZ** | Type and issuing country, with check digits |
| **Barcode** | Format and issuer, for example on US licences |
| **Words** | "REPUBLIC OF INDIA", "PERSONALAUSWEIS" |
| **Look** | Colors, emblem, layout |
| **Shape** | Card, passport page or paper |
| **What the customer selected** | A hint, not proof |

An MRZ is more reliable than any image model. Read it first when there is one.

## Methods

| Method | Good for |
|--------|----------|
| **Image classifier** | Documents you see every day, with plenty of examples |
| **Image embeddings with a library of samples** | Many rare types. A new document needs only a few samples and no training |
| **Text and rules** | Documents with clear words or numbers |
| **Vision-language model** | Unknown documents, as a helper. Check its answer |

Most products combine the first two.

## The answer "unknown" is important

A classifier without this option will call a library card a driving licence. Set a minimum confidence for each type, and test with images that are **not** IDs: bank cards, screenshots, pets. Unknown documents go to the customer ("please choose") or to a reviewer.

## Keeping up with changes

Countries issue new designs every year and old ones stay valid for a long time. You need:

- A list of accepted documents by country, version and expiry
- Alerts when the share of unknown documents rises
- A quick path from "new sample arrived" to "supported", without retraining everything
- Reference sources such as the EU's PRADO collection for security features

Vendors advertise thousands of supported documents. Ask instead: *which versions of the ten documents my customers really use, and since when?*

!!! success "Key takeaways"
    - Country, type, version and side, in this order.
    - Read codes first, look at the picture second.
    - "Unknown" must be a possible answer.
    - Maintenance never ends, so plan for it.

<div class="ek-next" markdown>
[ID documents worldwide](id-document-types-worldwide.md)
[MRZ](mrz-parsing.md)
[Few-shot and zero-shot](../08-ai-ml-techniques/few-shot-zero-shot.md)
[Capture and quality](document-capture-quality.md)
</div>
