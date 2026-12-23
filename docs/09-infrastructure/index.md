---
description: "These pages show how to build and run an eKYC system: the parts and how they fit together, how the data is protected, and what keeps the service fast and available."
---

# Engineering

These pages show how to build and run an eKYC system: the parts and how they fit together, how the data is protected, and what keeps the service fast and available. Methods for training and testing models are in the [machine learning](../08-ai-ml-techniques/index.md) part.

<ol class="ek-flow ek-flow--numbered">
<li><strong>Build</strong>A simple structure with clear borders.</li>
<li><strong>Protect</strong>Keys, access, audit logs, deletion.</li>
<li><strong>Run</strong>Speed, capacity, failures, releases, cost.</li>
</ol>

## Start here

<div class="ek-cards ek-cards--three" markdown>
[:lucide-network: **System architecture** <span>The parts of an eKYC system and what each one does.</span>](ekyc-system-architecture.md){ .ek-card }
[:lucide-shield-check: **Security architecture** <span>What attackers want, and how to protect it.</span>](security-architecture.md){ .ek-card }
[:lucide-gauge: **Performance** <span>Which step decides how long the customer waits?</span>](performance-optimization.md){ .ek-card }
</div>

## All pages

**Architecture**

- [System architecture](ekyc-system-architecture.md), [microservices or monolith](microservices-vs-monolith.md), [multi-tenancy](multi-tenant-architecture.md)
- [Cloud services](cloud-architecture-ekyc.md), [on-premise or cloud](on-premise-vs-cloud.md)

**Data and security**

- [Security architecture](security-architecture.md), [encryption](data-encryption-strategy.md), [audit logs](audit-logging-compliance.md)
- [Data pipeline](data-pipeline-architecture.md), [image and video storage](image-video-storage.md), [vector search](vector-database-face-search.md)

**Run in production**

- [Performance](performance-optimization.md), [GPU sizing](gpu-infrastructure.md), [load testing](load-testing-ekyc.md)
- [High availability](high-availability.md), [disaster recovery](disaster-recovery.md)
- [CI/CD](cicd-ekyc.md), [cost](cost-optimization.md)

**Machine learning**

- [All pages about models, training, evaluation and deployment](../08-ai-ml-techniques/index.md)
