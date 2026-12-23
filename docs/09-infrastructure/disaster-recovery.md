---
description: "High availability deals with small failures. Disaster recovery deals with the big one: a region is gone, an administrator deleted the wrong thing, or attackers have encrypted everything."
---

# Disaster recovery

[High availability](high-availability.md) deals with small failures. **Disaster recovery** deals with the big one: a region is gone, an administrator deleted the wrong thing, or attackers have encrypted everything. It is a plan that has been practiced, not a product.

## Two numbers to agree on

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">RPO: how much may be lost?</span><p>With an RPO of 15 minutes, up to 15 minutes of data can be missing afterwards.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">RTO: how long may it take?</span><p>With an RTO of 4 hours, the service has to run again within 4 hours.</p></div>
</div>

Set them **per kind of data**. A lost open session is annoying, because the customer has to start again. A lost KYC record can be a violation of the law.

## Four strategies

| Strategy | Loss | Time | Cost |
|----------|------|------|------|
| **Backup and restore** | Hours | Hours to days | Low |
| **Small core kept running** (pilot light) | Minutes | Up to hours | Medium |
| **Smaller copy always ready** (warm standby) | Seconds to minutes | Minutes | High |
| **Two full regions** | Nearly none | Nearly none | Very high, difficult to build |

Copying to a second region does **not** replace backups. A deletion or an encryption by attackers is copied as well, within seconds.

## Protection against ransomware

1. Backups in a **separate account** that the production administrators cannot reach
2. **Write-once** storage for a fixed period
3. Several generations, because an attack can remain unnoticed for weeks
4. The **keys** backed up separately. Encrypted backups without keys are lost
5. The complete installation described as code, so that you can start in an empty account

## The order of recovery

<ol class="ek-flow ek-flow--numbered">
<li><strong>Keys and access</strong>Nothing works without them.</li>
<li><strong>Database</strong>Sessions, results, settings.</li>
<li><strong>Services</strong>From code and stored images.</li>
<li><strong>Photos</strong>New ones first, old ones later.</li>
<li><strong>Clean up</strong>Repeat deletions made after the backup.</li>
</ol>

The last step is often forgotten: customers who were deleted since the backup are back.

## Practice

- Restore a random backup **every month,** automatically, and compare the number of records.
- Once a year build the whole service in another region and measure the time.
- Keep the instructions and phone numbers somewhere that works when everything else does not.
- Check that the second location is [in an allowed country](../07-regulations-standards/global-privacy-laws-ekyc.md).

!!! success "Key takeaways"
    - A backup that was never restored is only a hope.
    - A copy in another region is not a backup.
    - Protect keys and backups from your own administrators.

<div class="ek-next" markdown>
[High availability](high-availability.md)
[Encryption](data-encryption-strategy.md)
[Privacy laws worldwide](../07-regulations-standards/global-privacy-laws-ekyc.md)
[Security architecture](security-architecture.md)
</div>
