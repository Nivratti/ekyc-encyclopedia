---
description: "An eKYC check looks like one product, but several groups stand behind it: regulators set the rules, governments issue identities, providers supply technology, and the regulated business makes the decision and carries the responsibility."
---

# Who does what in eKYC

An eKYC check looks like one product, but several groups stand behind it: regulators set the rules, governments issue identities, providers supply technology, and the regulated business makes the decision and carries the responsibility.

```mermaid
graph TD
    R["Regulators and standards bodies<br/>set the rules"] --> B["Regulated business<br/>bank, insurer, exchange"]
    G["Identity sources<br/>registers, chips, credit bureaus"] --> P["eKYC providers<br/>documents, faces, screening"]
    P --> B
    C["Customer"] --> B
    B --> C
    style B fill:#6366f126,stroke:#6366f1
```

## Regulators and standards bodies

| Role | Examples |
|------|----------|
| **Set the global baseline** | FATF: 40 member jurisdictions and organizations, and regional bodies that extend its rules to about 200 countries |
| **Supervise financial firms** | RBI and SEBI (India), FinCEN and the bank regulators (USA), FCA (UK), MAS (Singapore), AMLA and national authorities (EU) |
| **Protect personal data** | European data protection authorities, Data Protection Board of India, ICO (UK) |
| **Receive suspicious activity reports** | Financial intelligence units, linked through the Egmont Group |
| **Write technical standards** | ISO/IEC, ICAO, NIST, ETSI, CEN |
| **Test products** | Independent laboratories such as iBeta or Fime, and NIST for face recognition algorithms |

## Identity sources

| Source | What it provides | Limits |
|--------|------------------|--------|
| **National registers and e-ID** | The most reliable confirmation of a person's data | Access only for permitted users |
| **Document chips** | Data signed by the issuing state | Needs a chip document and NFC |
| **Credit bureaus** | Name, address and history | People without credit history are missing |
| **Business registers** | Company details, directors, sometimes owners | Quality differs widely |
| **Watchlists** | Sanctions, politically exposed persons, news | Names match by accident, so hits need review |

## Technology providers

| Type | What they sell |
|------|----------------|
| **Full service** | Document, face and data checks behind one SDK and one API |
| **Biometric specialists** | Face matching, liveness and injection detection |
| **Document specialists** | Reading and forgery detection for many document types |
| **Screening and data providers** | Watchlists, registers, phone and device data |
| **Orchestration platforms** | Rules that combine several providers and handle fallbacks |

The [vendor landscape](ekyc-vendor-landscape.md) names examples and explains how to choose.

## The regulated business

Banks, fintechs, insurers, exchanges and telecom operators buy these services. They can outsource the work, **but not the responsibility.** If a check fails, the regulator asks the bank, not the vendor. That is why contracts cover audit rights, data location, sub-processors and exit plans.

## How the money flows

- **Per check** is the most common price: the business pays for each verification, sometimes with separate prices for each module.
- **Volume tiers and minimum fees** reward larger customers.
- **License fees** are common for on-premise software.
- **Data sources charge too.** Every register or watchlist lookup has a cost that ends up in the price per check.

The customer almost never pays directly. In most countries the business carries the cost.

!!! success "Key takeaways"
    - Rules come from regulators, proof comes from identity sources, tools come from vendors.
    - The regulated business makes the decision and stays responsible for it.
    - Direct access to an official source beats any analysis of a photo.

<div class="ek-next" markdown>
[Vendor landscape](ekyc-vendor-landscape.md)
[FATF](../01-identity-verification/fatf-financial-action-task-force.md)
[Pricing models](../11-business-strategy/ekyc-pricing-models.md)
[Vendor orchestration](../05-onboarding-workflow/vendor-orchestration.md)
</div>
