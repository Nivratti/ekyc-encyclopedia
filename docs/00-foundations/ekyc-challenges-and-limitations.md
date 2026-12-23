---
description: "eKYC fails in two directions: it lets a fraudster in, or it keeps an honest person out. Most of the challenges below push one of these errors up."
---

# Challenges and limits of eKYC

eKYC fails in two directions: it lets a fraudster in, or it keeps an honest person out. Most of the challenges below push one of these errors up. Knowing them helps you design the fallback before you need it.

## Capture and documents

| Challenge | Why it is hard | What helps |
|-----------|----------------|------------|
| Blur, glare, low light | Phones and rooms differ | Live guidance, automatic capture, clear retry messages |
| Thousands of document types | New versions appear every year | Generic checks, chip reading, a process for unknown IDs |
| Old ID photos | Faces change over ten years or more | Chip photo, step-up check, manual review |
| Many scripts and name formats | Names are written in several ways | Read the MRZ, compare names with tolerant rules |

Do not lower the face match threshold for old photos. That helps impostors with old IDs just as much. Move the case to [a stronger check](../02-biometrics-face/cross-age-face-matching.md) instead.

## Attacks

| Attack | What it does | Main defense |
|--------|--------------|--------------|
| Printed photo, screen, mask | Shows a fake face to a real camera | [Liveness detection](../02-biometrics-face/face-liveness-detection-overview.md) |
| Virtual camera, modified app | Sends fake video behind the camera | [Capture integrity checks](../02-biometrics-face/injection-attack.md) |
| Deepfake | Makes the fake face move and speak | Both of the above, plus [deepfake detection](../02-biometrics-face/deepfake-detection.md) |
| Edited or generated ID | Shows data that is not true | Chip reading, register lookup, [forensics](../03-document-verification/document-forensics-overview.md) |
| [Synthetic identity](../06-fraud-risk/synthetic-identity-fraud.md) | Combines real and invented data | Register lookup, device and behavior links |
| Money mule | A real person with a real ID sells the account | [Monitoring after opening](../06-fraud-risk/money-mule-detection.md) |

Head turns and blinks do not stop deepfakes or injected video by themselves. A real-time deepfake follows the instructions too.

## Rare events make false alarms

Fraud is rare in most portfolios, so even a good detector mostly flags honest people.

<figure class="ek-chart" markdown>
![1,000 dots for 1,000 applicants. 9 of 10 fraudsters are caught, 30 genuine people are flagged and 1 fraudster is missed](../assets/images/base-rate-light.svg#only-light)
![1,000 dots for 1,000 applicants. 9 of 10 fraudsters are caught, 30 genuine people are flagged and 1 fraudster is missed](../assets/images/base-rate-dark.svg#only-dark)
<figcaption>Example: 1% of applicants are fraudsters, and the detector finds 90% of them and wrongly flags 3% of genuine people.</figcaption>
</figure>

This is why alerts need a second look and why rejecting automatically on one signal is risky.

## Fairness and access

- **Error rates differ between groups.** Test by age, sex, skin tone and document type, and publish the results internally. See [fairness and bias](../02-biometrics-face/biometric-fairness-bias.md).
- **Not everyone can take a selfie.** Blind users, people with tremors and older people need more time, voice guidance or a person to help. See [accessibility](../05-onboarding-workflow/accessibility-ekyc.md).
- **Not everyone has a good phone, network or ID.** Offer a branch, an agent or a video call.

## Law and privacy

- **Rules differ by country** and change often. One global flow rarely fits all.
- **Two duties pull in opposite directions:** anti-money laundering law says keep records for years, privacy law says delete what you do not need. The answer is a [clear retention rule](../07-regulations-standards/gdpr-ekyc.md) for each data type.
- **Biometric data needs special protection** almost everywhere.

## Operations

- **Manual review becomes the bottleneck** when automation is tuned too strictly.
- **Models age.** New phones, documents and attacks reduce accuracy, so measure every week.
- **Vendors fail.** Plan for an outage before it happens.

!!! success "Key takeaways"
    - Every threshold trades fraud against rejected customers. Decide that trade openly.
    - Attacks on the camera and attacks behind the camera need different defenses.
    - Because fraud is rare, most alerts are false. Design the review process for that.
    - A fallback with a human being is part of the product.

<div class="ek-next" markdown>
[Fraud prevention framework](../06-fraud-risk/fraud-prevention-framework.md)
[Fairness and bias](../02-biometrics-face/biometric-fairness-bias.md)
[Retry and fallback](../05-onboarding-workflow/retry-fallback-strategies.md)
[Drift and retraining](../08-ai-ml-techniques/model-drift-retraining.md)
</div>
