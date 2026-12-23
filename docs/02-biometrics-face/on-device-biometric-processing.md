---
description: "Modern phones can run face detection, quality checks and even matching themselves. That gives instant feedback and saves bandwidth."
---

# On-device processing

Modern phones can run face detection, quality checks and even matching themselves. That gives instant feedback and saves bandwidth. The rule for eKYC is simple: **the phone guides, the server decides**, because an attacker controls the phone.

## Who does what

| Task | Phone | Server |
|------|-------|--------|
| Find the face, guide the user | Yes | |
| Check blur, light, size | Yes | Again, with the same rules |
| First liveness impression | For guidance | **Decision** |
| Face match with the ID photo | | **Decision** |
| Injection checks | Collects signals | **Evaluates them** |

```mermaid
graph LR
    A["Camera"] --> B["Phone: detect,<br/>check quality,<br/>guide"]
    B -->|"not good yet"| A
    B -->|"good, signed"| C["Server: liveness,<br/>integrity, match,<br/>decision"]
    style C fill:#6366f126,stroke:#6366f1
```

## Tools

| Tool | Platforms | Note |
|------|-----------|------|
| **Core ML** | iOS | Uses the Neural Engine |
| **LiteRT** (formerly TensorFlow Lite) | Android, iOS | Runs on processor, graphics chip or accelerator |
| **ONNX Runtime** | Android, iOS, web | One model format for all |
| **ExecuTorch** | Android, iOS | Successor of PyTorch Mobile |
| **NCNN, MNN** | Android, iOS and others | Small and fast C++ libraries |
| **MediaPipe** | Android, iOS, web | Ready-made face detection and landmarks |

Android's old interface NNAPI is deprecated. Use the accelerator support of your runtime instead.

## Making it fit

1. Choose a small network. For guidance, a face detector of 1 to 3 MB is enough.
2. Convert the weights to 8-bit or 16-bit numbers. See [optimization and quantization](../08-ai-ml-techniques/model-optimization-quantization.md).
3. Measure on a **cheap, three-year-old phone**, warm, after a minute of use.
4. Keep 15 to 30 checks per second for the preview. More only drains the battery.
5. Download models after installation, or keep the SDK small. Every megabyte costs installations in regions with slow networks.

## When matching on the device makes sense

For a **returning** customer, the phone can compare the face with a template that never leaves the device, or use Face ID or fingerprint. This is good privacy. For the **first** identity check it is not enough, because the server has to trust the result.

Models inside an app can be extracted. Do not ship your best liveness model to every attacker's phone.

!!! success "Key takeaways"
    - Feedback on the phone, decision on the server.
    - Test on cheap phones, not on your own.
    - Everything the phone reports can be faked, so verify it.

<div class="ek-next" markdown>
[SDK architecture](../05-onboarding-workflow/ekyc-sdk-architecture.md)
[Edge deployment](../08-ai-ml-techniques/edge-ai-deployment.md)
[Injection attacks](injection-attack.md)
[Optimization and quantization](../08-ai-ml-techniques/model-optimization-quantization.md)
</div>
