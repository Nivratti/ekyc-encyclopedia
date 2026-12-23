---
description: "Edge deployment runs models on the customer's phone or in the browser. It gives instant feedback, and photos that are not good enough never leave the device."
---

# Edge deployment

**Edge deployment** runs models on the customer's phone or in the browser. It gives instant feedback, and photos that are not good enough never leave the device. Decisions about security [stay on the server](../02-biometrics-face/on-device-biometric-processing.md).

## Ways to the device

| Target | Format | Path from PyTorch |
|--------|--------|-------------------|
| **iPhone** | Core ML package (`.mlpackage`) | `coremltools` converts the exported PyTorch model **directly** |
| **Android** | LiteRT (`.tflite`) | Converter for PyTorch, or by way of TensorFlow |
| **Both, one format** | ONNX | Export to ONNX, run with ONNX Runtime |
| **Both, PyTorch style** | ExecuTorch (`.pte`) | Export with ExecuTorch |
| **Browser** | ONNX or LiteRT | ONNX Runtime Web or MediaPipe, on WebAssembly or WebGPU |

Two older recipes no longer work well: Core ML tools have dropped the conversion **from ONNX**, and Android's NNAPI is deprecated.

## Checklist for one model

1. Export with a **fixed input size**.
2. Compare the output with the original on 100 images. Differences should be tiny.
3. Reduce to 16 or 8 bits, and compare again.
4. Measure on **real** phones: cheap, old, warm, with other apps open.
5. Look at size, memory, start time and battery as well.
6. Test the fallback to the processor when the accelerator does not support a layer.

## Budget for a live preview

At 20 images per second there are 50 milliseconds per image, for everything: camera, detection, quality checks and drawing. Do not run every model on every image. Detect the face each time, check sharpness every third time, and run the heavier model only when the picture looks good.

## Protecting models

Everything in an app can be copied. Encryption makes it harder, not impossible. Therefore:

- Do not put your best liveness or forgery model on the device.
- Use different models on device and server.
- Load models from your server, so that you can replace them without an app update, and check their signature.

!!! success "Key takeaways"
    - Convert, compare, reduce, compare, measure on cheap phones.
    - Guide on the device, decide on the server.
    - Assume that every shipped model is public.

<div class="ek-next" markdown>
[On-device processing](../02-biometrics-face/on-device-biometric-processing.md)
[Optimization and quantization](model-optimization-quantization.md)
[SDK architecture](../05-onboarding-workflow/ekyc-sdk-architecture.md)
</div>
