---
description: "A liveness model searches for traces that a fake leaves behind."
---

# What liveness models look for

A liveness model searches for traces that a fake leaves behind. Knowing them helps you to collect the right training data, to capture better images and to explain a rejection.

## The clues

| Clue | What it reveals | Prints | Screens | Masks |
|------|-----------------|--------|---------|-------|
| **Print dots and paper fibers** | Halftone pattern of the printer | Yes | | |
| **Moiré stripes** | Pixel grid of the screen meets the camera | | Yes | |
| **Color** | Paper and screens show fewer or shifted colors | Yes | Yes | Some |
| **Shine and reflections** | Glass, glossy paper and silicone reflect differently from skin | Yes | Yes | Yes |
| **Depth and shape** | A flat object has no nose | Yes | Yes | |
| **Edges and surroundings** | Phone frame, fingers, paper border | Yes | Yes | |
| **Movement over time** | Skin moves in detail, a print moves as one piece | Yes | Some | Yes |
| **Light response** | How the face reacts to a changing screen color | Yes | Yes | Some |

No clue works alone. A good print has no moiré, a bright screen has no paper texture, and a mask has real depth.

## How software uses them

**Classic methods** described one clue by hand, such as texture (local binary patterns) or frequency peaks (Fourier transform). They are fast and easy to understand, and they fail when the camera or the attack changes.

**Neural networks** learn the clues from data. Some designs push them in the right direction:

- **Central difference convolution** looks at small differences between neighboring pixels, where print dots and moiré live.
- **Depth supervision** asks the network to predict a depth map: a face for real people, zero for flat fakes.
- **Patch learning** judges many small pieces, so that the network cannot rely on the background.

## Protect the clues during capture

The clues are tiny. Everyday processing destroys them:

| Step | Damage |
|------|--------|
| Strong JPEG compression | Removes print dots and moiré, adds its own pattern |
| Resizing before the model | Creates or hides moiré |
| Beauty filters and noise reduction | Make skin as smooth as a mask |
| Tight face crop | Cuts off phone frames and paper edges |
| Video calls | Heavy compression leaves mostly movement and shape |

Send the camera image to the model with as little processing as possible, and train with the **same** processing that production uses.

## A trap: learning the wrong thing

If all real photos in the training set come from one phone and all attacks from another, the network learns to recognize the **phone**. It scores 99% in the laboratory and fails outside. Record both classes with the same devices, rooms and people.

!!! success "Key takeaways"
    - Clues differ by attack, so a model needs several of them.
    - Moiré means screen, dots mean print.
    - Compression and filters erase the evidence.
    - Balanced recording prevents the model from learning shortcuts.

<div class="ek-next" markdown>
[Model architectures](liveness-model-architectures.md)
[Domain generalization](domain-generalization-liveness.md)
[Attack types](presentation-attack-types.md)
[Datasets](liveness-datasets.md)
</div>
