---
description: "Attackers use the same technology as defenders, do not need permission, and share what works. No provider stays ahead forever with one good model."
---

# AI arms race

Attackers use the same technology as defenders, do not need permission, and share what works. No provider stays ahead forever with one good model. What can be kept is **speed**: finding a new attack, understanding it and closing the gap faster than others.

## The shift

| Years | Typical attack | Defense that followed |
|-------|----------------|------------------------|
| **Until about 2018** | Printed photo, video on a screen | First liveness checks |
| **2019 to 2022** | Masks, first live face swaps | Better models, lab tests |
| **Since 2023** | Virtual cameras and injected deepfakes, sold as kits | Injection detection, proof of device and app |
| **Next** | Automated attacks on the whole onboarding | Signed data, links across many cases |

Each step moved the defense away from "does it look real?" towards "where does it come from?".

## Measure your speed

<ol class="ek-flow ek-flow--numbered">
<li><strong>Notice</strong>Alarm, review or report from outside.</li>
<li><strong>Understand</strong>Rebuild the attack in your own lab.</li>
<li><strong>Stop</strong>A rule or stricter path as a first aid.</li>
<li><strong>Repair</strong>New data, new model, tested.</li>
</ol>

Write down the time for each step. A good goal is to stop a new attack within **a day** and to repair within **a few weeks**. If you do not know your numbers, find out with an exercise.

## Where to invest

1. **Own attackers.** Two people who attack your product with common tools all year find more than one yearly test.
2. **Origin of the data.** Protected capture, proof of app and device, a random challenge, evaluation on the server. See [injection attacks](../02-biometrics-face/injection-attack.md).
3. **Several independent signals.** An attacker must then defeat all of them at the same time.
4. **Quick releases.** Models and rules that can be changed without an app update.
5. **Good data.** A clean library of attacks, with date and method, is worth more than a new network architecture.
6. **Connections.** The [network view](../06-fraud-risk/network-analysis-fraud.md) finds automated attacks even if every single picture is perfect.

## What not to expect

- **A model that finds all deepfakes.** It knows those from its training.
- **Content credentials (C2PA) as a solution.** They show the signed history of a file. They do not show that the scene in front of the camera was real, and most phones and apps do not support them for this purpose.
- **A certificate as protection.** A lab tests known attacks on one day.

## Talk about it honestly

Tell customers what you detect, what you do not detect and how quickly you react. "We stop everything" is refuted by the first case. "We found this attack on Monday, stopped it on Tuesday and informed you on Wednesday" creates trust.

!!! success "Key takeaways"
    - Speed of reaction is the lasting advantage.
    - Invest in origin, independent signals and own attackers.
    - Promise a process, not perfection.

<div class="ek-next" markdown>
[AI-powered fraud](../06-fraud-risk/ai-powered-fraud.md)
[Deepfake detection](../02-biometrics-face/deepfake-detection.md)
[Drift and retraining](../08-ai-ml-techniques/model-drift-retraining.md)
[Product roadmap](ekyc-product-roadmap.md)
</div>
