---
description: "Liveness detection decides whether a real, living person is in front of the camera, and not a photo, a screen or a mask."
---

# Face liveness detection

**Liveness detection** decides whether a real, living person is in front of the camera, and not a photo, a screen or a mask. The technical name is **presentation attack detection (PAD)**. Without it, face matching is useless: anyone can hold up a photo of the ID owner.

## Why a face match is not enough

<div class="ek-figs ek-figs--four" markdown>
<figure class="ek-fig" markdown>
![A person looks into the camera](../assets/images/frame-good.svg)
<figcaption><strong><span class="ek-dot ek-dot--ok"></span>Real person</strong>Match: yes. Live: yes.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A hand holds a printed photo of the person](../assets/images/present-print.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Printed photo</strong>Match: yes. Live: no.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A phone screen shows the person](../assets/images/present-screen.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Screen</strong>Match: yes. Live: no.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A person wears a mask of another face](../assets/images/present-mask.svg)
<figcaption><strong><span class="ek-dot ek-dot--bad"></span>Mask</strong>Match: perhaps. Live: no.</figcaption>
</figure>
</div>

All four can show the right face. Only the first one is the right person.

## Two places to attack

<figure class="ek-chart" markdown>
![The capture path from face to camera, app and server. Presentation attacks happen in front of the camera, injection attacks behind it](../assets/images/attack-map-light.svg#only-light)
![The capture path from face to camera, app and server. Presentation attacks happen in front of the camera, injection attacks behind it](../assets/images/attack-map-dark.svg#only-dark)
<figcaption>Liveness detection guards the front of the camera. Everything behind it needs its own protection.</figcaption>
</figure>

A liveness model judges **what the picture shows**. It cannot know whether the picture came from the camera. A perfect video of a real person, sent through a virtual camera, looks alive. See [injection attacks](injection-attack.md).

## How liveness is detected

| Approach | What the user does | How it works |
|----------|--------------------|--------------|
| **Passive** | Looks at the camera | Software examines texture, light, depth and surroundings |
| **Active** | Turns, blinks, follows a dot | Software checks whether the movement fits the instruction |
| **Colored light** | Looks at a flashing screen | Software checks how the skin reflects a random color sequence |

Many products combine them. The page on [active and passive liveness](active-vs-passive-liveness.md) compares strengths.

The clues are described in [what models look for](face-anti-spoofing-features.md), the networks in [model architectures](liveness-model-architectures.md).

## The hard part: new attacks

A model does very well on the attacks it was trained with, and often badly on the next printer, screen, phone or room. Researchers call this [domain generalization](domain-generalization-liveness.md). Three habits help more than any architecture:

- Collect attacks continuously, with many phones, screens, papers and lighting conditions.
- Keep a test set of devices and attacks that the model has **never** seen.
- Watch production: a sudden rise of failed or borderline cases often means a new attack.

## Setting the threshold

Like every biometric check, liveness trades two errors:

- **APCER:** share of attacks that get through, reported for the worst attack type
- **BPCER:** share of genuine people who are stopped

Choose the threshold on your own attack and customer data. A default of 0.5 has no meaning, because the output of a network is not a probability until it has been [calibrated](../08-ai-ml-techniques/evaluation-methodology.md).

| Result | Action |
|--------|--------|
| Clearly live | Continue |
| Unclear | One more try with better guidance, then another method |
| Clearly fake | Stop, tell the customer only that the selfie could not be confirmed, and raise the risk of the session |

!!! success "Key takeaways"
    - Liveness proves presence, face matching proves identity. You need both.
    - It protects the front of the camera only.
    - Unknown attacks are the real test. Keep collecting them.
    - Judge a product by its worst attack type, not by an average.

<div class="ek-next" markdown>
[Attack types](presentation-attack-types.md)
[Active vs passive](active-vs-passive-liveness.md)
[Injection attacks](injection-attack.md)
[iBeta PAD testing](ibeta-certification.md)
</div>
