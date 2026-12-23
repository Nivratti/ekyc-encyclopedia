---
description: "The question is rarely \"everything or nothing\". eKYC consists of parts, and for each part the answer can be different."
---

# Build or buy

The question is rarely "everything or nothing". eKYC consists of parts, and for each part the answer can be different. Most companies should **own the decision** and buy the specialized tools.

## Part by part

| Part | Usual choice | Why |
|------|--------------|-----|
| **Rules, decision, customer record** | Own | It is your risk and your responsibility |
| **Connection of several vendors** | Own, small | Keeps you independent |
| **Screens and texts** | Own | Part of your brand |
| **Camera guidance in the app** | Buy | Thousands of phone models |
| **Liveness and injection detection** | Buy, with a lab report | Attackers change every month |
| **Face match** | Buy or license | Good models exist, data and rights are the problem |
| **Reading documents** | Buy. Build for one or two documents with high volume | Coverage is endless work |
| **Watchlists** | Buy | Daily updates, quality checks |

## What building really costs

The first version is the small part. After that you need, permanently:

- people for models, apps, security and data labeling
- fresh examples of attacks and new documents, with permission
- independent tests for each larger change
- updates within days when a new attack appears
- somebody on call at night

**Check the licenses.** Many well-known open models may not be used commercially, for example some popular face recognition weights and document models. The code can be free while the weights are not.

## When building makes sense

- eKYC **is** your product
- Volume is so high that license fees exceed the cost of a permanent team. Calculate it with [unit economics](unit-economics.md)
- No vendor supports your documents, language or data location
- You already have a team with experience in production, not only in research

## When buying makes sense

- You want to start within weeks or months
- You need many countries
- The check is necessary, but no customer chooses you because of it

## Stay able to change

Whichever way you choose:

1. Keep originals and results in your own storage and format.
2. Hide the vendor behind [your own interface](../10-case-studies/multi-vendor-integration.md).
3. Agree on exit, export and price limits in the contract.
4. Test an alternative once a year.

**Responsibility cannot be bought.** The regulator will ask you, not the vendor, why a customer was accepted.

!!! success "Key takeaways"
    - Decide part by part.
    - Own rules, data and interface. Buy what attackers and phone makers change every month.
    - Read the license of every model.

<div class="ek-next" markdown>
[Unit economics](unit-economics.md)
[Vendor landscape](../00-foundations/ekyc-vendor-landscape.md)
[Multi-vendor integration](../10-case-studies/multi-vendor-integration.md)
[Platform or point solution](platform-vs-point-solution.md)
</div>
