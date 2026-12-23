---
description: "KYC is a cycle, not a form. A customer is identified once, but the picture has to stay correct for as long as the relationship lasts. This page follows that cycle."
---

# KYC in depth

KYC is a cycle, not a form. A customer is identified once, but the picture has to stay correct for as long as the relationship lasts. This page follows that cycle. For the basics, read [What is KYC](../00-foundations/what-is-kyc.md).

## The KYC lifecycle

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Identify</strong>Ask who the customer is.</li>
<li><strong>Verify</strong>Check the answer with evidence.</li>
<li><strong>Assess risk</strong>Decide how deep to look.</li>
<li><strong>Decide</strong>Approve, ask for more or decline.</li>
<li><strong>Monitor</strong>Watch activity and watchlists.</li>
<li><strong>Refresh</strong>Update the data, then go back to step 3.</li>
</ol>

Anything suspicious is reported, in every step.

## What to collect

| Data | A person | A company |
|------|----------|-----------|
| **Identity** | Legal name, date of birth, nationality | Legal name, number, date and country of registration |
| **Official number** | PAN, SSN, national ID | GSTIN, VAT number, EIN |
| **Address** | Current home address | Registered and main business address |
| **Contact** | Phone and email, confirmed with a code | Same, for authorized people |
| **People** | Someone acting for the customer | Directors, signatories, [beneficial owners](ubo-ultimate-beneficial-owner.md) |
| **Expected use** | Job, income range, purpose | Business activity, countries, turnover |

Ask only for what you need. Every extra field slows the customer down and has to be protected.

## Scoring the risk

| Factor | Lower | Higher |
|--------|-------|--------|
| **Customer** | Employee with a regular salary | Complex structure, cash-heavy business, PEP |
| **Country** | Strong controls | FATF black list, sanctions, conflict |
| **Product** | Basic savings account | Private banking, trade finance, cross-border transfers |
| **Channel** | e-ID or chip-based check | Unverified introduction by a third party |
| **Activity** | Small and predictable | Large, irregular or in cash |

Add the factors into a score, but keep **overrides**: a foreign PEP is high risk even if every other factor is low. An average would hide it.

| Result | Level | Typical approval | Review in India |
|--------|-------|------------------|-----------------|
| Low | [Simplified](sdd-simplified-due-diligence.md) where allowed | Automatic | 10 years |
| Medium | [Standard](cdd-customer-due-diligence.md) | Automatic or team | 8 years |
| High | [Enhanced](edd-enhanced-due-diligence.md) | Senior management | 2 years |

In the EU, the UK and the USA the review interval is not a fixed number. It follows the risk.

## Reports and records

| | India | USA | EU and UK |
|---|-------|-----|-----------|
| **Large cash** | Monthly report from ₹10 lakh | Report above $10,000 | No general report. EU cash payments to businesses are capped at €10,000 from July 2027 |
| **Suspicion** | STR within 7 working days | SAR, usually within 30 days | Report promptly |
| **Keep records** | 5 years after the relationship ends | 5 years | 5 years after the relationship ends |

## Where KYC programs fail

| Failure | What it looks like | Prevention |
|---------|--------------------|------------|
| Checks stop after opening | Nobody notices that a student account moves millions | Compare activity with the profile |
| High risk handled as standard | A PEP is approved automatically | Hard rules before scores |
| Old data | Expired ID, wrong address | [Re-KYC](re-kyc-periodic-reverification.md) and event triggers |
| No explanation | "Approved" without a reason | Store inputs, rule version and reason |
| Trust in the vendor | Nobody tests whether the checks work | Regular tests with known fakes |

!!! success "Key takeaways"
    - KYC is a cycle: identify, verify, assess, monitor, refresh.
    - Use a score for the normal cases and hard rules for the special ones.
    - Collect little, verify it well and keep the reasons.

<div class="ek-next" markdown>
[Customer due diligence](cdd-customer-due-diligence.md)
[Re-KYC](re-kyc-periodic-reverification.md)
[Anti-money laundering](aml-anti-money-laundering.md)
[Risk scoring](../06-fraud-risk/risk-scoring-engines.md)
</div>
