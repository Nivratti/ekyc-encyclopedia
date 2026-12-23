---
description: "A faster model answers sooner, costs less and runs on cheaper phones. Most of the gain comes without changing the network at all."
---

# Optimization and quantization

A faster model answers sooner, costs less and runs on cheaper phones. Most of the gain comes without changing the network at all. The rule for eKYC: a faster model must make the **same decisions**.

## In this order

| Step | Typical effect | Risk |
|------|----------------|------|
| **1. Measure** | Shows whether the model is the problem at all. Often it is decoding or resizing | None |
| **2. Better runtime** (ONNX Runtime, TensorRT, OpenVINO) | Clearly faster | Very low |
| **3. 16-bit numbers** on graphics cards | Up to twice as fast, half the memory | Low |
| **4. Small batches** | More images per second, slightly longer wait | None |
| **5. 8-bit numbers** (INT8) | A quarter of the size, often two to four times faster on processors | Must be tested |
| **6. Smaller network** by [distillation](knowledge-distillation.md) or pruning | Depends | New model, new test |

INT8 is not always faster. It depends on the processor, the runtime and the layers. Old processors without suitable instructions can even get slower.

## Quantizing with ONNX Runtime

Quantization maps numbers to 256 steps. **Calibration** images tell the tool which range is needed, so use a few hundred typical photos with your real preprocessing.

```python
import numpy as np
import onnxruntime as ort
from onnxruntime.quantization import (
    CalibrationDataReader, QuantFormat, QuantType, quantize_static)

def load(model):
    session = ort.InferenceSession(model, providers=["CPUExecutionProvider"])
    return session, session.get_inputs()[0].name

class Samples(CalibrationDataReader):
    """Feeds typical, already preprocessed images to the calibration."""

    def __init__(self, images, input_name):
        self.batches = iter({input_name: image[None]} for image in images)

    def get_next(self):
        return next(self.batches, None)

def quantize(model, output, images):
    _, name = load(model)
    quantize_static(
        model, output, Samples(images, name), quant_format=QuantFormat.QDQ,
        activation_type=QuantType.QUInt8, weight_type=QuantType.QInt8,
        per_channel=True)

def similarity(model_a, model_b, images):
    """Cosine similarity of both models' embeddings, one value per image."""
    (first, name), (second, _) = load(model_a), load(model_b)
    values = []
    for image in images:
        a, b = (s.run(None, {name: image[None]})[0].ravel() for s in (first, second))
        values.append(float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b))))
    return np.array(values)
```

For face embeddings, the similarity between the original and the smaller model should stay above about 0.99 for almost all images. Look at the **worst** ones, not only at the mean.

## Testing the result

1. Compare **decisions** on your test set, not only accuracy: how many cases change sides?
2. Report FMR and FNMR, or APCER and BPCER, with the old threshold, then set a new one if needed.
3. Look at dark photos, small faces and rare attacks. Rounding hurts there first.
4. If one part of the network suffers, leave it in full precision. The first and last layers are typical candidates.
5. Do not mix embeddings from different versions in one database without a test.

## Tools

| Target | Tool |
|--------|------|
| Any processor, first choice | ONNX Runtime |
| NVIDIA cards | TensorRT |
| Intel processors | OpenVINO |
| iPhone | Core ML |
| Android | LiteRT, NCNN, MNN |

!!! success "Key takeaways"
    - Measure first, change the runtime second, touch the model last.
    - INT8 saves the most, and needs real calibration images.
    - Count changed decisions, and look at the worst cases.

<div class="ek-next" markdown>
[Edge deployment](edge-ai-deployment.md)
[Model serving](model-serving-architecture.md)
[Performance](../09-infrastructure/performance-optimization.md)
[Knowledge distillation](knowledge-distillation.md)
</div>
