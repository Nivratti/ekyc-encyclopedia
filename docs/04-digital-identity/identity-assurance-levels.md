---
description: "An assurance level says how sure you can be that a claimed identity is true. A newsletter needs almost nothing, a tax office a lot."
---

# Assurance levels

An **assurance level** says how sure you can be that a claimed identity is true. A newsletter needs almost nothing, a tax office a lot. Levels help two parties to speak the same language: "we need substantial".

## The two best-known systems

| NIST SP 800-63-4 (USA) | What it takes |
|------------------------|---------------|
| **IAL1** | Basic identity data, checked against reliable sources |
| **IAL2** | More and stronger evidence, and proof that it belongs to this person. Possible remotely |
| **IAL3** | On site with a trained agent, including a biometric sample |

| eIDAS (EU) | What it takes |
|------------|---------------|
| **Low** | Some confidence. Reduces the risk of misuse |
| **Substantial** | Verified evidence and at least two authentication factors |
| **High** | Strong proof of identity, protection against skilled attackers. Required for the EUDI Wallet |

!!! warning "Older tables describe IAL1 as 'no check'"
    That was revision 3. Since July 2025 IAL1 requires real proofing.

## Levels cannot be compared one to one

It is tempting to write "IAL2 = substantial = document and selfie". This is wrong for three reasons:

1. **NIST separates** identity proofing (IAL) from login strength (AAL). eIDAS puts both into one level.
2. **A level belongs to a whole scheme,** with issuing, revocation, organization and audits. A single check has no eIDAS level.
3. **Evidence matters.** A selfie check with a chip is far stronger than one with a photo of a paper card, although the steps look the same.

Ask for the requirement behind the level and check it line by line.

## Choosing a level by risk

```mermaid
graph TD
    A["What happens if the<br/>identity is wrong?"] --> B["Little: annoyance"]
    A --> C["Serious: money lost,<br/>law broken"]
    A --> D["Severe: safety,<br/>large sums, state secrets"]
    B --> E["Basic data check"]
    C --> F["Strong evidence, face match,<br/>liveness, second source"]
    D --> G["Chip or e-ID at the highest level,<br/>or a personal visit"]
    style E fill:#10b98126,stroke:#10b981
    style F fill:#f59e0b26,stroke:#f59e0b
    style G fill:#f43f5e26,stroke:#f43f5e
```

Banks follow anti-money laundering law first. It uses its own words, such as simplified and enhanced due diligence, and does not simply point to NIST levels. The new EU rules are an exception: they accept e-IDs at level substantial or high.

!!! success "Key takeaways"
    - A level describes confidence, not a technology.
    - NIST and eIDAS levels are related but not equal.
    - Start from the damage of a wrong identity, then choose the evidence.

<div class="ek-next" markdown>
[NIST SP 800-63](../07-regulations-standards/nist-sp-800-63.md)
[eIDAS standards](../07-regulations-standards/eidas-technical-standards.md)
[Customer due diligence](../01-identity-verification/cdd-customer-due-diligence.md)
</div>
