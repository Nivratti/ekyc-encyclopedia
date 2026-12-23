---
description: "An injection attack skips the camera. The attacker feeds a prepared picture or video directly into the app, the browser or the network."
---

# Injection attacks

An **injection attack** skips the camera. The attacker feeds a prepared picture or video directly into the app, the browser or the network. The liveness model then receives a perfect image of a living person, and nothing in that image looks wrong.

## Where it happens

<figure class="ek-chart" markdown>
![The capture path from face to camera, app and server. Injection enters between camera and app, or between app and server](../assets/images/attack-map-light.svg#only-light)
![The capture path from face to camera, app and server. Injection enters between camera and app, or between app and server](../assets/images/attack-map-dark.svg#only-dark)
<figcaption>A presentation attack fools the camera. An injection attack replaces it.</figcaption>
</figure>

| Way in | How it works | Where it is easy |
|--------|--------------|------------------|
| **Virtual camera** | Software pretends to be a webcam and plays a video | Desktop browsers |
| **Emulator** | A fake phone on a computer with a fake camera | Android |
| **Modified phone or app** | The camera function is replaced while the app runs | Rooted or jailbroken phones |
| **Hardware** | A capture device sends video over USB as if it were a camera | Computers |
| **Network or API** | The request to the server is changed or created by a script | Services that accept plain image uploads |

Together with a real-time [deepfake](deepfake-detection.md) this is the strongest attack on remote identity checks today. It also scales: once the setup works, it can be repeated thousands of times.

## Defense in layers

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Trusted app</strong>Check with Play Integrity or App Attest that the app and device are genuine.</li>
<li><strong>Own capture</strong>Record inside your SDK. Never accept a file from the gallery.</li>
<li><strong>Server challenge</strong>A random, short-lived task: a light sequence, a movement, a number.</li>
<li><strong>Protected transport</strong>Sign and encrypt the recording for exactly this session.</li>
<li><strong>Analysis</strong>Look for traces of virtual cameras, repeated frames and wrong timing.</li>
<li><strong>Patterns</strong>Same background, device or video in many sessions.</li>
</ol>

No single layer is enough. An attacker who controls the phone can remove any check that runs only on the phone, so the **server** has to verify the result of every layer.

## How strong is each platform?

| Platform | Strength | What to do |
|----------|----------|------------|
| **iOS app** | Highest | App Attest, checks for jailbreak |
| **Android app** | Good on certified devices | Play Integrity with a server check, checks for root and hooks. The older SafetyNet service has been switched off |
| **Mobile browser** | Weak | Strict challenge, or move the user to the app |
| **Desktop browser** | Weakest | Continue on the phone with a QR code. Keep webcams for low risk |

The name of the camera ("OBS Virtual Camera") is a useful hint but easy to change. Treat it as one signal.

## What to do with a suspicion

Do not tell the attacker which signal failed. Let the session end with a neutral message, mark device and network data, and route the customer to a stronger method: the app, chip reading, a video call or a branch. Some honest customers also use virtual cameras or rooted phones.

## Testing

- **CEN/TS 18099** (first published in 2024) describes how to test injection attack detection. Laboratories offer tests against it.
- An international standard, **ISO/IEC 25456**, was still a draft in November 2026.
- **ETSI TS 119 461** and **NIST SP 800-63A-4** both require defenses against injected and manipulated media.
- Ask your vendor for a test report with version and date, in addition to the [PAD report](ibeta-certification.md).

Test yourself as well: a virtual camera, an emulator and a rooted phone are enough for a first honest picture.

!!! success "Key takeaways"
    - Liveness detection does not see injection. It needs its own defense.
    - Trust in the capture comes from device checks, server challenges and signed data together.
    - Browsers on computers are the weakest place. Prefer the native app.
    - Ask for an injection test, not only for a liveness test.

<p class="ek-sources" markdown="span">**Source:** [NIST SP 800-63A-4](https://pages.nist.gov/800-63-4/sp800-63a.html), section 3.14, for required controls.</p>

<div class="ek-next" markdown>
[Deepfake detection](deepfake-detection.md)
[Face liveness](face-liveness-detection-overview.md)
[SDK architecture](../05-onboarding-workflow/ekyc-sdk-architecture.md)
[Device intelligence](../06-fraud-risk/device-intelligence.md)
</div>
