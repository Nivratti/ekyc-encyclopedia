---
description: "People do an identity check once every few years, often in a hurry and with a camera they do not trust."
---

# UX best practices

People do an identity check once every few years, often in a hurry and with a camera they do not trust. Good design answers three questions at every moment: what should I do, why, and how long will it take?

## Before the camera opens

- **Say what is needed:** "Your ID card and two minutes of time. You will take a photo of the card and of yourself."
- **Give the reason:** "The law requires us to verify your identity."
- **Say what happens to the photos,** with a link to the details.
- **Ask for the camera when it is needed,** after an explanation. Someone who refuses once has to find the setting again.

## During capture

<div class="ek-figs ek-figs--four" markdown>
<figure class="ek-fig" markdown>
![Face centered in an oval](../assets/images/frame-good.svg)
<figcaption><strong><span class="ek-dot ek-dot--ok"></span>Good</strong>Green frame, picture is taken automatically.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Face too small](../assets/images/frame-small.svg)
<figcaption><strong><span class="ek-dot ek-dot--warn"></span>"Move closer"</strong>One hint at a time.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Card complete and sharp](../assets/images/doc-good.svg)
<figcaption><strong><span class="ek-dot ek-dot--ok"></span>Good</strong>Whole card, no glare.</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Glare on the card](../assets/images/doc-glare.svg)
<figcaption><strong><span class="ek-dot ek-dot--warn"></span>"Tilt the card"</strong>Say what helps.</figcaption>
</figure>
</div>

- Take the photo automatically, and offer a button as a second way.
- Show **one** instruction, large and close to the camera.
- Do not rely on color alone. Add a symbol, a vibration or a voice.
- Let people check the document photo before sending it.

## Words that help

| Instead of | Write |
|------------|-------|
| "Verification failed" | "The photo is blurred. Hold the card still and try again." |
| "Error 4012" | "We could not read the document number. Please photograph the card again without glare." |
| "Liveness check unsuccessful" | "We could not confirm your selfie. Find better light and look at the camera." |
| "Rejected" | "We cannot open the account online. Please visit a branch or call us at ..." |
| "Invalid document" | "This document has expired. Do you have a passport or another valid ID?" |

Never blame the customer, and never explain which **fraud** check was triggered.

## After the last photo

- Show progress, and say what happens next.
- When a person has to look at it, name an honest time: "We will write to you by tomorrow at noon."
- Let people leave and come back without starting again.
- Send a message with the result, without a link that asks for data. Fraudsters copy exactly this.

## Common mistakes

- Asking for data that is on the ID anyway
- A time limit that is too short for older people
- Translated apps with untranslated error messages
- Testing with colleagues and new phones only

Watch five real customers doing it. It teaches more than any statistic.

!!! success "Key takeaways"
    - Explain first, then open the camera.
    - One clear hint at a time, in everyday words.
    - Every failure shows a next step.

<div class="ek-next" markdown>
[Conversion](conversion-optimization.md)
[Accessibility](accessibility-ekyc.md)
[Retry and fallback](retry-fallback-strategies.md)
[Document capture](../03-document-verification/document-capture-quality.md)
</div>
