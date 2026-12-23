---
description: "Customers start on a laptop, continue on a phone and sometimes finish in a branch."
---

# Channels

Customers start on a laptop, continue on a phone and sometimes finish in a branch. A good design lets them change the place without starting again, and adapts the checks to what each channel can prove.

## What each channel can do

| Channel | Strong at | Weak at |
|---------|-----------|---------|
| **App** | Chip reading, device proof, good camera | Needs installation |
| **Phone browser** | No installation | No chip, limited protection |
| **Computer browser** | Long forms | Poor camera, virtual cameras easy |
| **Branch** | Original document, special sensors, conversation | Opening hours, cost |
| **Agent or shop** | Reaches people without phone or network | Quality and honesty of the agent |
| **Video call** | Person involved, remote | Waiting time, cost |

## Moving between channels

```mermaid
graph LR
    A["Form on<br/>the computer"] -->|"QR code"| B["ID and selfie<br/>on the phone"]
    B -->|"automatic"| C["Computer shows<br/>the next step"]
    B -->|"not possible"| D["Branch or agent<br/>opens the same case"]
    style B fill:#6366f126,stroke:#6366f1
```

The QR code contains a one-time link that expires after a few minutes. Show the start of the process on both screens, so that people notice when somebody else sent them the code. Criminals use such links to let victims verify an account for them.

## One case, one record

- One case number for all channels
- Each piece of evidence notes **where and how** it was captured
- Rules know the channel: a selfie from a desktop webcam is weaker than one from the app
- Staff see what the customer has done already

## Agents

In many countries, small shops open accounts for their neighbors. This works with a few controls: verify the agent first, bind the agent's device, record the location, compare the results of agents, and let the customer confirm with an own code or fingerprint. Look for agents with many similar faces, addresses or failed payments.

!!! success "Key takeaways"
    - Let the phone do the camera work, even when the customer starts elsewhere.
    - Store the channel with the evidence and use it in the decision.
    - Protect the handover. It is an attractive target.

<div class="ek-next" markdown>
[Integration patterns](sdk-integration-patterns.md)
[Video KYC](../01-identity-verification/vkyc-video-kyc.md)
[Emerging markets](../11-business-strategy/ekyc-emerging-markets.md)
[Telecom](../10-case-studies/telecom-kyc.md)
</div>
