---
description: "Model serving turns a file with weights into a service that answers requests reliably. For many eKYC systems a simple setup is enough."
---

# Model serving

**Model serving** turns a file with weights into a service that answers requests reliably. For many eKYC systems a simple setup is enough. Special servers pay off when several models share graphics cards.

## Three sizes

| Setup | Fits | Example |
|-------|------|---------|
| **Inside the application** | Small models, moderate load | A FastAPI service that loads ONNX Runtime |
| **Own model service** | Several applications use the same model | One container per model, simple HTTP or gRPC interface |
| **Inference server** | Many models, graphics cards, high load | NVIDIA Triton, Ray Serve, BentoML, KServe |

TorchServe, once a common choice, is no longer maintained. Plan a move if you still use it.

## A typical pipeline

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Decode</strong>Open the file and check its size.</li>
<li><strong>Prepare</strong>Resize, crop, scale the values.</li>
<li><strong>Batch</strong>Collect a few requests.</li>
<li><strong>Run</strong>The model itself.</li>
<li><strong>Interpret</strong>Threshold and reason codes.</li>
<li><strong>Answer</strong>With the model version.</li>
</ol>

Decoding and resizing often take longer than the model. Measure each step.

## Batching

A graphics card handles eight images almost as fast as one. **Dynamic batching** waits a few milliseconds and puts requests together. Set two limits: the largest batch and the longest wait, for example 8 images or 10 milliseconds. At night, when only single requests arrive, the wait only costs time, so keep it short.

## Details that prevent trouble

- **Warm up** before the service reports "ready". The first run is always slow.
- **Fixed number of workers.** Too many parallel runs on one card slow each other down and exhaust memory.
- **Refuse early.** When the queue is full, answer "try later" at once, instead of letting everybody wait.
- **Check inputs:** file type, number of pixels, corrupted files. A tiny file can unpack to a huge image.
- **Return the model version** with every result.
- **Two versions side by side** for silent tests and quick returns.
- **Health check with a real image,** not only "process is running".

!!! success "Key takeaways"
    - Start simple, and grow when load demands it.
    - Look at the whole pipeline, not only at the model.
    - Limits for batch, wait and queue keep the service stable.

<div class="ek-next" markdown>
[Optimization and quantization](model-optimization-quantization.md)
[GPU sizing](../09-infrastructure/gpu-infrastructure.md)
[MLOps](mlops-ekyc.md)
[Load testing](../09-infrastructure/load-testing-ekyc.md)
</div>
