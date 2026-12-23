---
description: "Know Your Transaction (KYT) watches what customers do after the account is open. KYC tells you who someone is. KYT tells you whether their activity still fits."
---

# Know Your Transaction (KYT)

**Know Your Transaction (KYT)** watches what customers do after the account is open. KYC tells you who someone is. KYT tells you whether their activity still fits.

## KYC and KYT together

| | KYC | KYT |
|---|-----|-----|
| **Question** | Who is this? | Does this activity make sense? |
| **When** | At the start and at reviews | All the time |
| **Data** | ID, face, address, purpose | Payments, partners, places, devices |
| **Finds** | False identities | Mules, laundering, account takeover |

A money mule passes KYC with a real ID. Only monitoring finds the account later.

## What to look for

| Pattern | Example |
|---------|---------|
| **Structuring** | Many deposits just below the reporting limit |
| **Rapid movement** | Money arrives and leaves within minutes |
| **Out of character** | A student account suddenly receives a company's turnover |
| **Round trips** | Money returns to its sender through other accounts |
| **Funnel account** | Many senders, one receiver, then cash or crypto |
| **Risky places** | Payments with no clear link to a high-risk country |
| **Dormant account** | Quiet for a year, then very active |

## From event to report

```mermaid
graph LR
    A["Transaction"] --> B["Rules and<br/>models"]
    B -->|"normal"| C["Processed"]
    B -->|"alert"| D["Analyst checks<br/>profile and history"]
    D -->|"explained"| E["Close with reason,<br/>improve the rule"]
    D -->|"suspicious"| F["Report to the<br/>intelligence unit"]
    style C fill:#10b98126,stroke:#10b981
    style D fill:#f59e0b26,stroke:#f59e0b
    style F fill:#f43f5e26,stroke:#f43f5e
```

Rules are easy to explain and catch known patterns. Models find unusual combinations but need explanations for the analyst. Most teams use both. [Network analysis](../06-fraud-risk/network-analysis-fraud.md) adds the links between accounts.

## The Travel Rule

FATF Recommendation 16 says that information about the sender and the receiver has to travel with a payment.

| Region | Bank transfers | Crypto transfers |
|--------|----------------|------------------|
| **FATF standard** | Full data from USD/EUR 1,000 | Full data from USD/EUR 1,000 |
| **EU** | Reduced data for some transfers up to €1,000 | All transfers, no minimum, since December 2024 |
| **USA** | From $3,000 | From $3,000 |

## Crypto

On a public blockchain every transfer is visible, but the owner of an address is not. Analytics companies such as Chainalysis, Elliptic and TRM Labs link addresses to exchanges, scams and sanctioned groups and give each one a risk rating. Exchanges check the address before they accept a deposit or send a withdrawal.

!!! success "Key takeaways"
    - KYT begins where KYC ends, and it needs a good customer profile to compare with.
    - Combine simple rules, models and links between accounts.
    - Close every alert with a reason, and use it to improve the rules.

<div class="ek-next" markdown>
[Anti-money laundering](aml-anti-money-laundering.md)
[Money mules](../06-fraud-risk/money-mule-detection.md)
[Crypto exchanges](../10-case-studies/crypto-exchange-kyc.md)
[Network analysis](../06-fraud-risk/network-analysis-fraud.md)
</div>
