---
description: "A presentation attack shows something fake to the camera: a print, a screen, a mask. The object is called the attack instrument."
---

# Attack types

A **presentation attack** shows something fake to the camera: a print, a screen, a mask. The object is called the **attack instrument**. This page sorts the types by effort, because effort decides how often you will meet them.

## The main types

<div class="ek-figs ek-figs--wide" markdown>
<figure class="ek-fig" markdown>
![A printed photo held in front of the camera](../assets/images/present-print.svg)
<figcaption><strong>Print</strong>Flat, curved or cut out. Costs almost nothing.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A phone screen showing a face](../assets/images/present-screen.svg)
<figcaption><strong>Screen</strong>Photo, video or a live deepfake on a display.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A person wearing a mask](../assets/images/present-mask.svg)
<figcaption><strong>Mask</strong>Paper, resin, latex or silicone.</figcaption>
</figure>
</div>

| Attack | Effort | Typical clues |
|--------|--------|---------------|
| **Photo on normal paper** | Minutes | Paper texture, print dots, flat light, visible edges |
| **Photo print, bent around the face** | Minutes | Wrong shape at the sides, no movement |
| **Print with holes for eyes or mouth** | Minutes | Hard edges around the holes. Defeats blink tests |
| **Photo or video on a phone, tablet or monitor** | Minutes | Moiré stripes, reflections on glass, screen frame, unusual colors |
| **Paper mask in 3D** | Hours | Folds, matte surface |
| **3D-printed or resin mask** | Days | Rigid, no expression, edge at the neck |
| **Latex or silicone mask** | Days to weeks | Looks like skin, little movement around eyes and mouth |
| **Make-up, prosthetics** | Hours to days | Partial changes, often to look like the ID owner |

Prints show **dots**, screens show **moiré**. Moiré appears when the pixel grid of a screen meets the pixel grid of the camera. The two are often confused.

## Two goals of an attacker

- **Impersonation:** look like the owner of a stolen ID. This is the usual case.
- **Concealment:** not look like oneself, so that a [duplicate search](face-deduplication.md) or a watchlist does not find the person. Heavy make-up, extreme expressions or accessories point to it.

Test for both. Many reports only cover the first one.

## What is not a presentation attack

| Attack | Where it belongs |
|--------|------------------|
| Virtual camera, modified app, manipulated network traffic | [Injection attack](injection-attack.md) |
| Deepfake sent through a virtual camera | Injection attack |
| Deepfake shown on a screen in front of the camera | Presentation attack |
| Another real person who looks similar | Not detectable by liveness. The [face match](face-matching-thresholds.md) has to catch it |
| The real person acting under pressure or for money | Not detectable by liveness. Look at behavior and [mule signals](../06-fraud-risk/money-mule-detection.md) |

## Building a test set

- Use at least the types that laboratories test at [level 1 and 2](ibeta-certification.md).
- Vary paper, printer, screen, distance, angle and light. Ten good variations of one type teach more than a thousand copies.
- Attack your own product with the final app on real phones, not with image files.

!!! success "Key takeaways"
    - Cheap attacks are the most frequent, expensive ones the most dangerous.
    - Dots come from prints, moiré from screens.
    - Injected video is a different class of attack with a different defense.

<div class="ek-next" markdown>
[3D masks](3d-mask-attacks.md)
[What models look for](face-anti-spoofing-features.md)
[Injection attacks](injection-attack.md)
[PAD testing](iso-30107-pad-testing.md)
</div>
