---
description: "A deepfake is a face, video or voice that software has created or changed."
---

# Deepfake detection

A **deepfake** is a face, video or voice that software has created or changed. In eKYC the usual aim is to look like the owner of a stolen ID, or like a person who does not exist. Detection asks: was this face digitally manipulated?

## Types that matter for eKYC

<div class="ek-figs ek-figs--two" markdown>
<figure class="ek-fig" markdown>
![A face with a dashed outline around the replaced area](../assets/images/photo-manipulated.svg)
<figcaption><strong>Changed face</strong>Part of a real picture is replaced. Traces are often at the border.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A video window sends a face directly into the app](../assets/images/inject-virtual.svg)
<figcaption><strong>Delivered by injection</strong>The fake video replaces the camera.</figcaption>
</figure>
</div>

| Type | What happens | Typical use |
|------|--------------|-------------|
| **Face swap** | The attacker's face is replaced by the victim's, also live | Passing a selfie or a video call |
| **Reenactment** | A single photo of the victim is made to move and speak | Passing head-turn tests |
| **Morph** | Two faces are blended into one ID photo | One passport, two users |
| **Fully generated face** | A person who never existed | [Synthetic identities](../06-fraud-risk/synthetic-identity-fraud.md) |
| **Voice clone** | A voice from a few seconds of audio | Call centers, video calls |

## Two questions, two defenses

```mermaid
graph TD
    A["Selfie or video"] --> B["Where does it come from?"]
    A --> C["What does it show?"]
    B --> D["Capture integrity:<br/>device, app, challenge"]
    C --> E["Deepfake detection:<br/>traces of manipulation"]
    D --> F["Decision with<br/>all signals"]
    E --> F
    style D fill:#6366f126,stroke:#6366f1
    style E fill:#6366f126,stroke:#6366f1
```

The first question is easier to answer for certain. A video that provably comes from the real camera cannot be a deepfake, unless a screen was filmed, and that is a job for [liveness](face-liveness-detection-overview.md).

## How detection works

| Approach | Looks at | Weak point |
|----------|----------|------------|
| **Blending traces** | Border between new and old face, different sharpness or noise | Fully generated images have no border |
| **Frequency patterns** | Unusual regularity that generators leave in the spectrum | Compression and resizing hide it |
| **Movement over time** | Flicker, unstable features, wrong mouth shapes | Needs video, newer tools are stable |
| **Physics and body** | Reflections in the eyes, light direction, pulse | Needs high quality |
| **Large pretrained models** | General features of real and fake images | Heavy, still needs retraining |

A well-known training trick is **self-blending** (SBI, 2022): blend a real face with a changed copy of itself. The model learns to find borders without seeing any real deepfake.

## The real problem: new generators

A detector that finds 99% of the fakes from known tools can fall towards guessing with a new one. Compression in messengers and video calls makes it worse. Therefore:

- Test on generators that were **not** in the training data, and report them separately.
- Test on images after the **same compression** your product uses.
- Update often, like a virus scanner.
- Treat the result as **one signal**. Beauty filters, strong compression and poor cameras cause false alarms.

Because fraud is rare, even a good detector mostly flags honest people. See the example in [challenges and limits](../00-foundations/ekyc-challenges-and-limitations.md#rare-events-make-false-alarms). Send alerts to a stronger check instead of rejecting directly.

## What about signed photos?

**C2PA** (Content Credentials) attaches a signed history to a picture: which device or program made it and what was changed. It proves the history of a file, not that the scene was real, and most phones and platforms still lose the data on the way. For eKYC, a signed capture inside your own SDK is more useful today.

!!! success "Key takeaways"
    - First prove where the video comes from, then judge what it shows.
    - Asking for more movement does not stop a live face swap.
    - Detectors fail on unknown generators, so test exactly that.
    - Use the result as a signal together with liveness and device checks.

<div class="ek-next" markdown>
[Injection attacks](injection-attack.md)
[Face liveness](face-liveness-detection-overview.md)
[AI-powered fraud](../06-fraud-risk/ai-powered-fraud.md)
[Voice](voice-biometrics.md)
</div>
