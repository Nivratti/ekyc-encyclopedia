---
description: "Data augmentation creates new training images by changing existing ones: darker, blurred, turned, compressed."
---

# Data augmentation

**Data augmentation** creates new training images by changing existing ones: darker, blurred, turned, compressed. It is the cheapest way to make a model more robust, provided that the changes are realistic and do not destroy the answer.

## What to use for which task

| Task | Useful | Harmful |
|------|--------|---------|
| **Face matching** | Flip, blur, small size, JPEG, light changes | Strong distortion of the face shape |
| **Liveness** | Flip, crop, mild light change, realistic compression | Strong blur or noise. It erases dots and moiré, or adds them to real faces |
| **Text recognition** | Perspective, shadow, glare, noise, print dots | Flipping, because letters become others |
| **Document type** | Rotation, crop, light, blur | Colors far from reality, when color is a clue |
| **Forgery detection** | Compression, resizing, new photo of a print | Changing the image after the traces were labeled, without updating the map |

The label must stay true. A real face with an added moiré pattern no longer is a clean example of "real".

## Changes made for eKYC

- **Imitate the camera of a cheap phone:** blur by movement, noise, strong sharpening, low resolution
- **Imitate glare:** a soft bright spot over the card
- **Imitate the ID photo:** shrink, add print dots, fade, add a pattern on top
- **Create forgeries:** replace a digit, swap a photo, clone a background, then compress the result
- **Imitate sending through a messenger:** resize and compress twice

## Rules

1. **Look at 100 results** before training. Half of all errors are visible at once.
2. Do not change the validation and test sets, or keep a separate, fixed version with known damage.
3. Start mild and increase while the result on **real** images improves.
4. Use the same strength for all classes. Otherwise the model learns the augmentation.
5. Switch it off for the last few rounds, and see whether that helps.

!!! success "Key takeaways"
    - Imitate what really happens between the card and your server.
    - Do not erase the evidence in liveness and forensics.
    - Look at the images. Always.

<div class="ek-next" markdown>
[Synthetic data](synthetic-data-generation.md)
[Domain generalization](domain-generalization.md)
[Low-quality ID photos](../02-biometrics-face/cross-quality-face-matching.md)
</div>
