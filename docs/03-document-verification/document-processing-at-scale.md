---
description: "A system that handles a hundred documents a day can break at a hundred thousand. The models are rarely the problem."
---

# Processing at scale

A system that handles a hundred documents a day can break at a hundred thousand. The models are rarely the problem. Queues, slow external services and uneven load are.

## A typical setup

```mermaid
graph LR
    A["API"] --> B["Queue"]
    B --> C["GPU workers<br/>find, read, forensics"]
    B --> D["CPU workers<br/>MRZ, barcode, rules"]
    B --> E["Connector workers<br/>registers, watchlists"]
    C --> F["Collect results"]
    D --> F
    E --> F
    F --> G["Decision and<br/>notification"]
```

A queue separates the steps. When a register is slow, only the connector workers wait, and the GPUs continue.

## How many machines do you need?

```
workers = peak requests per second × seconds per document / target load
```

**Example with assumed values:** 1 million documents a day, a peak three times the average, 0.25 seconds of GPU time per document, 60% target load.

| Step | Calculation | Result |
|------|-------------|--------|
| Average | 1,000,000 / 86,400 seconds | 11.6 per second |
| Peak | 11.6 × 3 | 34.7 per second |
| Busy GPUs | 34.7 × 0.25 | 8.7 |
| **GPUs to provide** | 8.7 / 0.6 | **15** |

Measure the 0.25 seconds with your own models, image sizes and batch size. It is the number that decides everything. Add spare machines for failures and updates.

## What brings the most

| Action | Why it helps |
|--------|--------------|
| **Reject bad photos on the phone** | The cheapest document is the one you never process |
| **Run steps in parallel** | Reading, forensics and lookups do not depend on each other |
| **Small batches** (4 to 16 images) | GPUs work better, waiting time grows only slightly |
| **Faster runtime and 16-bit numbers** | See [optimization](../08-ai-ml-techniques/model-optimization-quantization.md) |
| **Stop early** | An expired or unknown document needs no forensics |
| **Scale by queue length** | Better than by processor load, because GPUs look busy too early |

## When something fails

- **Time limits** for every external call, with a few retries and growing pauses
- **A unique request number,** so that a repeated request does not create a second case or a second bill
- **A separate queue for failed cases,** with an alarm
- **Clear states:** "waiting for the register" is not "rejected"
- **Limits per client,** so that one customer's campaign does not slow down everyone

!!! success "Key takeaways"
    - Calculate from the peak, not from the daily average.
    - Better photos save more than faster GPUs.
    - Slow external services need their own workers and time limits.

<div class="ek-next" markdown>
[GPU sizing](../09-infrastructure/gpu-infrastructure.md)
[Performance](../09-infrastructure/performance-optimization.md)
[Load testing](../09-infrastructure/load-testing-ekyc.md)
[Model serving](../08-ai-ml-techniques/model-serving-architecture.md)
</div>
