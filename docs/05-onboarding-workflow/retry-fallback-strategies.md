---
description: "A failed step is normal: poor light, an old card, a weak network. The art is to help honest people without giving attackers unlimited practice."
---

# Retry and fallback

A failed step is normal: poor light, an old card, a weak network. The art is to help honest people without giving attackers unlimited practice.

## Every attempt is also a chance for the attacker

If an attack succeeds with a probability of 1% per attempt, the chance of at least one success grows:

| Attempts | Chance of success |
|----------|-------------------|
| 1 | 1.0% |
| 3 | 3.0% |
| 5 | 4.9% |
| 10 | 9.6% |

So limit the attempts **per person, device and document**, not only per session. Otherwise the attacker simply starts a new one.

## What to do after which failure

| Failure | Next step |
|---------|-----------|
| **Photo quality** | Try again at once with a specific hint. Not counted as an attack |
| **Document unreadable** | Another photo, then another document |
| **Face match slightly too low** | New selfie, then the chip photo, then a person |
| **Liveness unclear** | One or two more tries, then another method |
| **Liveness clearly failed** | Stop. Stronger method or branch |
| **Register does not answer** | Repeat in the background, the customer does not have to wait |
| **Network lost** | Continue where it stopped |

## From easy to strong

```mermaid
graph TD
    A["Automatic check"] -->|"not clear"| B["Stronger evidence:<br/>chip, e-ID, second document"]
    B -->|"not possible"| C["Person looks at the case<br/>or video call"]
    C -->|"not possible"| D["Branch or agent"]
    A --> E["Done"]
    B --> E
    C --> E
    D --> E
    style E fill:#10b98126,stroke:#10b981
```

Each step down the list is **stronger**, not weaker.

!!! danger "Never relax the rules after a failure"
    "Third attempt with a lower threshold" is an invitation. Attackers will fail twice on purpose.

## Technical failures

- Repeat automatic calls with growing pauses and a random part, at most a few times.
- Stop calling a service that keeps failing, and try again after a while.
- Decide in advance which checks may follow **later** and which may not. Sanctions screening may not.
- Mark accounts with open checks, limit them and finish the check automatically.

!!! success "Key takeaways"
    - Quality problems: retry freely. Security failures: few tries.
    - Count attempts across sessions.
    - A fallback is stronger evidence, never a softer threshold.

<div class="ek-next" markdown>
[Decision engine](decision-engine-architecture.md)
[UX best practices](ekyc-ux-best-practices.md)
[Several vendors](vendor-orchestration.md)
[High availability](../09-infrastructure/high-availability.md)
</div>
