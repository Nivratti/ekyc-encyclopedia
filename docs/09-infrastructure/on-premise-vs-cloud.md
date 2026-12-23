---
description: "On-premise means that the software runs in the customer's own data center. Banks and authorities still ask for it, because they want control over biometric data."
---

# On-premise or cloud

**On-premise** means that the software runs in the customer's own data center. Banks and authorities still ask for it, because they want control over biometric data. For the supplier it is a different product, not just another installation.

## Comparison

| | Cloud | On-premise |
|---|-------|------------|
| **Start** | Days | Weeks to months, with purchase and approval |
| **Growth** | Add machines in minutes | Buy for the busiest day |
| **Cost** | By use | Hardware, room and staff in advance |
| **Updates** | Often, by you | A few times a year, by the customer |
| **Finding errors** | You see everything | You see what the customer sends you |
| **Control over data** | Contract and keys | Direct |
| **New attacks** | New models within hours | New models after approval |

The last row is a real security issue. Agree on a fast way for security updates before you sign.

## When on-premise makes sense

- The regulator, the contract or the bank's policy demands it
- There is no cloud region in the country
- The network has no connection to the internet
- Very steady, high volume over years

Read the rule itself before you accept "the law requires it". Many rules ask for storage in the country, control and audit rights. A cloud region in the country can often satisfy them.

## Middle ways

<div class="ek-outcomes">
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Customer's cloud account</span><p>Your software, their account and keys. Often the best compromise.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Split</span><p>Photos stay inside. Only results or anonymous figures leave.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Private region</span><p>A separate installation that you run for one customer.</p></div>
</div>

## What an on-premise product needs

1. Installation **without internet:** container images, models and lists in one signed package
2. Clear requirements for processors, graphics cards, memory and storage, with [tested numbers](gpu-infrastructure.md)
3. A self-test that proves after each update that accuracy and speed are as expected
4. Update and way back in one command
5. Logs without personal data that can be sent to support
6. License control that does not stop the service when it cannot reach you
7. A date until which each version is supported

!!! success "Key takeaways"
    - On-premise is slower to update. Plan security updates in advance.
    - Check whether the rule asks for a building or for control.
    - The customer's own cloud account is often enough for both sides.

<div class="ek-next" markdown>
[Cloud services](cloud-architecture-ekyc.md)
[Privacy laws worldwide](../07-regulations-standards/global-privacy-laws-ekyc.md)
[CI/CD](cicd-ekyc.md)
[GPU sizing](gpu-infrastructure.md)
</div>
