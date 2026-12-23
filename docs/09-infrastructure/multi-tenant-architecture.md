---
description: "A multi-tenant system serves many business customers, called tenants, with one installation. That saves money and work."
---

# Multi-tenancy

A **multi-tenant** system serves many business customers, called tenants, with one installation. That saves money and work. The danger is obvious: bank A must never see a photo from bank B, not even because of a programming error.

## Degrees of separation

| Model | Shared | Separate | Fits |
|-------|--------|----------|------|
| **Shared tables** | Everything | Rows, by tenant ID | Many small customers |
| **Shared computers, own data** | Services, models | Database or schema, storage, **keys** | The usual choice for eKYC |
| **Own installation** | Code only | Everything | Large banks, special laws |

You can offer more than one. Build them from the **same code**, or you will maintain several products.

## Several locks, not one

1. The tenant comes from the **login**, never from a field in the request.
2. The database checks it again, for example with row-level security in PostgreSQL.
3. Each tenant has its own encryption key. A photo that ends up in the wrong place stays unreadable.
4. Each tenant has its own face index. **Never search across tenants** without a clear [legal basis](../06-fraud-risk/consortium-fraud-sharing.md).
5. An automatic test tries to read data of tenant B with a login of tenant A, for **every** endpoint, in every build.

## Settings per tenant

| Setting | Limit |
|---------|-------|
| **Thresholds** | Stricter is allowed. Looser than the tested minimum is not |
| **Accepted documents, countries, languages** | Free |
| **Rules and review** | Free, with versions |
| **How long data is kept** | Within the law |
| **Look, texts, addresses for notifications** | Free |

Store settings as data with a history, not as special cases in the code.

## Fair sharing

One tenant's campaign must not slow down the others. Give each tenant a limit for requests and for its share of the queue. Measure use, speed and cost per tenant from the first day.

## When a tenant leaves

Export the data, delete photos, templates and backups according to the contract, destroy the key, and confirm it in writing. Try this process once **before** the first customer leaves.

!!! success "Key takeaways"
    - Shared computers, separate data and keys is a good default.
    - Protect the border in several places, and test it in every build.
    - Settings can be stricter than your minimum, never weaker.

<div class="ek-next" markdown>
[Security architecture](security-architecture.md)
[Encryption](data-encryption-strategy.md)
[Vector search](vector-database-face-search.md)
</div>
