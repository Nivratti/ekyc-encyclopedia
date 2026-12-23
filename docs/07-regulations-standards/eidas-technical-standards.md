---
description: "The EU law eIDAS defines electronic identification and trust services such as signatures. Technical standards describe how to meet it."
---

# eIDAS standards

The EU law **eIDAS** defines electronic identification and trust services such as signatures. Technical standards describe how to meet it. For eKYC the most important one is **ETSI TS 119 461**, which covers identity proofing.

## Which standard covers what

| Standard | Topic |
|----------|-------|
| **ETSI TS 119 461** | Identity proofing of people and companies, remote and on site |
| **ETSI EN 319 401** | General requirements for all trust service providers |
| **ETSI EN 319 411-1 and -2** | Issuing certificates, normal and qualified |
| **ETSI EN 319 421** | Time stamps |
| **Implementing Regulation (EU) 2015/1502** | Assurance levels low, substantial and high for electronic identification |
| **ISO/IEC 18013-5** | Mobile driving licence, also used as a format in the EU wallet |
| **CEN/TS 18099** | Testing the detection of injection attacks |

## ETSI TS 119 461 in short

Version 2.1.1 from 2025 defines two levels of identity proofing:

| Level | Meaning |
|-------|---------|
| **Baseline** | Enough for many trust services |
| **Extended** | Higher requirements, designed for qualified services under the revised eIDAS law |

It describes building blocks that you combine into one process:

<ol class="ek-flow ek-flow--numbered">
<li><strong>Evidence</strong>ID document, chip, e-ID, trusted register.</li>
<li><strong>Validate</strong>Is the evidence genuine and valid?</li>
<li><strong>Bind</strong>Does it belong to this person? Face match by software, a person or both.</li>
<li><strong>Record</strong>Keep the proof and issue the result.</li>
</ol>

For remote face checks the standard asks for laboratory tests of [liveness detection](iso-30107-overview.md) and of [injection detection](../02-biometrics-face/injection-attack.md). The injection test against CEN/TS 18099 is due before the end of 2026 and has to be repeated every second year.

!!! warning "Do not mix up the levels"
    *Baseline* and *Extended* describe identity proofing in ETSI TS 119 461. *Low, substantial* and *high* describe an e-ID scheme under eIDAS. A document and selfie check does not become "substantial" on its own. The whole scheme has to be assessed.

!!! success "Key takeaways"
    - ETSI TS 119 461 is the reference for remote identity proofing in Europe.
    - It has two levels, Baseline and Extended.
    - Liveness and injection detection both need test reports.

<p class="ek-sources" markdown="span">**Sources:** [ETSI](https://www.etsi.org/standards) (TS 119 461 v2.1.1), [Regulation (EU) 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj).</p>

<div class="ek-next" markdown>
[EU - eIDAS and EUDI Wallet](../04-digital-identity/eidas-eu-digital-identity.md)
[Assurance levels](../04-digital-identity/identity-assurance-levels.md)
[Injection attacks](../02-biometrics-face/injection-attack.md)
[NIST SP 800-63](nist-sp-800-63.md)
</div>
