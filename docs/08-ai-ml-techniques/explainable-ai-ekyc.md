---
description: "Explainable AI makes the decision of a model understandable."
---

# Explainable AI

**Explainable AI** makes the decision of a model understandable. In eKYC three groups ask why: the customer who was rejected, the reviewer who has to decide, and the auditor who checks the system. They need three different answers.

## Who needs what

| Reader | Good explanation |
|--------|------------------|
| **Customer** | "The photo is too dark." A reason and a next step |
| **Reviewer** | The suspicious area on the image, similar known cases, strongest signals |
| **Auditor** | Versions, thresholds, rule that decided, test reports |
| **Developer** | Where does the model look, and is it a shortcut? |

## Methods

| Method | Works for | Limits |
|--------|-----------|--------|
| **Rules and reason codes** | Everything decided by rules | None. The best explanation where it is possible |
| **Predicted map** of the fake area | Forgery and liveness models trained for it | Needs training with such maps |
| **Grad-CAM and similar heat maps** | Image classifiers | Rough. Can look convincing even when the model is wrong |
| **SHAP** | Risk models with named inputs, such as device or email age | Useless for the 512 numbers of a face embedding, which have no meaning of their own |
| **Similar examples** | Reviewers and developers | Shows other people's data. Restrict it |
| **What would have to change?** | Quality checks, risk models | Can teach attackers |

!!! warning "A heat map is not a proof"
    Tests have shown that some of these methods draw almost the same map for an untrained network. Use heat maps to find ideas, for example "it looks at the background", and confirm them with an experiment: change the background and see whether the result changes.

## How to explain a face match

A face model compares directions in space. There is no true answer such as "the nose does not fit". Honest explanations are: score and threshold, quality of both photos, age of the ID photo, and how often scores like this occur for the same and for different people. Do not invent facial features as a reason.

## Legal background

The GDPR gives people meaningful information about automated decisions, and other laws ask for concrete reasons for a refusal. None of them demands a heat map. See [explaining decisions](../07-regulations-standards/algorithmic-accountability.md).

!!! success "Key takeaways"
    - Decide first who needs the explanation.
    - Rules and reason codes beat every heat map.
    - Check explanations with experiments.

<div class="ek-next" markdown>
[Explaining decisions](../07-regulations-standards/algorithmic-accountability.md)
[Risk scoring](../06-fraud-risk/risk-scoring-engines.md)
[Error analysis](error-analysis-ekyc.md)
</div>
