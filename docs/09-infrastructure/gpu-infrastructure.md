---
description: "Graphics cards (GPUs) are expensive and often badly used. Before you buy or rent, calculate how many you need."
---

# GPU sizing

Graphics cards (GPUs) are expensive and often badly used. Before you buy or rent, calculate how many you need. The answer is usually smaller than expected, and sometimes it is zero.

## The formula

```
GPUs = checks per second at the peak × GPU seconds per check ÷ target load
```

**Example** with assumed values:

| Step | Value |
|------|-------|
| Checks per day | 100,000 |
| Share in the busiest hour | 12% = 12,000 |
| Checks per second at the peak | 12,000 ÷ 3,600 = **3.3** |
| GPU time per check, all models together | 0.25 seconds, **measured** |
| Target load, so that the queue stays short | 60% |
| Result | 3.3 × 0.25 ÷ 0.6 = 1.4, so **2** |
| One more, in case a machine fails | **3** |

Without the target load the calculation is wrong: at 95% load waiting times explode.

## Measure the GPU time

Do not use numbers from data sheets, and none from this page. Take 1,000 real photos, run **all** models as in production, with the same batch size, and divide the busy time by the number of checks. Repeat it after each new model version.

## Do you need a GPU at all?

| Situation | Answer |
|-----------|--------|
| Small models, some thousand checks per day | Processors are often enough, with 8-bit models and a good runtime |
| Many checks, several models, short answers | One small modern card, for example NVIDIA L4 |
| Large vision-language models | Cards with much memory |
| Training | Different machines, at other times |

The largest card is rarely the best. eKYC models are small and cannot fill it. Compare **cost per 1,000 checks**, not speed.

## Using them well

- **Several models on one card.** Face, document and text models easily fit into 24 GB together.
- **Batches** with a short waiting limit. See [model serving](../08-ai-ml-techniques/model-serving-architecture.md).
- **Processor and card in balance.** A card waits idle when a weak processor decodes the photos.
- **Scale by queue length,** not by processor load. New machines need minutes to start and to load models, so keep a reserve.
- **Fixed contracts** for the base load, flexible machines for peaks. Cheap machines that can be withdrawn at any time fit training and repeated calculations, not live checks.

!!! success "Key takeaways"
    - Peak load × measured time ÷ 60%, plus one spare.
    - Small cards, or no cards, are often enough.
    - Compare the cost per 1,000 checks.

<div class="ek-next" markdown>
[Model serving](../08-ai-ml-techniques/model-serving-architecture.md)
[Optimization and quantization](../08-ai-ml-techniques/model-optimization-quantization.md)
[Load testing](load-testing-ekyc.md)
[Cost](cost-optimization.md)
</div>
