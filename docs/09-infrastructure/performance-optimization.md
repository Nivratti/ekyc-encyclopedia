---
description: "Customers feel the total time, from the first screen to the answer. In most systems the models are not the slowest part."
---

# Performance

Customers feel the **total** time, from the first screen to the answer. In most systems the models are not the slowest part. Taking the photo, uploading it and waiting for outside registers take longer.

## Which step decides the waiting time?

<figure class="ek-chart" markdown>
![Timeline of one check. Upload, reading the document, the official register and the decision follow each other and take 3.9 seconds. Forgery checks, liveness, face match and watchlists run at the same time](../assets/images/waiting-time-light.svg#only-light)
![Timeline of one check. Upload, reading the document, the official register and the decision follow each other and take 3.9 seconds. Forgery checks, liveness, face match and watchlists run at the same time](../assets/images/waiting-time-dark.svg#only-dark)
<figcaption>Example with invented times. Each step starts as soon as the steps it depends on are finished.</figcaption>
</figure>

In this example a liveness model that is twice as fast changes **nothing**. A faster register or a smaller upload does. Draw this picture with your own times before you optimize.

## Where time gets lost

| Step | Typical cause | Remedy |
|------|---------------|--------|
| **Capture** | Several tries | [Better guidance](../03-document-verification/document-capture-quality.md). Saves the most time of all |
| **Upload** | Photos larger than necessary, one after another | Send while the next step is being taken, suitable size |
| **Waiting in line** | Too few workers at peak | [Capacity](gpu-infrastructure.md), limits per customer |
| **Preparation** | Decoding and resizing on one processor core | Faster libraries, decode once and reuse |
| **Models** | Loaded too late, single requests | Warm up, [batches, 16 or 8 bit](../08-ai-ml-techniques/model-optimization-quantization.md) |
| **Registers** | Slow or down | Time limit, second source, continue later |
| **Between services** | Photo is copied again and again | Pass a reference, keep services close together |

## Rules

1. **Measure from the customer's side,** by phone type and network, not only on the server.
2. **Look at the slowest 5%.** The average hides them.
3. **Start early.** While the customer takes the selfie, the ID can already be read.
4. **Parallel where possible.** Only wait for what you really need.
5. **Time limit for everything outside,** and a decision about what happens afterwards.
6. **Never save time by skipping a check.**

## When it takes longer

People accept waiting when they know why. Show progress. If a result needs more than about ten seconds, let the customer go and send a message.

!!! success "Key takeaways"
    - Find the chain of steps that decides the waiting time.
    - Fewer tries and faster uploads beat faster models.
    - Measure the slowest customers.

<div class="ek-next" markdown>
[Optimization and quantization](../08-ai-ml-techniques/model-optimization-quantization.md)
[GPU sizing](gpu-infrastructure.md)
[Load testing](load-testing-ekyc.md)
[Conversion](../05-onboarding-workflow/conversion-optimization.md)
</div>
