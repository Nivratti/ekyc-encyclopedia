---
description: "Active liveness asks the user to do something, such as turning the head. Passive liveness only asks the user to look at the camera. Neither is safer in general."
---

# Active vs passive liveness

**Active** liveness asks the user to do something, such as turning the head. **Passive** liveness only asks the user to look at the camera. Neither is safer in general. What counts is how each one behaves against the attacks you face.

## Comparison

| | Passive | Active |
|---|---------|--------|
| **User effort** | Look at the camera | Follow one or more instructions |
| **Time** | About a second | Several seconds |
| **Typical failure** | Poor light, weak camera | Instruction not understood, movement too fast |
| **Accessibility** | Better | Hard for people with limited movement or vision |
| **Printed photo** | Strong, when trained well | Strong |
| **Video on a screen** | Good, looks at the screen itself | Weak if the instructions are always the same, strong if random |
| **Mask with open eyes** | Depends on training data | Blink and gaze tests can be passed |
| **Real-time deepfake** | Weak alone | **Weak too:** the fake face follows every instruction |
| **Injected video** | Cannot see it | Only helps when the challenge is random and tied to the session |

## The most common misunderstanding

> "Active liveness stops deepfakes, because the person has to move."

It does not. In a real-time face swap a **real person** sits in front of the attacker's camera and moves as asked. The software only exchanges the face. The defense is to prove where the video comes from, not to ask for more movement. See [injection attacks](injection-attack.md) and [deepfake detection](deepfake-detection.md).

## Challenges and their value

| Challenge | Stops | Does not stop |
|-----------|-------|---------------|
| **Blink** | Still photo | Photo with cut-out eyes, any video |
| **Head turn, random order** | Photo, recorded video | Real-time face swap |
| **Follow a dot, random path** | Recorded video | Real-time face swap |
| **Random colored light** | Recorded video, many replays | Attacks that simulate the reflection in real time |

A challenge only has value when it is **random**, **created by the server**, **short-lived** and **checked on the server**.

## What to choose

```mermaid
graph TD
    A["Every session:<br/>passive liveness +<br/>capture integrity"] --> B{"Result"}
    B -->|clear| C["Continue"]
    B -->|"unclear or risky device"| D["Random active challenge<br/>or colored light"]
    D -->|clear| C
    D -->|"still unclear"| E["Video call, branch<br/>or another ID method"]
    style C fill:#10b98126,stroke:#10b981
    style D fill:#f59e0b26,stroke:#f59e0b
    style E fill:#f59e0b26,stroke:#f59e0b
```

This keeps the normal case easy and spends effort where the risk is.

!!! success "Key takeaways"
    - Passive is easier for people. Active is not automatically safer.
    - A fixed blink-and-turn routine can be recorded once and used forever.
    - Neither replaces the check that the video came from a real camera.
    - Always offer a route for people who cannot do the challenge.

<div class="ek-next" markdown>
[Face liveness](face-liveness-detection-overview.md)
[Injection attacks](injection-attack.md)
[Deepfake detection](deepfake-detection.md)
[Accessibility](../05-onboarding-workflow/accessibility-ekyc.md)
</div>
