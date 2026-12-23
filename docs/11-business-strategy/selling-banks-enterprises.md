---
description: "A bank does not buy the most exciting product. It buys the one that causes the fewest problems with fraud, customers and the regulator."
---

# Selling to banks

A bank does not buy the most exciting product. It buys the one that causes the fewest problems with fraud, customers and the regulator. Several people have to say yes, and each of them can say no.

## Who decides?

| Person | Wants to know | Show |
|--------|---------------|------|
| **Business** | More customers? Less cost? | [ROI](roi-ekyc-implementation.md) with a cautious case |
| **Compliance** | Does it meet our rules? Can we prove it? | Rule by rule, sample audit file |
| **Fraud team** | What does it stop that we miss today? | Test with their own cases |
| **IT security** | Where is the data? Who has access? | Certificates, test reports, architecture |
| **IT** | How much work is it? | Interface, sandbox, plan with days |
| **Purchasing** | Is the company stable? Is the price fair? | References, finances, clear offer |

## The usual way

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>First talk</strong>Problem and responsible person.</li>
<li><strong>Demo</strong>With their document, on their phone.</li>
<li><strong>Test</strong>Agreed cases and limits, in writing.</li>
<li><strong>Security</strong>Questionnaire, reports, interviews.</li>
<li><strong>Contract</strong>Outsourcing rules, liability, exit.</li>
<li><strong>Start</strong>Small, then more.</li>
</ol>

Plan for **six to twelve months**, sometimes more. Steps 4 and 5 often take longest, so begin them early and in parallel.

## Have this ready before the first meeting

- ISO/IEC 27001 certificate or SOC 2 report, latest penetration test
- [Lab report](../02-biometrics-face/ibeta-certification.md) for liveness: lab, level, product version, date
- Results for false acceptance and rejection, by group
- List of subcontractors and data locations
- Description of data protection and deletion
- Plan for emergencies and for leaving the service
- Contract parts for outsourcing: audit rights of the bank **and** the regulator, reports of incidents. In the EU the DORA regulation asks for this since January 2025, in India the RBI rules on IT outsourcing

Do not call a lab report a "certificate" or claim that a standard "certifies" your product. A bank's expert will know the difference.

## A test that leads to a contract

Agree before it starts: which cases, which numbers mean success, how long, who decides afterwards, and what the contract would look like. A test without these points ends with "interesting, let us talk next quarter". Ask for a small fee. It shows that the bank is serious.

## After signing

The first product is the entrance ticket. Report results every month, warn early about new attacks, and be reachable at night. The next department asks its colleagues, not your website.

!!! success "Key takeaways"
    - Help each decision maker with their own question.
    - Prepare security documents before anyone asks.
    - Define success of the test in writing.

<div class="ek-next" markdown>
[Banking](../10-case-studies/banking-ekyc.md)
[Benchmarking vendors](../10-case-studies/ekyc-benchmarking.md)
[On-premise or cloud](../09-infrastructure/on-premise-vs-cloud.md)
[Selling to fintechs](selling-fintechs-startups.md)
</div>
