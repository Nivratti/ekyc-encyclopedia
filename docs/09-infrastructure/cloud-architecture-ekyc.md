---
description: "The large clouds offer the same building blocks under different names."
---

# Cloud services

The large clouds offer the same building blocks under different names. The choice of provider matters less than three questions: where is the data, who holds the keys, and how hard would it be to leave?

## The building blocks

| Need | AWS | Google Cloud | Azure |
|------|-----|--------------|-------|
| **Containers** | EKS, ECS | GKE, Cloud Run | AKS, Container Apps |
| **Machines with graphics cards** | G instances | G2 instances | NC and NV series |
| **Photo storage** | S3 | Cloud Storage | Blob Storage |
| **PostgreSQL** | RDS, Aurora | Cloud SQL, AlloyDB | Database for PostgreSQL |
| **Queue** | SQS | Pub/Sub | Service Bus |
| **Keys** | KMS, CloudHSM | Cloud KMS, Cloud HSM | Key Vault, Managed HSM |
| **Write-once storage** | S3 Object Lock | Bucket Lock | Immutable storage |
| **Vector search** | OpenSearch, pgvector | Vector Search, pgvector | AI Search, pgvector |
| **Web firewall** | AWS WAF | Cloud Armor | Azure WAF |

Names change often. Check the current catalog and the prices in your region.

## Three zones

<ol class="ek-flow">
<li><strong>Edge</strong>Web firewall, load balancer, upload addresses. The only part that the internet can reach.</li>
<li><strong>Services</strong>API, orchestrator, models. Private network, outgoing calls only to known addresses.</li>
<li><strong>Data</strong>Database, photos, keys. Reachable only from the services, never by a public address.</li>
</ol>

## Decisions that are hard to change later

1. **Region.** Laws and contracts can require that data stays in the country. All three providers have more than one region in India, so a [second location](disaster-recovery.md) is possible without leaving it. Remember logs, backups and support access.
2. **Separate accounts** for production, test and backups. A mistake in one cannot destroy the others.
3. **Your own keys** in the key service, with a log of each use.
4. **Portable parts.** Containers, PostgreSQL and S3-compatible storage run everywhere, also [in a bank's own data center](on-premise-vs-cloud.md). Special services save work and tie you down.

## Common mistakes

- Storage that was made public "for a test"
- Real customer photos in the test environment
- One access key with all rights, stored in the code
- No limit on spending, no alarm
- Graphics machines that run all night without work

!!! success "Key takeaways"
    - Decide on region, accounts and keys first.
    - Only the edge is public.
    - Prefer portable parts when customers may want their own installation.

<div class="ek-next" markdown>
[On-premise or cloud](on-premise-vs-cloud.md)
[Privacy laws worldwide](../07-regulations-standards/global-privacy-laws-ekyc.md)
[Encryption](data-encryption-strategy.md)
[Cost](cost-optimization.md)
</div>
