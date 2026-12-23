---
description: "A risk score summarizes many weak signals in one number: a new email address, a phone from an unusual country, three applications from one device."
---

# Risk scoring

A **risk score** summarizes many weak signals in one number: a new email address, a phone from an unusual country, three applications from one device. No single signal is proof. Together they show where to look more closely.

## Two different scores

| | Customer risk (AML) | Fraud risk |
|---|---------------------|------------|
| **Question** | How closely must we watch this customer? | Is this application genuine? |
| **Signals** | Country, job, product, PEP | Device, behavior, speed, links |
| **Result** | [Due diligence level](../01-identity-verification/cdd-customer-due-diligence.md) and review date | Continue, ask for more, review |
| **Owner** | Compliance | Fraud team |

Keep them apart. A minister is a high AML risk and usually no fraud risk.

## Signals for fraud risk

| Group | Examples |
|-------|----------|
| **Checks** | Scores of liveness, match and document, number of tries |
| **Device** | Emulator, root, virtual camera, seen before |
| **Network** | Distance to the address, data center, anonymizing service |
| **Contact data** | Age of the email, type of phone number, recent SIM change |
| **Speed** | Applications per device, address or document in one hour |
| **Behavior** | Pasted name, very fast or very even typing |
| **Links** | Connections to known fraud |

## Rules, model or both?

<ol class="ek-flow">
<li><strong>Rules</strong>For the law and for known patterns. Easy to explain, quick to change.</li>
<li><strong>Model</strong>For combinations nobody wrote down. Gradient boosted trees are the usual choice.</li>
<li><strong>Together</strong>Rules set the limits, the model ranks the rest.</li>
</ol>

Good signals matter more than the type of model.

## Problems to expect

- **Few examples.** Fraud is rare and confirmed late. Wait 60 to 90 days before you call a case "good".
- **You only see what you approved.** Rejected people never show whether they were honest. Approve a small random share under strict limits, or review them by hand, to learn.
- **Hidden discrimination.** Postal code, name or phone price can stand for origin or income. Test results by group, and remove signals you cannot justify.
- **Aging.** Attackers adapt within weeks. Watch and retrain.
- **Meaningless numbers.** "72" helps nobody. Calibrate: of 100 cases with a risk of 10%, about ten should be fraud.

## Explain the result

Store the three strongest reasons with every score: "third application from this device today", "email created yesterday". Reviewers work faster, and you can answer an appeal.

!!! success "Key takeaways"
    - The score decides where to look, not who is guilty.
    - It never replaces a [mandatory check](../05-onboarding-workflow/decision-engine-architecture.md).
    - Calibrate, explain and test for unfair effects.

<div class="ek-next" markdown>
[Decision engine](../05-onboarding-workflow/decision-engine-architecture.md)
[Device intelligence](device-intelligence.md)
[Explainable AI](../08-ai-ml-techniques/explainable-ai-ekyc.md)
[Fraud economics](fraud-economics-roi.md)
</div>
