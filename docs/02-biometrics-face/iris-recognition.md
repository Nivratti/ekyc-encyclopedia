---
description: "The iris is the colored ring around the pupil. Its fine pattern differs even between the two eyes of one person and between identical twins, and it stays stable for decades."
---

# Iris recognition

The **iris** is the colored ring around the pupil. Its fine pattern differs even between the two eyes of one person and between identical twins, and it stays stable for decades. That makes it one of the most accurate biometrics, but it needs an infrared camera.

## How it works

<ol class="ek-flow ek-flow--numbered">
<li><strong>Capture</strong>Near-infrared light shows the pattern even in dark eyes.</li>
<li><strong>Find</strong>Software marks the ring between pupil and white of the eye.</li>
<li><strong>Encode</strong>The pattern becomes a short binary code.</li>
<li><strong>Compare</strong>Count the bits that differ. Few differences mean the same eye.</li>
</ol>

## Where it is used

| Place | Why |
|-------|-----|
| **Aadhaar** | Keeps more than a billion people unique, and helps when fingerprints are worn |
| **Border control and airports** | Fast and contactless |
| **High-security areas** | Very low false match rate |
| **Refugee aid** | Works without documents |

## Strengths and weak points

| Strength | Weak point |
|----------|------------|
| Very few false matches, also in large databases | Special camera, short distance |
| Separates identical twins | Reflections on glasses, patterned contact lenses |
| Works with gloves or worn fingers | Eye diseases and some surgeries |
| Hard to collect without notice | Can be copied with high-resolution infrared photos and prints |

Normal phone cameras do not capture a usable iris, above all with dark eyes in visible light. For remote eKYC the face remains the practical choice.

!!! success "Key takeaways"
    - Excellent accuracy, special hardware.
    - Useful for national registers and borders, not for remote onboarding.
    - Needs its own liveness check, like every biometric.

<div class="ek-next" markdown>
[Biometrics overview](biometrics-overview.md)
[Fingerprint](fingerprint-ekyc.md)
[Infrared, depth and thermal](multi-spectral-liveness.md)
</div>
