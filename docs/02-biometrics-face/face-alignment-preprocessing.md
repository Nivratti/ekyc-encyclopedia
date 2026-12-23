---
description: "Alignment rotates, scales and moves a face so that eyes, nose and mouth always sit at the same place. The recognition model was trained on such images."
---

# Alignment and preprocessing

**Alignment** rotates, scales and moves a face so that eyes, nose and mouth always sit at the same place. The recognition model was trained on such images. Without the same preparation it sees something unfamiliar, and scores become unreliable.

## Before and after

<div class="ek-figs ek-figs--wide" markdown>
<figure class="ek-fig" markdown>
![A tilted head with a detection box](../assets/images/stage-detect.svg)
<figcaption><strong>Detected</strong>Tilted and off center.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Five landmarks on the tilted face](../assets/images/stage-landmarks.svg)
<figcaption><strong>Five landmarks</strong>The reference points.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![The upright face in a 112 by 112 pixel square](../assets/images/stage-align.svg)
<figcaption><strong>Aligned</strong>Upright, 112 × 112 pixels.</figcaption>
</figure>
</div>

## The standard template

Most ArcFace-style models use these positions in a 112 × 112 image. "Left" means the left side of the image, not the person's left.

| Landmark | x | y |
|----------|---|---|
| Left eye | 38.29 | 51.70 |
| Right eye | 73.53 | 51.50 |
| Nose tip | 56.03 | 71.74 |
| Left mouth corner | 41.55 | 92.37 |
| Right mouth corner | 70.73 | 92.20 |

Use a **similarity transform**: rotation, one scale and a shift. A full affine transform with five points can stretch the face, and the shape of the face is what the model reads.

```python
import cv2
import numpy as np

TEMPLATE = np.array([[38.2946, 51.6963], [73.5318, 51.5014], [56.0252, 71.7366],
                     [41.5493, 92.3655], [70.7299, 92.2041]], dtype=np.float64)

def similarity_transform(src, dst):
    """Least-squares rotation, scale and shift from src to dst (Umeyama)."""
    src_mean, dst_mean = src.mean(axis=0), dst.mean(axis=0)
    s, d = src - src_mean, dst - dst_mean
    u, sigma, vt = np.linalg.svd(d.T @ s / len(src))
    flip = np.array([1.0, np.sign(np.linalg.det(u @ vt))])
    rotation = u @ np.diag(flip) @ vt
    scale = (sigma * flip).sum() / s.var(axis=0).sum()
    shift = dst_mean - scale * rotation @ src_mean
    return np.column_stack([scale * rotation, shift])

def align_face(image, landmarks, size=112):
    landmarks = np.asarray(landmarks, dtype=np.float64)
    matrix = similarity_transform(landmarks, TEMPLATE * size / 112)
    return cv2.warpAffine(image, matrix, (size, size), flags=cv2.INTER_LINEAR)
```

## Pixel values

The right numbers depend on the model. Read its documentation or training code.

| Model family | Usual input |
|--------------|-------------|
| InsightFace recognition (ArcFace) | RGB, `(pixel - 127.5) / 127.5` |
| InsightFace detection (SCRFD) | `(pixel - 127.5) / 128` |
| Models trained on ImageNet | RGB, `(pixel / 255 - mean) / std` |

Three mistakes cause most "bad model" reports:

- **RGB and BGR mixed up.** OpenCV reads BGR.
- **Wrong scaling,** such as 0–1 instead of −1 to 1.
- **A different crop** from the one used in training.

A quick test: run the reference images of the model through your code and compare the embedding with the published one. The cosine similarity should be above 0.999.

## Liveness needs a different crop

Recognition wants the face alone. Liveness also needs the area around it, because the edge of a phone, a finger or a paper border gives the attack away. Use the crop that the liveness model was trained with, and never feed it the aligned 112 × 112 image by default.

## Repair or reject?

Small corrections are fine: rotation from the EXIF data, moderate resizing. Do not "improve" the face with sharpening, beauty filters or generative upscaling before matching. They invent details that were never there. Ask for a better photo instead.

!!! success "Key takeaways"
    - Same landmarks, same template, same pixel values as in training.
    - Use a similarity transform, not a full affine one.
    - Recognition and liveness need different crops.
    - Test your preprocessing against reference embeddings.

<div class="ek-next" markdown>
[Face detection](face-detection.md)
[Image quality](face-quality-assessment.md)
[Face recognition](face-recognition-overview.md)
[Low-quality ID photos](cross-quality-face-matching.md)
</div>
