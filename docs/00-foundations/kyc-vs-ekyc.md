---
description: "Paper KYC and eKYC have the same legal goal. The difference is the evidence: paper KYC relies on a person looking at a document, eKYC relies on software, official data and biometrics, with people handling the difficult cases."
---

# KYC vs eKYC

Paper KYC and eKYC have the same legal goal. The difference is the evidence: paper KYC relies on a person looking at a document, eKYC relies on software, official data and biometrics, with people handling the difficult cases.

## Side by side

| | Paper KYC | eKYC |
|---|-----------|------|
| **Where** | Branch or home visit | Anywhere with a phone or computer |
| **Time** | Often days | Often minutes, longer if reviewed |
| **Document check** | Visual check by staff | Text, codes, chip and forgery checks |
| **Is it the right person?** | Staff compare face and photo | Face match and liveness detection |
| **Data entry** | Typed by hand | Read automatically, then confirmed |
| **Record** | Paper files and scans | Images, scores and timestamps |
| **Consistency** | Depends on the person and the day | Same rules every time |
| **Main weakness** | Slow, costly, tired eyes | Digital attacks, excluded customers |
| **Scales by** | Hiring people | Adding servers |

## Where in-person checks still win

- **Complex customers:** trusts, large companies and private banking need conversation and judgment.
- **People without a smartphone, a usable ID or good vision:** they need help from a person.
- **Doubtful cases:** a specialist holding the original document sees more than a photo shows.
- **Local law:** some products or countries still ask for a face-to-face or video step.

## Most programs are hybrid

```mermaid
graph TD
    A["Customer applies online"] --> B{"Automated checks"}
    B -->|Clear pass| C["Account opened"]
    B -->|Unclear| D["Reviewer looks at the case"]
    B -->|Clear fraud signal| E["Stop and investigate"]
    D -->|Resolved| C
    D -->|Still unclear| F["Video call or branch visit"]
    F --> C
    F --> E
    style C fill:#10b98126,stroke:#10b981
    style E fill:#f43f5e26,stroke:#f43f5e
    style D fill:#f59e0b26,stroke:#f59e0b
    style F fill:#f59e0b26,stroke:#f59e0b
```

## Comparing the cost

The cost of eKYC depends mostly on how many cases a person still has to look at:

```
cost per customer = technology cost + (review rate × cost of one review)
```

A worked example with **made-up inputs**: technology costs 1.00 per check, one manual review costs 5.00.

| Review rate | Cost per customer |
|-------------|-------------------|
| 5% | 1.00 + 0.05 × 5.00 = **1.25** |
| 20% | 1.00 + 0.20 × 5.00 = **2.00** |
| 60% | 1.00 + 0.60 × 5.00 = **4.00** |

Use your own numbers, and add the cost of customers who give up. The page on [unit economics](../11-business-strategy/unit-economics.md) goes further.

## Moving from paper to digital

1. **Start with assisted checks.** Staff use the software and still make the decision.
2. **Compare.** Run old and new side by side and study every difference.
3. **Automate the clear cases** for low-risk customers and products.
4. **Extend** to more countries, documents and products.
5. **Keep a fallback.** Never switch off the human path completely.

!!! success "Key takeaways"
    - The legal goal is the same. The evidence and the failure modes differ.
    - eKYC is faster and more consistent, but it opens the door to digital attacks.
    - The review rate drives the cost, so measure it from the first day.
    - A hybrid design with a human fallback serves the most customers.

<div class="ek-next" markdown>
[What is eKYC](what-is-ekyc.md)
[Manual to automated KYC](../10-case-studies/manual-to-automated.md)
[Manual review](../05-onboarding-workflow/manual-review-workflow.md)
[Return on investment](../11-business-strategy/roi-ekyc-implementation.md)
</div>
