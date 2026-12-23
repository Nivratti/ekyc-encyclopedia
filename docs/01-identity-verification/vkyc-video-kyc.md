---
description: "In Video KYC, a trained official verifies the customer during a live video call."
---

# Video KYC

In **Video KYC**, a trained official verifies the customer during a live video call. The official looks at the ID, compares the face and asks questions, while software checks liveness, face match and document. In India it is called **V-CIP** and counts the same as a face-to-face check.

## How a call works

```mermaid
sequenceDiagram
    participant C as Customer
    participant O as Bank official
    participant S as Software checks
    participant A as Auditor
    C->>O: Joins the video call
    S->>S: Device, location, liveness
    O->>C: Asks to show the ID
    S->>S: Read ID, compare face
    O->>C: Asks questions in random order
    O->>O: Accept, reject or escalate
    O->>A: Recording and results
    A->>A: Checks the case
    A-->>C: Account becomes active
```

The order of questions changes from call to call, so that nobody can prepare a recorded video.

## India: V-CIP rules

| Topic | Rule |
|-------|------|
| **Who** | A trained official of the bank itself, not an outside agent |
| **Where** | From the bank's own premises and network |
| **Customer location** | In India, confirmed by location data. Foreign or hidden IP addresses are blocked |
| **Checks** | Liveness, face match, PAN confirmed with the issuer |
| **Aadhaar** | OTP e-KYC, or an offline file or QR code that is not older than three working days |
| **Prompting** | If someone helps the customer with answers, the call ends |
| **Dropped call** | Start a new session |
| **Audit** | A second person reviews every case before the account works |
| **Storage** | Recording and data stay on systems in India, Aadhaar number masked |
| **Security** | Tests by auditors approved by CERT-In |

The customer never reads an OTP aloud. It is typed into the app.

Liveness checks must not exclude people with disabilities. After a Supreme Court ruling in 2025, the RBI told banks not to reject such applications without a human decision.

## Other countries

| Country | Situation |
|---------|-----------|
| **Germany** | Accepted with a trained agent, also from a specialized provider. The agent checks security features by tilting the ID |
| **Austria, Spain, Italy** | Accepted under national rules |
| **France** | Certified remote verification services (PVID) |
| **EU from July 2027** | Document-based remote methods need a justification when an e-ID is available, according to the draft rules |

## Compared with an automated check

| | Automated | Video KYC | Branch |
|---|-----------|-----------|--------|
| **Person involved** | Only for unclear cases | Always | Always |
| **Hours** | Any time | Staff hours | Branch hours |
| **Scales by** | Servers | Hiring and training | Branches |
| **Good for** | Large volumes | Legal requirement, unclear cases, people who need help | Complex or doubtful cases |

Many banks run the automated check first and offer a call only when it is needed.

## Risks to plan for

- **Deepfakes.** An official cannot reliably recognize a good face swap. Add [injection detection](../02-biometrics-face/injection-attack.md) and device checks.
- **Coached customers.** Mules follow instructions from someone outside the picture. Train staff to notice it.
- **Waiting time.** Long queues make customers leave. Offer appointments.
- **Tired staff.** Plan breaks and rotate tasks. Quality falls after many similar calls.
- **Weak networks.** Test at low bandwidth.

!!! success "Key takeaways"
    - A person decides, software supports. Neither is enough alone.
    - In India the official must belong to the bank and every case is audited before activation.
    - Use it where the law asks for it or where automation is not sure.

<p class="ek-sources" markdown="span">**Source:** [KYC requirements in India, December 2026](https://complead.ai/blog/kyc-requirements-in-india), summary of the RBI rules.</p>

<div class="ek-next" markdown>
[India - RBI KYC](../07-regulations-standards/rbi-kyc-master-direction.md)
[eKYC rules by country](ekyc-electronic-kyc-deep-dive.md)
[Injection attacks](../02-biometrics-face/injection-attack.md)
[Manual review](../05-onboarding-workflow/manual-review-workflow.md)
</div>
