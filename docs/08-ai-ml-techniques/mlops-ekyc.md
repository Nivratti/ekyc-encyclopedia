---
description: "MLOps is the routine that brings a model safely from an idea into production and back when something goes wrong."
---

# MLOps

**MLOps** is the routine that brings a model safely from an idea into production and back when something goes wrong. In eKYC it has one more purpose: a year later you must be able to say which model decided a case, and how it had been tested.

## The path of a model

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Data</strong>With version, source and permission.</li>
<li><strong>Training</strong>Settings and results are logged.</li>
<li><strong>Tests</strong>Always the same fixed sets.</li>
<li><strong>Approval</strong>A person signs the report.</li>
<li><strong>Release</strong>Silent first, then step by step.</li>
<li><strong>Watch</strong>New cases become new data.</li>
</ol>

## What to keep for every version

| Item | Why |
|------|-----|
| **Data version, source and permission** | Repeat the training, answer legal questions, delete a person's data |
| **Code, settings, random seed** | Repeat the result |
| **Test report** | Show why it was released |
| **Weights with a checksum** | Prove that the tested file is the one running |
| **Threshold** | Belongs to the model, not to the application |
| **Known weaknesses** | Honest list for operations and compliance |

A short **model card** with these points is enough for most teams.

## Three stages of release

<ol class="ek-flow ek-flow--numbered">
<li><strong>Silent</strong>The new model runs along, only the old one decides. Compare every difference.</li>
<li><strong>Small share</strong>1% to 10% of the traffic, watched closely.</li>
<li><strong>Everyone</strong>The old version stays ready for a quick return.</li>
</ol>

## Tools

Git and a shared folder can be enough for one model. When there are more, these help: MLflow or Weights & Biases for experiments and versions, DVC for data, Airflow or a similar scheduler for repeated training, Evidently or your normal monitoring for drift. Choose few tools, and use them consistently.

## Separate duties

The person who trains a model should not be the only one who approves it. A second person checks the report. For models that decide about customers, compliance should see results by group and the list of weaknesses.

!!! success "Key takeaways"
    - Data, code, weights, threshold and report form one version.
    - Silent run first, then a small share.
    - Someone else approves, and the way back is prepared.

<div class="ek-next" markdown>
[Drift and retraining](model-drift-retraining.md)
[Evaluation method](evaluation-methodology.md)
[CI/CD](../09-infrastructure/cicd-ekyc.md)
[Audit logs](../09-infrastructure/audit-logging-compliance.md)
</div>
