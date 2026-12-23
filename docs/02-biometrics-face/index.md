---
description: "These pages explain how software finds a face, compares it with an ID photo and decides whether a real person is present."
---

# Biometrics

These pages explain how software finds a face, compares it with an ID photo and decides whether a real person is present. They cover the methods, the attacks and the numbers used to test both.

<div class="ek-figs ek-figs--four" markdown>
<figure class="ek-fig" markdown>
![A detector draws a box around a face](../assets/images/stage-detect.svg)
<figcaption><strong>Detect</strong>Is there exactly one face?</figcaption>
</figure>
<figure class="ek-fig" markdown>
![An upright face, cropped to 112 by 112 pixels](../assets/images/stage-align.svg)
<figcaption><strong>Prepare</strong>Upright and sharp?</figcaption>
</figure>
<figure class="ek-fig" markdown>
![A phone screen shows a face](../assets/images/present-screen.svg)
<figcaption><strong>Liveness</strong>A real person or a fake?</figcaption>
</figure>
<figure class="ek-fig" markdown>
![Two photos of the same person marked as a match](../assets/images/stage-embedding.svg)
<figcaption><strong>Match</strong>The person on the ID?</figcaption>
</figure>
</div>

## Start here

<div class="ek-cards ek-cards--three" markdown>
[:lucide-scan-face: **Face biometrics in eKYC** <span>The whole pipeline on one page.</span>](face-biometrics-in-ekyc.md){ .ek-card }
[:lucide-shield-check: **Face liveness** <span>Why a match is worthless without it.</span>](face-liveness-detection-overview.md){ .ek-card }
[:lucide-gauge: **Matching and thresholds** <span>What a score means and how to set the limit.</span>](face-matching-thresholds.md){ .ek-card }
</div>

## All pages

**Detect and prepare**

- [Biometrics overview](biometrics-overview.md): types, 1:1 and 1:N
- [Face detection](face-detection.md), [alignment and preprocessing](face-alignment-preprocessing.md), [image quality](face-quality-assessment.md)

**Match faces**

- [Face recognition](face-recognition-overview.md) and [architectures and losses](face-recognition-architectures.md)
- [Matching and thresholds](face-matching-thresholds.md)
- [Duplicate search (1:N)](face-deduplication.md)
- [Old ID photos](cross-age-face-matching.md) and [low-quality ID photos](cross-quality-face-matching.md)
- [Template protection](template-protection.md)

**Liveness**

- [Face liveness](face-liveness-detection-overview.md) and [active vs passive](active-vs-passive-liveness.md)
- [Attack types](presentation-attack-types.md) and [3D masks](3d-mask-attacks.md)
- [What models look for](face-anti-spoofing-features.md) and [model architectures](liveness-model-architectures.md)
- [Infrared, depth and thermal](multi-spectral-liveness.md)
- [Domain generalization](domain-generalization-liveness.md) and [datasets](liveness-datasets.md)

**Digital attacks**

- [Injection attacks](injection-attack.md), [deepfake detection](deepfake-detection.md), [adversarial attacks](adversarial-attacks-face.md)

**Testing**

- [Error rates explained](biometric-performance-metrics.md)
- [ISO/IEC 30107 PAD testing](iso-30107-pad-testing.md), [iBeta PAD testing](ibeta-certification.md), [NIST FRTE](nist-frvt.md)
- [Fairness and bias](biometric-fairness-bias.md)

**Beyond the face**

- [Fingerprint](fingerprint-ekyc.md), [iris](iris-recognition.md), [voice](voice-biometrics.md), [behavior](behavioral-biometrics.md)
- [On-device processing](on-device-biometric-processing.md)
