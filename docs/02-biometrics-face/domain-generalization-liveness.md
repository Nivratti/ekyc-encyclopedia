---
description: "A liveness model can be nearly perfect in the laboratory and poor in the field. The new phone, the new printer or the new room is a different domain."
---

# Domain generalization for liveness

A liveness model can be nearly perfect in the laboratory and poor in the field. The new phone, the new printer or the new room is a different **domain**. Domain generalization is the work of training a model that keeps its accuracy where it has never been.

## The test that shows it

Researchers use four classic datasets: **O**ULU-NPU, **C**ASIA-FASD, **I**diap Replay-Attack and **M**SU-MFSD. A model trains on three and is tested on the fourth. The result is the **HTER**, the average of both error rates in percent. Lower is better.

| Method | Test on M | Test on C | Test on I | Test on O | Average |
|--------|-----------|-----------|-----------|-----------|---------|
| **MADDG** (2019) | 17.7 | 24.5 | 22.2 | 28.0 | **23.1** |
| **SSDG** (2020) | 7.4 | 10.4 | 11.7 | 15.6 | **11.3** |
| **SSAN** (2022) | 6.7 | 10.0 | 8.9 | 13.7 | **9.8** |
| **Vision transformer** (2022) | 1.6 | 5.7 | 9.3 | 7.5 | **6.0** |
| **FLIP-MCL** (2023) | 5.0 | 0.5 | 4.3 | 2.3 | **3.0** |

The last two also used the large CelebA-Spoof dataset for training, so part of the gain comes from **more data**.

Within one dataset the same methods reach error rates close to zero. That is why a result on a single dataset says little.

!!! note "These datasets are old and small"
    They contain prints and screen replays from 2012 to 2017. A low number here does not prove safety against today's phones, masks or deepfakes.

## Main ideas

| Idea | In simple words |
|------|-----------------|
| **Domain-adversarial training** | Punish the network when its features reveal which camera was used |
| **Single-side alignment** (SSDG) | Real faces should look alike from every source. Fakes may differ, because they really are different |
| **Meta-learning** | Practice domain change during training: train on two sources, check on the third |
| **Style mixing** | Combine the content of one image with the look of another |
| **Large pretrained models** | Start from a network that has already seen millions of cameras |

## What helps most in practice

1. **Diverse data.** New phones, screens, papers, rooms and people beat every clever loss.
2. **The same devices for real and fake.** Otherwise the network learns the device.
3. **Realistic changes** during training: compression, blur, color shift, resizing.
4. **A hidden test set** with devices, places and attacks that never appear in training.
5. **A loop from production** back to training, with checked labels.

If you know the new domain in advance, a small number of examples from it often helps more than any generalization method.

!!! success "Key takeaways"
    - Always test across datasets and devices.
    - Better methods and more data cut the average error from 23% to 3% on the classic test.
    - The classic test is easier than reality. Build your own.

<p class="ek-sources" markdown="span">**Source:** Results from table 1 of the [FLIP paper](https://arxiv.org/abs/2309.16649), which lists all methods under the same protocol.</p>

<div class="ek-next" markdown>
[Datasets](liveness-datasets.md)
[Model architectures](liveness-model-architectures.md)
[Domain generalization in general](../08-ai-ml-techniques/domain-generalization.md)
[Data augmentation](../08-ai-ml-techniques/data-augmentation-ekyc.md)
</div>
