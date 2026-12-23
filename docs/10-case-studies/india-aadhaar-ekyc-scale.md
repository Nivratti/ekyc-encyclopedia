---
description: "In 2008 only a small part of India's adults had a bank account, and many had no document that a bank would accept. Aadhaar changed that."
---

# India: Aadhaar at scale

In 2008 only a small part of India's adults had a bank account, and many had no document that a bank would accept. Aadhaar changed that. It is the largest identity system in the world, and its successes and mistakes are useful for every eKYC project.

<ul class="ek-stats">
<li><strong>134 crore</strong>living holders, March 2026 (1.34 billion)</li>
<li><strong>231 crore</strong>authentications in November 2025</li>
<li><strong>47 crore</strong>e-KYC transactions in November 2025</li>
<li><strong>89%</strong>of adults with an account in 2024, after 35% in 2011</li>
</ul>

The rise in accounts has several causes: Aadhaar, the state program for free basic accounts (Jan Dhan) and mobile payments.

## The path

<ol class="ek-timeline">
<li><b>2010</b><span>First Aadhaar number issued.</span></li>
<li><b>2013</b><span><strong>e-KYC starts.</strong> Name, address and photo directly from the source.</span></li>
<li><b>2018</b><span><strong>Supreme Court.</strong> Aadhaar is constitutional, but private companies may not demand it.</span></li>
<li><b>2019</b><span>New law: banks and others may offer it as a voluntary option.</span></li>
<li><b>2020</b><span>Video KYC allowed for banks.</span></li>
<li><b>2021</b><span>Face authentication with liveness, in addition to finger and iris.</span></li>
<li><b>2025</b><span>Further private entities can apply for access. New app and a digital credential that shares only selected facts.</span></li>
<li><b>2026</b><span>SDK for face authentication inside other apps.</span></li>
</ol>

## What worked

1. **One simple service.** "Is this the person with this number?" Everything else was built on top by others.
2. **Data from the source.** No typing, no photo of a card, no forged paper.
3. **Several ways to prove it.** Finger, iris, face, code by phone, offline QR code.
4. **Cheap for everybody.** Checks that cost a few rupees made small accounts possible.

## What went wrong, and the answer

| Problem | Answer |
|---------|--------|
| **Worn fingerprints** of manual workers and older people | Iris, face, code by phone, rules for exceptions |
| **Copied fingerprints** made of silicone or film | Devices with liveness detection became mandatory |
| **Photocopies of the card** as "proof" | Signed QR code, masked number, app with selective sharing |
| **Aadhaar demanded for everything** | Court ruling: voluntary for private services |
| **No phone linked** to the number | OTP does not work, so other ways must remain |
| **Concerns about surveillance** | Limits on storage and use, reference numbers instead of the real number |

## Lessons for other projects

- Plan the **exception** together with the normal case. At this size even a rare failure affects millions.
- Expect **attacks on the weakest device**, not on the central database.
- Never make a single method the only way.
- Let people see and control where their identity was used.

!!! success "Key takeaways"
    - A narrow, reliable service made the wide use possible.
    - Several methods are a necessity, not a luxury.
    - Trust came from limits as much as from technology.

<p class="ek-sources" markdown="span">**Sources:** [UIDAI](https://uidai.gov.in/) and Press Information Bureau (2025 and 2026), World Bank Global Findex 2025 for bank accounts.</p>

<div class="ek-next" markdown>
[India Stack](../04-digital-identity/india-stack.md)
[RBI KYC Directions](../07-regulations-standards/rbi-kyc-master-direction.md)
[Fingerprint](../02-biometrics-face/fingerprint-ekyc.md)
[Telecom](telecom-kyc.md)
</div>
