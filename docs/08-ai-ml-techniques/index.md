---
description: "These pages explain how the models behind eKYC are trained, tested and kept in good shape. They cover methods."
---

# Machine learning

These pages explain how the models behind eKYC are trained, tested and kept in good shape. They cover methods. What the models do is described under [Biometrics](../02-biometrics-face/index.md) and [Documents](../03-document-verification/index.md).

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Data</strong>Collect, label, vary.</li>
<li><strong>Train</strong>Start from a pretrained model.</li>
<li><strong>Evaluate</strong>New people, devices and attacks.</li>
<li><strong>Shrink</strong>Faster and smaller, same decisions.</li>
<li><strong>Deploy</strong>Silent, small share, everyone.</li>
<li><strong>Watch</strong>Drift, errors, new attacks.</li>
</ol>

## Which method for which problem?

| Problem | Start with |
|---------|------------|
| Little labeled data | [Transfer learning](transfer-learning-ekyc.md), then [active learning](active-learning.md) |
| Works in the lab, fails in the field | [Domain generalization](domain-generalization.md), [data augmentation](data-augmentation-ekyc.md) |
| Rare attacks | [Synthetic data](synthetic-data-generation.md) |
| New document types every month | [Few-shot learning](few-shot-zero-shot.md) |
| Too slow or too large | [Optimization](model-optimization-quantization.md), [distillation](knowledge-distillation.md) |
| Nobody trusts the result | [Evaluation](evaluation-methodology.md), [explainable AI](explainable-ai-ekyc.md) |
| Accuracy drops over time | [Drift and retraining](model-drift-retraining.md) |

## All pages

**Models**

- [CNNs](cnns-ekyc.md), [vision transformers](vision-transformers-ekyc.md), [foundation models](foundation-models-ekyc.md)
- [Multi-task learning](multi-task-learning.md), [knowledge distillation](knowledge-distillation.md)

**Training**

- [Transfer learning](transfer-learning-ekyc.md), [self-supervised learning](self-supervised-learning.md), [domain generalization](domain-generalization.md)
- [Data augmentation](data-augmentation-ekyc.md), [synthetic data](synthetic-data-generation.md)
- [Few-shot and zero-shot](few-shot-zero-shot.md), [active learning](active-learning.md)

**Evaluation**

- [Evaluation method](evaluation-methodology.md), [error analysis](error-analysis-ekyc.md), [explainable AI](explainable-ai-ekyc.md)

**Deployment**

- [Optimization and quantization](model-optimization-quantization.md), [model serving](model-serving-architecture.md), [edge deployment](edge-ai-deployment.md)
- [MLOps](mlops-ekyc.md), [drift and retraining](model-drift-retraining.md)
