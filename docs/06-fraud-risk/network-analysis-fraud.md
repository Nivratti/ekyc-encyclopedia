---
description: "One application tells you little. The connections between applications tell you a lot."
---

# Network analysis

One application tells you little. The **connections** between applications tell you a lot. Network analysis links people, phones, addresses, devices, faces and payments, and looks for groups that should not exist.

## An example

```mermaid
graph LR
    A(("Asha")) --- D1["Phone 1"]
    B(("Ben")) --- D1
    C(("Chitra")) --- D1
    B --- AD["Address X"]
    C --- AD
    E(("Dev")) --- AD
    E --- P["Receiver account"]
    A --- P
    F(("Farah")) --- AD2["Address Y"]
    style D1 fill:#f43f5e26,stroke:#f43f5e
    style AD fill:#f43f5e26,stroke:#f43f5e
    style P fill:#f43f5e26,stroke:#f43f5e
```

Each of the five passed every check. Four of them share a phone, an address and a receiver. Farah is unconnected.

## Which links count?

| Link | Weight | Why |
|------|--------|-----|
| **Same face, other name** | Very strong | Almost never innocent, except for matching errors |
| **Same device** | Strong | Families and agents share, too |
| **Same document picture or background** | Strong | Points to one workshop |
| **Same receiver of money** | Medium to strong | Harmless for shops and landlords |
| **Same phone or email** | Medium | Families, changed numbers |
| **Same address** | Weak to medium | Dormitories, large buildings |
| **Same network** | Weak | Offices, mobile networks |

**Remove hubs:** a mobile network, a dormitory or a payment provider connects thousands of people and says nothing.

## Useful numbers

- **Size of the group** and how quickly it grew
- **Number of independent kinds of links** between two people
- **Distance to a known fraud case**
- **Share of accounts** in the group that already caused trouble

Start with simple queries in your normal database: "all accounts that share a device with a confirmed fraud". Graph databases such as Neo4j, TigerGraph or Amazon Neptune help with deeper questions. Graph neural networks come last, when you have many confirmed cases.

## Care

A link is not guilt. A person who shares a flat with a fraudster is not one. Require a second, independent signal for any serious action, keep the reason understandable, and delete old links.

!!! success "Key takeaways"
    - Groups become visible only through links.
    - Weigh links, and drop those that connect everybody.
    - Simple queries around confirmed cases bring the first results.

<div class="ek-next" markdown>
[Fraud rings](fraud-rings-organized.md)
[Duplicate search](../02-biometrics-face/face-deduplication.md)
[Know Your Transaction](../01-identity-verification/kyt-know-your-transaction.md)
[Sharing fraud data](consortium-fraud-sharing.md)
</div>
