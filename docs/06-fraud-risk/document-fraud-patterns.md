---
description: "Most fake IDs are not masterpieces. They are made quickly, from templates, for a person who looks at a screen for ten seconds."
---

# Document fraud patterns

Most fake IDs are not masterpieces. They are made quickly, from templates, for a person who looks at a screen for ten seconds. Knowing the common patterns helps reviewers and shows where automation pays off.

## Patterns

<div class="ek-figs ek-figs--four" markdown>
<figure class="ek-fig" markdown>
![The photo area is marked](../assets/images/doc-photo-swap.svg)
<figcaption><strong>New photo</strong>on a real person's data</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A line of text is marked](../assets/images/doc-text-edit.svg)
<figcaption><strong>Changed text</strong>often birth or expiry date</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A card on a screen](../assets/images/doc-screen.svg)
<figcaption><strong>Picture from a leak</strong>shown on a screen</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A printed copy](../assets/images/doc-print.svg)
<figcaption><strong>Printed fake</strong>on paper or plastic</figcaption>
</figure>
</div>

| Pattern | Typical mistakes | Best check |
|---------|------------------|------------|
| **Photo replaced** | Straight edges, different sharpness, no hologram over the face | Chip or register photo |
| **Birth or expiry date changed** | MRZ or barcode still shows the old value | Compare the fields |
| **Complete template** | Same number, background or signature in many cases | Search for repetition |
| **Specimen used as ID** | Known sample names and numbers | List of specimens |
| **Real document of someone else** | Everything is genuine | Face match with liveness |
| **Proof of address edited** | Sum does not fit, fonts mixed, wrong tariff | PDF structure, arithmetic |

## Differences between regions

- **India:** edited Aadhaar and PAN images. The signed QR code and the PAN lookup expose them. Accept neither photocopies nor uploads.
- **USA:** counterfeit driving licences with a barcode that scans correctly. The barcode is **not** proof, the state's database is.
- **Europe:** forged ID cards of countries that the checker does not see often. The chip and the register of lost documents help.
- **Everywhere:** utility bills and bank statements from online generators.

## Learning from each case

1. Keep fakes in a protected library, with type, source and date.
2. Search **backwards** for the same template, number or background.
3. Tell reviewers with one picture and one sentence.
4. Add the sample to the test set of your model.
5. Share the pattern, not the personal data, with partners.

!!! success "Key takeaways"
    - Careless fakes contradict themselves. Compare all fields first.
    - Templates repeat. One find can expose a hundred accounts.
    - A correct barcode or MRZ proves nothing.

<div class="ek-next" markdown>
[Document forensics](../03-document-verification/document-forensics-overview.md)
[AI-generated documents](../03-document-verification/synthetic-document-detection.md)
[Fraud rings](fraud-rings-organized.md)
[Sharing fraud data](consortium-fraud-sharing.md)
</div>
