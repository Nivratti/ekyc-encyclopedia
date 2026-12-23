---
description: "Face detection finds faces in an image and returns a box, a confidence score and usually five landmarks for each one."
---

# Face detection

**Face detection** finds faces in an image and returns a box, a confidence score and usually five landmarks for each one. It is the first step for matching and for liveness, so a mistake here spoils everything after it.

## What you get back

| Output | Used for |
|--------|----------|
| **Box** | Cropping the face, checking its size and position |
| **Confidence** | Dropping false detections |
| **Five landmarks** | [Alignment](face-alignment-preprocessing.md): eyes, nose, mouth corners |
| **Number of faces** | A selfie needs exactly one |

## Rules for a selfie

<div class="ek-figs ek-figs--four" markdown>
<figure class="ek-fig" markdown>
![One face fills the oval in the frame](../assets/images/frame-good.svg)
<figcaption><strong><span class="ek-dot ek-dot--ok"></span>Good</strong>One face, centered.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![The face is tiny in the frame](../assets/images/frame-small.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Too far</strong>"Move closer."</figcaption>
</figure>
<figure class="ek-fig" markdown>
![The face is larger than the frame](../assets/images/frame-large.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Too close</strong>"Move back a little."</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Two people are in the frame](../assets/images/frame-multiple.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Two faces</strong>"Only you, please."</figcaption>
</figure>
</div>

A second, much smaller face in the background, on a poster or a T-shirt for example, should not block the customer. Compare the sizes before you reject.

## Common detectors

Average precision on the WIDER FACE validation set, tested at 640 × 480 pixels:

| Detector | Compute | Easy | Medium | Hard |
|----------|---------|------|--------|------|
| **SCRFD-0.5GF** | 0.5 GFLOPs | 90.6% | 88.1% | 68.5% |
| **SCRFD-2.5GF** | 2.5 GFLOPs | 93.8% | 92.2% | 77.9% |
| **SCRFD-10GF** | 10 GFLOPs | 95.2% | 93.9% | 83.1% |
| **SCRFD-34GF** | 34 GFLOPs | 96.1% | 94.9% | 85.3% |
| **RetinaFace (ResNet-50)** | about 38 GFLOPs | 94.9% | 91.9% | 64.2% |
| **TinaFace** | about 173 GFLOPs | 95.6% | 94.3% | 81.4% |

The hard set is full of tiny faces in crowds. A selfie is an easy case, so a small detector is enough. For the camera preview on the phone, very light detectors such as BlazeFace (MediaPipe) or YuNet (OpenCV) work well.

## Faces on ID documents

- Crop the document first and scale it up. The printed face is small.
- Some IDs show a second, transparent "ghost" photo. Take the larger one in the expected place.
- Holograms and glare may cover part of the face. Ask for another photo with less light.
- If the ID has a chip, use the [chip photo](../03-document-verification/nfc-chip-reading.md) instead. It is larger and signed.

## Example

```python
import cv2
from insightface.app import FaceAnalysis

app = FaceAnalysis(name="buffalo_l", allowed_modules=["detection"])
app.prepare(ctx_id=-1, det_size=(640, 640))     # -1 = CPU

image = cv2.imread("selfie.jpg")                # InsightFace expects BGR, as OpenCV reads it
faces = [f for f in app.get(image) if f.det_score >= 0.6]

if len(faces) != 1:
    print("Please make sure that exactly one face is visible")
else:
    x1, y1, x2, y2 = faces[0].bbox
    print("width:", x2 - x1, "landmarks:", faces[0].kps.shape)   # (5, 2)
```

!!! warning "Check the license of the model, not only of the code"
    InsightFace code is MIT licensed, but its ready-made models, including `buffalo_l`, are for non-commercial research only. A commercial product needs a separate license or other weights.

## Practical settings

| Setting | Good starting point | Why |
|---------|--------------------|-----|
| Input size | Long side 640 pixels | Faces of a selfie stay large enough |
| Confidence | 0.5 to 0.7 | Lower finds more faces and more mistakes |
| Overlap limit (NMS) | 0.4 | Merges double boxes |
| Smallest face for matching | About 112 pixels wide | The recognition model works with 112 × 112 |

If no face is found in a photo that fills the whole image, add a border around it and try again. Detectors expect some space.

!!! success "Key takeaways"
    - One face, large enough, with five landmarks: that is all matching needs.
    - A small detector is enough for selfies.
    - Prefer the chip photo to the printed photo on an ID.
    - Read the license of pretrained models before you ship them.

<p class="ek-sources" markdown="span">**Source:** Guo and others, *Sample and Computation Redistribution for Efficient Face Detection*, [arXiv 2105.04714](https://arxiv.org/abs/2105.04714).</p>

<div class="ek-next" markdown>
[Alignment and preprocessing](face-alignment-preprocessing.md)
[Image quality](face-quality-assessment.md)
[Face biometrics in eKYC](face-biometrics-in-ekyc.md)
</div>
