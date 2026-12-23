---
description: "Synthetic data is made by software instead of being collected. For eKYC it solves two problems at once: some cases are rare, and real IDs and faces are private."
---

# Synthetic data

**Synthetic data** is made by software instead of being collected. For eKYC it solves two problems at once: some cases are rare, and real IDs and faces are private. It cannot replace real data completely.

## What can be made, and how well it works

| Data | Method | Usefulness |
|------|--------|------------|
| **Lines of text** | Render words in the right font on a card background | **Very high.** Standard for text recognition |
| **Whole ID cards** | Templates with invented names, faces and numbers, then print and photograph | High for reading and layout |
| **Forged cards** | Change invented cards by program. The exact area is known | High, when the methods are realistic |
| **Attacks on liveness** | Simulate dots and moiré, or film printed synthetic faces | Medium. Real recordings remain necessary |
| **Faces for recognition** | Generated people with several photos each | Improving, still behind real data |
| **Infrared, depth** | 3D rendering | Medium |

## Advantages

- **Labels are free and exact,** for every pixel
- **Rare cases** can be made in any number
- **Balance** between scripts, skin tones or card types can be set
- **No customer data** in training, test systems and demonstrations

## Risks

- **The gap to reality.** Models learn the signature of the generator. Always test on real images.
- **Not automatically private.** A face generator was trained with real people, and it can reproduce some of them.
- **Not automatically legal.** Check the license of the generator. Never publish realistic pictures of official documents. Mark them clearly as "SPECIMEN".
- **Bias is copied.** If the generator knows few faces of a group, so will your model.

## A good mix

1. Train mainly on synthetic data to learn the basics.
2. Fine-tune with a smaller, real and well-labeled set.
3. Validate and test **only** on real data.
4. Compare: real only, synthetic only, both. Keep the synthetic part only if it helps.

!!! success "Key takeaways"
    - Excellent for text and layout, helpful for forgeries, limited for faces and attacks.
    - Test on real data only.
    - Mark synthetic IDs, and control who gets them.

<div class="ek-next" markdown>
[Data augmentation](data-augmentation-ekyc.md)
[Text recognition](../03-document-verification/text-recognition-models.md)
[Liveness datasets](../02-biometrics-face/liveness-datasets.md)
</div>
