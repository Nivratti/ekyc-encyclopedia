---
description: "Special sensors see what a normal camera cannot: distance, infrared light or heat. They make most fakes obvious."
---

# Infrared, depth and thermal liveness

Special sensors see what a normal camera cannot: distance, infrared light or heat. They make most fakes obvious. The problem is availability, because you do not choose your customer's phone.

## What each sensor shows

| Sensor | Real face | Print | Screen | Mask |
|--------|-----------|-------|--------|------|
| **Near infrared** | Skin with its typical reflection | Different, often pale | Usually **black**, because screens emit no infrared | Material looks different |
| **Depth** (dot pattern or time of flight) | Nose and cheeks in relief | Flat | Flat | Has relief, so not enough alone |
| **Thermal** | Warm, with typical pattern | Room temperature | Even warmth | Cold or uneven |
| **Short-wave infrared** | Skin is dark because of its water | Bright | No image | Clearly different |

## Where you can use them

| Situation | Sensors |
|-----------|---------|
| **Customer's own phone, app** | Normal camera. Depth on iPhones with Face ID, if your app asks for it |
| **Customer's browser** | Normal camera only |
| **Bank branch, ATM, border gate, kiosk** | Free choice. Infrared with depth is the usual pair |

!!! warning "Face ID is not your liveness check"
    When a customer unlocks an iPhone with Face ID, your app learns only that the phone recognized **its owner**. It does not learn who that is, and it gets no image. Use it to protect a login on a known phone, not to verify a new customer's identity. An app can read depth data from the front camera separately.

## Combining sensors

Fuse the results on the level of decisions first: every sensor has to agree. It is simple, and one broken sensor is easy to notice. Joint models that read all signals at once can be more accurate, but need synchronized training data from the same hardware.

Calibrate after installation. Sunlight contains strong infrared and can blind sensors near windows.

!!! success "Key takeaways"
    - Infrared stops screens, depth stops flat fakes, together they stop most attacks.
    - On customers' phones you have to plan with the normal camera.
    - Use special sensors where you control the hardware.

<div class="ek-next" markdown>
[3D masks](3d-mask-attacks.md)
[Face liveness](face-liveness-detection-overview.md)
[Channels](../05-onboarding-workflow/multi-channel-onboarding.md)
</div>
