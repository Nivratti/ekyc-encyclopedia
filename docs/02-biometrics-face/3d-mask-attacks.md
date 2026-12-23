---
description: "A mask gives a fake face the one thing a print does not have: real depth."
---

# 3D mask attacks

A mask gives a fake face the one thing a print does not have: **real depth**. Depth sensors and head-turn tests lose their value, and the system has to judge the material and the movement of the face.

## Types of masks

| Type | Made from | Effort | Looks like skin? |
|------|-----------|--------|------------------|
| **Paper mask** | Printed and folded paper | Low | No |
| **3D print, painted** | Plastic or resin | Medium | From a distance |
| **Resin mask** | Cast from a model of the face | Medium | Fairly |
| **Latex or silicone mask** | Flexible, covers head or face | High | Yes, in still photos very much |
| **Partial silicone pieces** | Nose, chin, eyebrows | High | Yes |

A good mask of a specific person needs photos from several sides or a 3D scan, plus time and money. That is why masks are rare in mass fraud and relevant for valuable targets.

## What gives a mask away

| Clue | Works with a normal camera? |
|------|------------------------------|
| **Movement:** stiff cheeks, eyes and mouth that do not move together | Yes, in video |
| **Edges:** gaps around eyes, lips and neck | Yes, at good resolution |
| **Surface:** too even, no pores, unusual shine | Yes, with training data |
| **Pulse:** tiny color changes from blood flow | Only with a steady, well-lit video |
| **Infrared:** skin and silicone reflect it differently | Needs an infrared camera |
| **Heat:** a mask is colder, or warms up unevenly | Needs a thermal camera |

On customers' own phones you only have the normal camera. Movement and surface, learned from many mask videos, are the realistic defense. Higher risk cases can move to a supervised place with [special sensors](multi-spectral-liveness.md).

## Datasets with masks

| Dataset | Content |
|---------|---------|
| **HiFiMask** (2021) | 54,600 videos, 75 people, 225 masks from plaster, resin and transparent material |
| **WMCA** (2019) | Masks and other attacks, recorded in color, depth, infrared and heat |
| **SiW-M** (2019) | 13 attack types, including several kinds of masks |
| **3DMAD** (2013) | 17 people with hard resin masks, color and depth |

They are for research. A commercial model needs its own masks or a license.

## How laboratories test it

iBeta includes 3D-printed, resin and latex masks at **level 2**, and hyper-realistic masks at **level 3**. See [iBeta PAD testing](ibeta-certification.md).

!!! success "Key takeaways"
    - Depth alone does not stop masks.
    - Video beats a single photo, because masks move badly.
    - Rare, but aimed at valuable accounts. Plan a step-up for them.

<div class="ek-next" markdown>
[Attack types](presentation-attack-types.md)
[Infrared, depth and thermal](multi-spectral-liveness.md)
[iBeta PAD testing](ibeta-certification.md)
[Datasets](liveness-datasets.md)
</div>
