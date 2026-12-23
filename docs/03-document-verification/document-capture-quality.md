---
description: "Every later step depends on the first photo. A sharp, complete image without glare makes reading and forgery checks easy. A poor one cannot be repaired."
---

# Document capture and quality

Every later step depends on the first photo. A sharp, complete image without glare makes reading and forgery checks easy. A poor one cannot be repaired. Good capture is therefore mostly **guidance**: help the customer take the right photo at once.

## What a usable photo looks like

<div class="ek-figs ek-figs--four" markdown>
<figure class="ek-fig" markdown>
![The whole card is visible and sharp](../assets/images/doc-good.svg)
<figcaption><strong><span class="ek-dot ek-dot--ok"></span>Good</strong>All corners, sharp, even light.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A bright reflection covers part of the text](../assets/images/doc-glare.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Glare</strong>"Tilt the card a little."</figcaption>
</figure>
<figure class="ek-fig" markdown>
![The card is blurred](../assets/images/doc-blur.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Blur</strong>"Hold still."</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Part of the card is outside the frame](../assets/images/doc-cut.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Cut off</strong>"Show the whole card."</figcaption>
</figure>
</div>

## Automatic capture

```mermaid
graph LR
    A["Camera preview"] --> B{"Complete, sharp,<br/>large, no glare?"}
    B -->|"no"| C["Show one<br/>clear hint"]
    C --> A
    B -->|"yes, several frames"| E["Take the photo"]
    style E fill:#10b98126,stroke:#10b981
```

Let the app take the picture when the image is good. Pressing a button shakes the phone. Offer a manual button after a while for documents the detector does not know.

## Checks and starting values

| Check | Starting point |
|-------|----------------|
| **Corners** | All four visible, with a small margin |
| **Size** | The card fills 60% to 90% of the frame and is at least 1,000 pixels wide |
| **Angle** | Less than about 15° in each direction |
| **Sharpness** | Measured on the text, after scaling to a fixed size. Calibrate it yourself |
| **Glare** | No bright spot over text, photo or MRZ |
| **Fingers** | Do not cover text or photo |

At 1,000 pixels a bank-sized card has about 300 dots per inch, which is enough for small print and MRZ.

## Straighten the image

```python
import cv2
import numpy as np

WIDTH, HEIGHT = 1011, 638        # 85.60 x 53.98 mm at 300 dpi

def order_corners(points):
    """Return the corners as top left, top right, bottom right, bottom left."""
    points = np.asarray(points, dtype=np.float32)
    total, difference = points.sum(axis=1), points[:, 0] - points[:, 1]
    return points[[total.argmin(), difference.argmax(),
                   total.argmax(), difference.argmin()]]

def straighten(image, corners):
    right, bottom = WIDTH - 1, HEIGHT - 1
    target = np.array([[0, 0], [right, 0], [right, bottom], [0, bottom]], dtype=np.float32)
    matrix = cv2.getPerspectiveTransform(order_corners(corners), target)
    return cv2.warpPerspective(image, matrix, (WIDTH, HEIGHT), flags=cv2.INTER_LINEAR)
```

Use 1476 × 1039 for a passport page (125 × 88 mm). Keep the **original** photo as well. Forgery and copy detection need the untouched pixels and the area around the card.

## Practical advice

- Ask for front **and** back when the back holds data, a barcode or an MRZ.
- Do not accept uploads from the gallery unless you must. A live capture is much harder to fake.
- Suggest a dark, plain background and switch off the flash.
- Show one hint at a time, for at least a second.
- After three failed tries, offer another document or a person to help.

!!! success "Key takeaways"
    - Guide the customer live instead of repairing images later.
    - At least 1,000 pixels across the card.
    - Keep the original image for forgery checks.

<div class="ek-next" markdown>
[Classification](document-classification.md)
[OCR pipeline](ocr-pipeline-id-documents.md)
[Document liveness](document-liveness.md)
[UX best practices](../05-onboarding-workflow/ekyc-ux-best-practices.md)
</div>
