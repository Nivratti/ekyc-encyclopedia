---
description: "Continuous integration and delivery (CI/CD) brings changes into production quickly and safely."
---

# CI/CD

**Continuous integration and delivery (CI/CD)** brings changes into production quickly and safely. In eKYC "changes" are more than code: a new model, another threshold or a new watchlist can change decisions about people as much as a new program version.

## What changes, and how

| Change | How often | Safe way |
|--------|-----------|----------|
| **Program code** | Daily to weekly | Tests, small share of traffic, everyone |
| **Models** | Monthly | [Silent run](../08-ai-ml-techniques/mlops-ekyc.md), small share, everyone |
| **Thresholds and rules** | Weekly | Approval by a second person, replay on old cases, switchable |
| **Watchlists** | Daily | Automatic, with a check of size and format |
| **SDK in apps** | Monthly | Old versions work for months, minimum version set on the server |
| **Infrastructure** | As needed | Described as code, reviewed like code |

## What the pipeline checks

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Code</strong>Tests, types, style.</li>
<li><strong>Secrets</strong>No keys in the change.</li>
<li><strong>Parts</strong>Known holes in libraries, fixed versions.</li>
<li><strong>Decisions</strong>A fixed set of cases gives the expected results.</li>
<li><strong>Borders</strong>Tenant A cannot read data of tenant B.</li>
<li><strong>Speed</strong>Not slower than before.</li>
</ol>

Step 4 is special for eKYC. Keep 200 to 1,000 cases with known answers: genuine people, prints, screens, forged cards, bad photos. Every change runs through them. If one decision changes, a person has to confirm it. Use test people and self-made fakes, not customer data.

## Way back

- Return to the previous version in minutes, without a new build.
- Database changes in two steps: first add, later remove. Then old and new code work side by side.
- Switches for new functions, thresholds and single checks.
- A list of who may do this at night.

## Proof

Auditors want to see who changed what, who approved it, and which tests ran. A normal Git history with reviews and stored test reports provides that. Sign the finished packages, so that nobody can exchange them on the way.

!!! success "Key takeaways"
    - Treat models, thresholds and lists like code.
    - Fixed cases with known answers catch the dangerous changes.
    - A fast way back is worth more than a perfect test.

<div class="ek-next" markdown>
[MLOps](../08-ai-ml-techniques/mlops-ekyc.md)
[A/B testing](../05-onboarding-workflow/ab-testing-ekyc.md)
[Monitoring](../05-onboarding-workflow/ekyc-monitoring-observability.md)
[Audit logs](audit-logging-compliance.md)
</div>
