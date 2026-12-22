# Network analysis for fraud

**Network/graph analysis** detects fraud by identifying connections between entities (people, devices, addresses, phone numbers) that reveal organized fraud patterns invisible when examining individual accounts.

## Entity graph

```mermaid
graph TD
    A[Person A] -->|same device| B[Person B]
    A -->|same address| C[Person C]
    B -->|same phone| C
    C -->|same email domain| D[Person D]
    D -->|same IP| E[Person E]

    style A fill:#f43f5e26,stroke:#f43f5e
    style B fill:#f43f5e26,stroke:#f43f5e
    style C fill:#f43f5e26,stroke:#f43f5e
    style D fill:#f43f5e26,stroke:#f43f5e
    style E fill:#f43f5e26,stroke:#f43f5e
```

**Individually**: Each person passes eKYC verification.
**As a network**: Five "unrelated" people sharing devices, addresses, and phones = fraud ring.

## Graph features

| Feature | What It Reveals |
|---------|----------------|
| **Degree centrality** | How many connections an entity has (high = hub) |
| **Community detection** | Clusters of connected entities (fraud rings) |
| **Temporal patterns** | When connections were formed (bulk creation = suspicious) |
| **Cross-institution links** | Same entity across multiple financial institutions |

## Technologies

| Tool | Type | Use |
|------|------|-----|
| **Neo4j** | Graph database | Store and query entity relationships |
| **TigerGraph** | Graph analytics platform | Real-time fraud graph analysis |
| **Amazon Neptune** | Managed graph DB | Cloud-native graph |
| **Graph Neural Networks** | ML on graphs | Learn fraud patterns from graph structure |

!!! success "Key takeaways"
    - Network analysis catches fraud that **individual-level analysis misses** — fraud rings, organized crime
    - **Entity resolution** (linking same person across records) is the foundation
    - **Graph databases** (Neo4j, TigerGraph) enable real-time relationship querying
    - **Cross-institution data sharing** dramatically increases graph power

<div class="ek-next" markdown>
[Fraud Rings & Organized Fraud](fraud-rings-organized.md)
[Consortium Data & Fraud Sharing](consortium-fraud-sharing.md)
</div>
