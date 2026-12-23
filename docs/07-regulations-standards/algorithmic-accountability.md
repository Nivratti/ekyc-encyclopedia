---
description: "When software approves or rejects a customer, the business must be able to say why, let a person look again, and show that the system treats groups fairly."
---

# Explaining automated decisions

When software approves or rejects a customer, the business must be able to say **why**, let a person look again, and show that the system treats groups fairly. This is called algorithmic accountability.

## What the law asks for

| Rule | Main point |
|------|------------|
| **GDPR Article 22** | People have a right not to face important decisions made only by a machine, apart from some exceptions. They can ask for a human, give their view and contest the result |
| **EU court rulings** | A score from a third party can itself be such a decision, and people can ask for an understandable explanation of the logic |
| **EU AI Act** | Extra duties for high-risk systems. A 1:1 face check is [not on that list](eu-ai-act-biometrics.md), but credit scoring is |
| **US credit law** | Lenders must give the specific reasons for a refusal |

## What to tell the customer

Record the full reason internally. Tell the customer enough to act on, and not more.

| Internal reason | Message to the customer |
|-----------------|-------------------------|
| Photo too blurred | "The photo is not sharp. Please try again in better light." |
| Selfie and ID do not match | "We could not confirm that the selfie and the ID show the same person. You can try again or book a video call." |
| Liveness failed | "We could not confirm the selfie. Please try again or visit a branch." |
| Signs of a forged document | "We could not verify this document. Please use another ID or contact us." |
| Possible sanctions match | "We need more time to review your application." |

Do not mention a sanctions hit, a suspicion or a fraud rule. That can be illegal **tipping off**, and it teaches attackers how to improve.

## What to keep for each decision

- Inputs and scores of every check
- Model and rule versions, and the thresholds used
- The rule that decided, or the person and their reason
- The message sent to the customer
- The result of an appeal

## Fairness

Measure error rates by age, sex, skin tone and document type, and set a limit for how far the worst group may be from the average. NIST SP 800-63A-4 uses 25% as its limit. The page on [fairness and bias](../02-biometrics-face/biometric-fairness-bias.md) shows how to measure it.

!!! success "Key takeaways"
    - Every automated rejection needs a reason, a record and a way to reach a person.
    - Internal reason and customer message are two different texts.
    - An appeal that nobody reads is not human oversight.

<div class="ek-next" markdown>
[EU AI Act](eu-ai-act-biometrics.md)
[GDPR](gdpr-ekyc.md)
[Explainable AI](../08-ai-ml-techniques/explainable-ai-ekyc.md)
[Decision engine](../05-onboarding-workflow/decision-engine-architecture.md)
</div>
