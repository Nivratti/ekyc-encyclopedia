---
description: "Public datasets make research comparable and give a first idea of how a model behaves."
---

# Liveness datasets

Public datasets make research comparable and give a first idea of how a model behaves. They are not enough for a product: most are for research only, and the attacks are older than your customers' phones.

## Overview

| Dataset | Year | Size | Attacks | Special |
|---------|------|------|---------|---------|
| **CASIA-FASD** | 2012 | 600 videos, 50 people | Bent photo, cut photo, video | Three image qualities |
| **Replay-Attack** (Idiap) | 2012 | 1,300 videos, 50 people | Print, phone, tablet | Fixed laptop camera |
| **MSU-MFSD** | 2015 | 280 videos, 35 people | Print, phone, tablet | Laptop and phone camera |
| **OULU-NPU** | 2017 | 4,950 videos, 55 people | Print, screen | Six phones, four test protocols |
| **SiW** | 2018 | 4,478 videos, 165 people | Print, screen | Different poses and expressions |
| **SiW-M** | 2019 | About 1,630 videos, 493 people | 13 types with masks and make-up | Tests unknown attacks |
| **CASIA-SURF** | 2019 | 21,000 videos, 1,000 people | Print, cut-outs | Color, depth, infrared |
| **WMCA** | 2019 | 1,679 videos, 72 people | Print, screen, masks | Color, depth, infrared, heat |
| **CelebA-Spoof** | 2020 | 625,537 images, 10,177 people | Print, screen, paper masks | Many extra labels |
| **CeFA** | 2020 | 23,538 videos, 1,607 people | Print, screen, masks | Three ethnic groups, three sensors |
| **HiFiMask** | 2021 | 54,600 videos, 75 people | 3D masks | Seven cameras |
| **WFAS** | 2023 | 1.38 million images, about 470,000 people | 17 types | Collected from the internet |

## Which one for what?

| Goal | Use |
|------|-----|
| Compare with published methods | OULU-NPU, CASIA-FASD, Replay-Attack, MSU-MFSD |
| Large and varied training | CelebA-Spoof, WFAS |
| Masks | HiFiMask, WMCA, SiW-M |
| Differences between groups | CeFA |
| Several sensors | WMCA, CASIA-SURF |

## Before you use one

- **License.** "Available for download" is not permission for a product. Read the agreement and keep a copy.
- **Consent.** Were the people asked, and for which purpose? This matters under GDPR and similar laws.
- **Leaks between sets.** The same person or the same recording must not be in training and test.
- **Double images.** Video frames are almost identical. A million frames can be only a few thousand real situations.
- **Labels.** Check samples by hand. Some sets contain wrong labels.

## Building your own

| Vary | Examples |
|------|----------|
| Phones for capture | Cheap and expensive, old and new, front camera |
| Attack devices | Several phones, tablets, laptops, monitors |
| Paper and printers | Glossy, matte, laser, ink, large and small |
| Places and light | Office, street, window behind the person, night |
| People | Age, skin tone, beard, glasses, head covering |

Record genuine videos with the **same** phones in the **same** places. Write down device, place, attack type and person for every file, so that you can split the data properly later.

!!! success "Key takeaways"
    - Public sets are for comparison and research, not for shipping a product.
    - Variety beats volume.
    - Split by person, device and place, never by frame.

<div class="ek-next" markdown>
[Domain generalization](domain-generalization-liveness.md)
[Synthetic data](../08-ai-ml-techniques/synthetic-data-generation.md)
[Evaluation method](../08-ai-ml-techniques/evaluation-methodology.md)
[Attack types](presentation-attack-types.md)
</div>
