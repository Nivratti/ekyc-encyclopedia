---
description: "An eKYC system has few parts, but they handle very sensitive data and depend on services you do not control."
---

# System architecture

An eKYC system has few parts, but they handle very sensitive data and depend on services you do not control. A good structure keeps the parts separate, runs independent checks at the same time and survives the failure of any one of them.

## The parts

```mermaid
graph TD
    A["App or browser<br/>with SDK"] --> B["API and sessions"]
    B --> C["Orchestrator"]
    C --> D["Document service"]
    C --> E["Face service"]
    C --> F["Registers and<br/>watchlists"]
    D --> G["Decision engine"]
    E --> G
    F --> G
    G --> H["Result and<br/>notification"]
    G --> I["Review queue"]
    style C fill:#6366f126,stroke:#6366f1
```

| Part | Job | Grows with |
|------|-----|------------|
| **API and sessions** | Checks who is calling, creates sessions, accepts uploads | Requests |
| **Orchestrator** | Knows which step is next, repeats failed steps, watches time limits | Open sessions |
| **Document and face services** | Run the models | Photos, needs graphics or strong processors |
| **Registers and watchlists** | One adapter per outside service | Speed of the outside service |
| **Decision engine** | [Rules and thresholds](../05-onboarding-workflow/decision-engine-architecture.md) | Hardly ever a bottleneck |
| **Storage** | Encrypted photos, results and [audit logs](audit-logging-compliance.md), kept apart | Time |

## Principles

1. **The server decides.** The app sends evidence and shows the result.
2. **Services without memory.** The state of a session lives in the database, so any instance can continue.
3. **Independent steps run in parallel.** See [performance](performance-optimization.md).
4. **Every step can be repeated** without damage. Networks fail, and messages arrive twice.
5. **Photos travel once.** Services exchange a reference, not the image.
6. **Unavailable is not passed.** If a mandatory check cannot run, the case waits.
7. **Versions everywhere:** model, threshold, rule set and watchlist belong to each result.

## Answer at once or later?

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">At once</span><p>The caller waits a few seconds. Good for single checks such as a face match.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Later</span><p>The caller gets a session ID and a <a href="../../05-onboarding-workflow/webhook-callback-architecture/">notification</a>. Necessary for complete onboarding with registers and review.</p></div>
</div>

## A small start

One application, one PostgreSQL database, one object store and one queue can handle thousands of checks a day. Keep the parts separate **inside the code**. Then you can [split them later](microservices-vs-monolith.md) when there is a reason.

!!! success "Key takeaways"
    - An orchestrator, independent services and one decision engine.
    - Pass references instead of images, and make every step repeatable.
    - Start small, with clear borders in the code.

<div class="ek-next" markdown>
[Vendor orchestration](../05-onboarding-workflow/vendor-orchestration.md)
[API design](../05-onboarding-workflow/api-design-ekyc.md)
[Security architecture](security-architecture.md)
[Microservices or monolith](microservices-vs-monolith.md)
</div>
