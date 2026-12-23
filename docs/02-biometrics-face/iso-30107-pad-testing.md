---
description: "ISO/IEC 30107-3 describes how to test presentation attack detection and how to report the result. Laboratories such as iBeta work with it."
---

# ISO/IEC 30107 - how PAD is tested

**ISO/IEC 30107-3** describes how to test presentation attack detection and how to report the result. Laboratories such as [iBeta](ibeta-certification.md) work with it. This page explains the method. What it means for contracts is on the [overview page](../07-regulations-standards/iso-30107-overview.md).

## The vocabulary

| Term | Meaning |
|------|---------|
| **Bona fide presentation** | A genuine person uses the system normally |
| **Attack presentation** | Somebody shows a fake |
| **Attack instrument (PAI)** | The object used, for example one printed photo |
| **PAI species** | A group of instruments made the same way, for example "laser print on matte paper" |
| **Attack potential** | Time, knowledge, equipment and money that the attack needs |

## The error rates

| Rate | Question |
|------|----------|
| **APCER** | What share of attacks of **one species** is taken for genuine? |
| **BPCER** | What share of genuine people is taken for an attack? |
| **IAPAR** | What share of attacks passes the **whole** system, liveness and face match together? |
| **Non-response rates** (APNRR, BPNRR) | How often does the system give no answer at all? |

```
APCER of a species = accepted attacks of this species / all attacks of this species
reported APCER     = the highest value among the species with the same attack potential
```

The highest value is reported because an attacker chooses the best method, not an average one. The page on [error rates](biometric-performance-metrics.md) has a worked example.

## How a test runs

<ol class="ek-flow ek-flow--numbered">
<li><strong>Define</strong>Exact product version, settings, phones and what the attacker knows.</li>
<li><strong>Produce</strong>Several species, several instruments of each, from different people.</li>
<li><strong>Attack</strong>Repeated tries, with changes in angle, distance and light.</li>
<li><strong>Genuine use</strong>Real people under the same conditions.</li>
<li><strong>Report</strong>Every rate, for every species, with the number of tests.</li>
</ol>

## What the standard leaves open

- It has **no pass mark**. The laboratory or the buyer sets the limit.
- It has **no levels**.
- It does not prescribe a minimum number of people. It asks that the numbers are reported, so that you can judge them.
- It does not cover **injected video**. That is the subject of CEN/TS 18099, and ISO/IEC 25456 is still a draft.

## Reading a report

1. Are product and version the ones you buy?
2. Which species, and are screens and masks among them?
3. How many attacks per species? With 0 successes in 150 tries, the true rate can still be up to 2%.
4. How high is the BPCER? A system that rejects everybody also has an APCER of 0%.
5. Was the full app tested on a phone, or only a model on image files?
6. How old is the report? Attacks move on every year.

!!! success "Key takeaways"
    - Species by species, and the worst one counts.
    - Read APCER and BPCER together.
    - The standard is a method. Levels and limits come from others.

<div class="ek-next" markdown>
[iBeta PAD testing](ibeta-certification.md)
[Error rates explained](biometric-performance-metrics.md)
[Attack types](presentation-attack-types.md)
[Injection attacks](injection-attack.md)
</div>
