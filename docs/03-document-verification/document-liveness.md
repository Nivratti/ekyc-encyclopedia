---
description: "Document liveness checks whether the physical original is in front of the camera, and not a picture of it. It is the counterpart of face liveness."
---

# Document liveness

**Document liveness** checks whether the **physical original** is in front of the camera, and not a picture of it. It is the counterpart of [face liveness](../02-biometrics-face/face-liveness-detection-overview.md). It matters because pictures of real IDs are easy to find: in leaks, emails and social media.

## Three common cases

<div class="ek-figs ek-figs--wide" markdown>
<figure class="ek-fig" markdown>
![An original card](../assets/images/doc-good.svg)
<figcaption><strong><span class="ek-dot ek-dot--ok"></span>Original</strong>Plastic, printed by the issuer.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A card shown on a computer screen with stripes](../assets/images/doc-screen.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Screen</strong>Stripes (moiré), frame, glow.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A gray copy on paper](../assets/images/doc-print.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Paper copy</strong>Print dots, paper edges, dull colors.</figcaption>
</figure>
</div>

## Clues

| Clue | Screen | Paper copy | Copy on plastic |
|------|--------|------------|-----------------|
| **Moiré stripes** | Yes | | |
| **Print dots, paper fibers** | | Yes | Dots |
| **Frame, cursor, buttons** | Yes | | |
| **Edges and thickness of a card** | Missing | Missing | Present |
| **Hologram changes when tilted** | No | No | No or wrong |
| **Reflections** | Of the whole glass | Matte | Similar to the original |

The copy on plastic is the hardest. A short video in which the customer tilts the card helps, because a real hologram changes and a printed one does not. See [security features](security-feature-validation.md).

## Not every copy is fraud

People take a picture of the ID on their laptop because the card is in another room. Say what is needed: "Please photograph the original card, not a copy." Many will simply do it. Repeated tries with different screens are a warning sign.

Some originals are digital: DigiLocker, a mobile driving licence, an ID in an app. Do not ask for a photo of the phone. Verify the signature or connect to the source.

## Testing

- There is no ISO standard for document liveness like ISO/IEC 30107 for faces. Ask vendors for their test plan. The FIDO Alliance has a certification program for document checks.
- **NIST SP 800-63A-4** allows at most 10% false accepts and 10% false rejects for automated document validation.
- Record tests with many screens, printers, papers and phones, and the originals under the same conditions.
- Remember that an injected image bypasses this check as well. The [capture](../02-biometrics-face/injection-attack.md) has to be protected.

!!! success "Key takeaways"
    - Accept the original in front of a live camera, not a picture of it.
    - Moiré points to a screen, dots to a print.
    - Tilting the card on video is the best test for plastic copies.
    - Explain before you accuse.

<div class="ek-next" markdown>
[Document forensics](document-forensics-overview.md)
[Security features](security-feature-validation.md)
[Capture and quality](document-capture-quality.md)
[Attack types for faces](../02-biometrics-face/presentation-attack-types.md)
</div>
