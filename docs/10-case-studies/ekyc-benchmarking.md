---
description: "Every vendor claims more than 99%. These numbers come from different photos, countries and definitions, so they cannot be compared."
---

# Benchmarking vendors

Every vendor claims more than 99%. These numbers come from different photos, countries and definitions, so they cannot be compared. A fair test uses **your** documents, **your** phones and the same cases for everybody.

## The test in six steps

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Must-haves</strong>Countries, law, data location, security. Who fails here is out.</li>
<li><strong>Test set</strong>Genuine people, bad photos, fakes. Nobody outside sees it.</li>
<li><strong>Same cases</strong>All vendors get exactly the same.</li>
<li><strong>Live attacks</strong>Liveness is tested with real cameras.</li>
<li><strong>Compare</strong>At the same security level.</li>
<li><strong>Pilot</strong>The best one or two with real customers.</li>
</ol>

## How many samples?

For **attacks**: if none of them passes, the true rate can still be as high as the chart shows. A simple rule: 3 divided by the number of tests.

<figure class="ek-chart" markdown>
![After 50, 150, 300, 1,000 and 3,000 tests without an error, the true error rate can still be up to 5.8, 2.0, 1.0, 0.3 and 0.1 percent](../assets/images/zero-errors-light.svg#only-light)
![After 50, 150, 300, 1,000 and 3,000 tests without an error, the true error rate can still be up to 5.8, 2.0, 1.0, 0.3 and 0.1 percent](../assets/images/zero-errors-dark.svg#only-dark)
<figcaption>Twenty fake photos that are all detected prove almost nothing.</figcaption>
</figure>

For **genuine people**: a measured rejection rate of 3% really means:

| People tested | True rate, with 95% confidence |
|---------------|--------------------------------|
| 300 | 1.6% to 5.6% |
| 1,000 | 2.1% to 4.3% |
| 3,000 | 2.4% to 3.7% |

## Comparing two vendors

Because both see the same people, look only at the cases where they **differ**. Example: of 1,000 genuine customers, A wrongly rejects 10 that B accepts, and B wrongly rejects 25 that A accepts. That is a real difference (chance alone would produce it in fewer than 2 of 100 tests). With 14 against 21 it would be only noise.

Then set all vendors to the **same false acceptance rate** before you compare rejections. A vendor that simply lets more people pass looks better otherwise.

## What must be in the test set

- Your ten most frequent documents, new and old versions
- Cheap and old phones, dark rooms, slow networks
- Older people, different skin tones, glasses, head coverings
- Self-made fakes: printed copies, screens, changed text, exchanged photos
- Attacks on the camera: virtual camera, recorded and swapped video
- Cases that should end as **unclear**, to see whether the vendor admits it

Use test people who agreed in writing. For customer photos you need a legal basis.

## Count everything

| Often forgotten | Why it matters |
|-----------------|----------------|
| People who give up or cannot take a photo | A strict camera check hides them from the statistics |
| Number of tries | Three tries can triple the chance of an attacker |
| Cases sent to manual review | The vendor's "99%" may apply only to the rest |
| Time on the customer's phone | Not only server time |
| Reaction to a bug report during the test | It will not get faster after signing |

Finally compare the **cost per approved genuine customer,** including reviews and expected fraud. The cheapest price per check often loses.

!!! success "Key takeaways"
    - Same cases, same security level, your own data.
    - 300 attacks without success show at most 1%, 1,000 show 0.3%.
    - Count drop-outs, tries and reviews, not only decisions.

<div class="ek-next" markdown>
[Error rates explained](../02-biometrics-face/biometric-performance-metrics.md)
[Evaluation method](../08-ai-ml-techniques/evaluation-methodology.md)
[Vendor landscape](../00-foundations/ekyc-vendor-landscape.md)
[iBeta levels](../02-biometrics-face/ibeta-certification.md)
</div>
