---
description: "A quality check decides whether a photo is good enough to use. A blurred or dark selfie makes genuine customers fail and gives attackers cover."
---

# Face image quality

A quality check decides whether a photo is good enough to use. A blurred or dark selfie makes genuine customers fail and gives attackers cover. The best moment to fix it is while the customer still holds the phone.

## What to check

| Factor | How to measure | Starting point | Tell the customer |
|--------|----------------|----------------|-------------------|
| **Size** | Pixels between the eyes | At least 60, better 90 | "Move closer" |
| **Sharpness** | Variance of the Laplacian, on a face crop of fixed size | Calibrate with your own photos | "Hold still" |
| **Light** | Mean brightness of the face | 80 to 200 of 255 | "Find better light" |
| **Even light** | Difference between left and right half | Small | "Turn towards the light" |
| **Turn** (yaw, pitch) | Head pose from landmarks | Up to 15° | "Look straight ahead" |
| **Eyes** | Open, not hidden by reflections | Both visible | "Open your eyes" |
| **Covered face** | Mask, hand, hair, sunglasses | Eyes, nose and mouth free | "Remove the mask" |

These numbers are starting points, not standards. A limit such as "Laplacian above 100" means nothing until you fix the crop size, because the value changes with resolution.

## One score or several?

Use both:

- **Single factors** produce helpful messages: "too dark" is useful, "quality 42" is not.
- **One overall score** predicts whether the photo will work for matching. The standard **ISO/IEC 29794-5:2025** defines such a score from 0 to 100, and the open-source tool **OFIQ** calculates it.

Other well-known methods are SER-FIQ, MagFace and CR-FIQA. They learn from the recognition model which images it can handle.

## What to do with a poor photo

```mermaid
graph TD
    A["Quality check"] -->|good| B["Continue"]
    A -->|poor| C["Say what is wrong<br/>and try again"]
    C --> A
    C -->|"still poor after a few tries"| D["Offer another way:<br/>help, video call, branch"]
    style B fill:#10b98126,stroke:#10b981
    style D fill:#f59e0b26,stroke:#f59e0b
```

!!! danger "Never lower the match threshold for a poor photo"
    A blurred face matches more people, not fewer. If you relax the threshold for poor photos, attackers will send poor photos. Liveness cannot make up for it, because a live impostor passes liveness.

## Rules for passport photos

ICAO asks for a frontal view, a neutral expression, open eyes, a plain light background and even light, without reflections on glasses. At least 90 pixels between the eyes are expected in the digital photo. Selfies cannot meet all of this, and they do not need to.

## Fair limits

Brightness limits that work for light skin can reject darker skin. Measure the light on the face relative to the skin tone, or judge visible detail instead of brightness. Test the rejection rate for each group.

!!! success "Key takeaways"
    - Check quality live and give one clear instruction at a time.
    - Calibrate limits on your own photos with a fixed crop size.
    - A poor photo means retry or another route, never a lower threshold.
    - ISO/IEC 29794-5 and OFIQ provide a common score.

<div class="ek-next" markdown>
[Face detection](face-detection.md)
[Matching and thresholds](face-matching-thresholds.md)
[UX best practices](../05-onboarding-workflow/ekyc-ux-best-practices.md)
[Accessibility](../05-onboarding-workflow/accessibility-ekyc.md)
</div>
