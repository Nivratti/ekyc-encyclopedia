---
description: "If the identity check is down, nobody can become a customer."
---

# High availability

If the identity check is down, nobody can become a customer. **High availability** means that a single failure, whether a machine, a data center or a partner, does not stop the service. It does not mean that every check always answers.

## What the percentages mean

| Availability | Down per month | Down per year |
|--------------|----------------|---------------|
| **99%** | 7.3 hours | 3.7 days |
| **99.9%** | 44 minutes | 8.8 hours |
| **99.95%** | 22 minutes | 4.4 hours |
| **99.99%** | 4.4 minutes | 53 minutes |

Availability **multiplies**. If a check needs five services one after another, each with 99.9%, the whole has only 99.5%, or 44 hours of failure per year. Fewer dependencies help more than better ones.

## What can fail, and the answer

| Failure | Answer |
|---------|--------|
| **One instance** | At least two of everything, and a health check that uses a real image |
| **One data center** | Two or three zones, with enough capacity when one is missing |
| **Database** | Second copy with automatic change, tested |
| **Message lost or twice** | Steps that can be repeated without damage |
| **Own mistake in a release** | [Small steps and a quick way back](cicd-ekyc.md). The most frequent cause |
| **Outside register** | Time limit, second source, or finish later |

## When a partner is down

```mermaid
graph TD
    A["Register does not answer"] --> B{"Is the check<br/>mandatory?"}
    B -->|"no"| C["Continue,<br/>note what is missing"]
    B -->|"yes"| D{"Second source?"}
    D -->|"yes"| E["Use it"]
    D -->|"no"| F["Keep the session,<br/>try again, tell the customer"]
    style F fill:#f59e0b26,stroke:#f59e0b
    style E fill:#10b98126,stroke:#10b981
```

**Never approve a customer because a check was not available.** Attackers watch status pages, too.

A **circuit breaker** helps: after several failures in a row, stop calling for a minute instead of letting every customer wait for the time limit.

## Promises to customers

Promise less than you achieve. Define what counts: only the API, or also results within a certain time? Say how partner failures count, and how planned work is announced. An internal goal such as "99.9% of sessions get a result within 30 seconds" is more useful than a percentage for servers.

!!! success "Key takeaways"
    - Availability multiplies along the chain.
    - Most failures are your own changes. Release carefully.
    - A missing check means "later", never "yes".

<div class="ek-next" markdown>
[Disaster recovery](disaster-recovery.md)
[Retry and fallback](../05-onboarding-workflow/retry-fallback-strategies.md)
[Monitoring](../05-onboarding-workflow/ekyc-monitoring-observability.md)
[Load testing](load-testing-ekyc.md)
</div>
