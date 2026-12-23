---
description: "Banks have the strictest rules, the oldest systems and the most to lose. A good project therefore does not start with a tool."
---

# Banking

Banks have the strictest rules, the oldest systems and the most to lose. A good project therefore does not start with a tool. It starts with the question which customers may use which path.

## One bank, several paths

An example for a savings account in India:

```mermaid
graph TD
    A["New customer"] --> B{"Uses Aadhaar with<br/>linked mobile?"}
    B -->|"yes"| C["Aadhaar e-KYC with OTP<br/>and PAN check"]
    C --> D["Account with limits"]
    D -->|"within one year"| E["Video KYC or branch"]
    B -->|"no"| E
    E --> F["Full account"]
    style D fill:#f59e0b26,stroke:#f59e0b
    style F fill:#10b98126,stroke:#10b981
```

In Europe the paths would be e-ID, chip, then video or branch. The idea is the same: offer the simplest strong path first, and always keep one that works for everybody.

## A rollout in four steps

| Step | What happens | Go on when |
|------|--------------|-----------|
| **1. Prepare** | Read the rules, choose products, define evidence, [test vendors](ekyc-benchmarking.md) | Compliance has signed the process |
| **2. Pilot** | One product, one region, **every** case also checked by a person | Differences are understood, errors are below the agreed limit |
| **3. Widen** | More products and channels, clear cases without a person | Quality stays stable for three months |
| **4. Improve** | Fewer tries, fewer reviews, new attacks | Never finished |

Large banks usually need a year or more. Most of the time goes into approvals, contracts and the connection to old systems, not into the check itself.

## Typical difficulties

- **The core banking system** accepts customers only in a nightly run. Then an account that is "open in minutes" cannot be used until tomorrow.
- **Old customer data.** Names are spelled differently in five systems. Clean it before the comparison.
- **Several owners.** Product wants speed, compliance wants proof, IT wants quiet. Name one person who decides.
- **Branches** need the same process as the app. Otherwise customers who fail online start again from zero.
- **Vendor contracts.** The bank stays responsible for outsourced checks and needs rights to audit and to leave.

## What to measure

Compare with your own starting point, not with promises from a brochure:

1. Share of customers who finish, by path and device
2. Median and slowest 5% of the time until the account can be **used**
3. Share decided without a person, and share of these decisions that a second look confirms
4. Fraud and accounts closed for suspicion within 90 days
5. Cost per approved customer

!!! success "Key takeaways"
    - Plan paths for customer groups, not one process for all.
    - Let people check every case during the pilot.
    - The connection to old systems takes longer than the eKYC itself.

<div class="ek-next" markdown>
[Manual to automated KYC](manual-to-automated.md)
[Video KYC](../01-identity-verification/vkyc-video-kyc.md)
[RBI KYC Directions](../07-regulations-standards/rbi-kyc-master-direction.md)
[Selling to banks](../11-business-strategy/selling-banks-enterprises.md)
</div>
