---
description: "iBeta is an accredited laboratory in the USA that tests liveness detection against ISO/IEC 30107-3."
---

# iBeta PAD testing

**iBeta** is an accredited laboratory in the USA that tests liveness detection against **ISO/IEC 30107-3**. A confirmation letter from iBeta has become the most common proof that banks ask for. This page explains what the three levels mean and what they do not prove.

## The three levels

The levels belong to iBeta, not to ISO.

| | Level 1 | Level 2 | Level 3 |
|---|---------|---------|---------|
| **Attacker** | No special knowledge | Has tested such systems before | Expert with research time |
| **Time per attack type** | 8 hours | 2 to 4 days | 7 days |
| **Cost of an instrument** | Up to $30 | Up to $300 | Not limited in the same way |
| **Typical fakes** | Prints, photos and videos on screens, paper masks | 3D-printed, resin and latex masks | Hyper-realistic masks |
| **Attacks that may succeed** | 0% | Up to 1% | Up to 5% |
| **Genuine users rejected** | Up to 15% | Up to 15% | Up to 10% |

A level 1 test uses about 150 attacks and 50 genuine tries for each type of attack.

## How it runs

<ol class="ek-flow ek-flow--numbered">
<li><strong>Agree</strong>Product, version, phones, one-time or repeated tries.</li>
<li><strong>Prepare</strong>iBeta produces the fakes. The vendor delivers the final app.</li>
<li><strong>Test</strong>Attacks and genuine use on real devices.</li>
<li><strong>Letter</strong>A letter confirms the result. The full report goes to the vendor.</li>
</ol>

## "Certified" or "conformant"?

People say "iBeta certified". iBeta itself speaks of **conformance** with the standard and points out that its letter is not a certification of the product. In a contract or a tender, write: *tested by iBeta in conformance with ISO/IEC 30107-3, level 2, on [date], for version [x]*.

## What the letter does not cover

| Not covered | What to use instead |
|-------------|---------------------|
| Video injected through a virtual camera or a modified app | A test against **CEN/TS 18099**, which iBeta has offered since June 2026 |
| Deepfakes sent as injected video | The same |
| Face matching accuracy | [NIST FRTE](nist-frvt.md) or your own test |
| Fairness between groups | [Your own test by group](biometric-fairness-bias.md) |
| A newer version of the product | A new test, or an explanation of the changes |
| Your customers' phones and light | A pilot |

## Checking a claim

1. Ask for the letter itself, not for a logo.
2. Compare product name, version, platform (iOS, Android, web) and date.
3. A vendor may use a tested engine from another company. Then ask how it is integrated.
4. Zero successful attacks in 150 tries means "below about 2%", not "impossible".

## Preparing for a test

- Attack your product yourself first, with everything on the list of the level.
- Freeze the version. A last-minute change invalidates your own results.
- Check the rejection of genuine users as well, on every phone in the test.
- Record scores and images during your own tests, so that you can see why a fake passed.

!!! success "Key takeaways"
    - Level 1 covers cheap fakes, level 2 good masks, level 3 expert work.
    - The levels are iBeta's. ISO defines the method only.
    - A letter covers one version, one platform and presentation attacks only.
    - Ask for an additional injection test.

<p class="ek-sources" markdown="span">**Source:** [iBeta](https://www.ibeta.com/), description of the PAD test levels, read in December 2026.</p>

<div class="ek-next" markdown>
[PAD testing in detail](iso-30107-pad-testing.md)
[Injection attacks](injection-attack.md)
[Attack types](presentation-attack-types.md)
[Vendor landscape](../00-foundations/ekyc-vendor-landscape.md)
</div>
