---
description: "A neobank has no branch, so the first five minutes in the app are its shop window. It wants to be quick."
---

# Fintech and neobanks

A neobank has no branch, so the first five minutes in the app are its shop window. It wants to be quick. The law, however, is the same as for any bank, and criminals like new companies that grow fast.

## Who is responsible?

| Model | Who holds the license | Who does KYC |
|-------|-----------------------|--------------|
| **Own license** | The company | The company |
| **Partner bank** | The bank | Often the fintech by contract, but the bank stays responsible and will check |
| **Agent or distributor** | The licensed firm | As agreed, under its control |

With a partner bank, agree on every detail in writing: accepted documents, thresholds, storage, who reports suspicion and how quickly the bank can see a case.

## Step by step instead of all at once

<ol class="ek-flow ek-flow--numbered">
<li><strong>Look around</strong>No KYC. No account yet, nothing to verify.</li>
<li><strong>Open</strong>ID, selfie, screening. Required before the account can be used.</li>
<li><strong>Use more</strong>Higher limits after income data and normal use.</li>
<li><strong>Special</strong>Credit, investment, business account: extra checks for that product.</li>
</ol>

Ask for each piece of data at the moment when the customer sees why. That raises completion without lowering the standard.

## Lessons from fines

| Company | Year | What the regulator criticized |
|---------|------|-------------------------------|
| **N26** (Germany) | 2024, €9.2 million | Suspicious activity reported too late |
| **Starling** (UK) | 2024, £29 million | Gaps in sanctions screening, new high-risk customers despite an agreed stop |
| **Monzo** (UK) | 2025, £21 million | Controls did not keep up with growth, implausible addresses were accepted |

The pattern is always the same: customers grew faster than controls. Tie growth to capacity. When the review queue is too long, slow down the marketing.

## Special risks

- **Bonus hunters and account sellers.** Look for many accounts from one device, and pay a bonus only after normal use.
- **Mules.** Quick opening and instant payments attract them. See [money mules](../06-fraud-risk/money-mule-detection.md).
- **One vendor for everything.** An outage stops all new customers. Keep a [tested second path](../05-onboarding-workflow/vendor-orchestration.md).
- **"Higher risk appetite".** A small account can still move stolen money. Use low limits for uncertain cases, not weak checks.

!!! success "Key takeaways"
    - Quick means fewer steps and good guidance, not weaker checks.
    - The licensed bank stays responsible, whoever does the work.
    - Controls have to grow at the same speed as customers.

<p class="ek-sources" markdown="span">**Sources:** Press releases of BaFin (May 2024) and the FCA (October 2024, July 2025).</p>

<div class="ek-next" markdown>
[Conversion](../05-onboarding-workflow/conversion-optimization.md)
[Money mules](../06-fraud-risk/money-mule-detection.md)
[Selling to fintechs](../11-business-strategy/selling-fintechs-startups.md)
[Banking](banking-ekyc.md)
</div>
