---
description: "A stored face embedding looks like harmless numbers. It is not: with the right tools an attacker can rebuild a similar face from it, or compare it with embeddings from another leak."
---

# Template protection

A stored face embedding looks like harmless numbers. It is not: with the right tools an attacker can rebuild a similar face from it, or compare it with embeddings from another leak. **Template protection** makes stolen templates useless.

## Three goals

The standard **ISO/IEC 24745** names what a protected template should offer:

<ol class="ek-flow">
<li><strong>Irreversible</strong>Nobody can get back to the face.</li>
<li><strong>Unlinkable</strong>Templates of one person in two databases cannot be matched.</li>
<li><strong>Renewable</strong>After a leak you can issue a new template from the same face.</li>
</ol>

## Encryption is the start, not the end

Normal encryption protects the data on the disk. To compare two faces, the server has to decrypt them, and at this moment they are open. Whoever controls the server or the keys sees everything.

| Method | How it works | Cost |
|--------|--------------|------|
| **Encryption at rest** with a key service | Protects against stolen disks and backups | Low. Always do this |
| **Hardware enclave** | Decrypts and compares inside a protected part of the processor | Medium |
| **Cancelable templates** | A secret, changeable transformation is applied before storing | Some loss of accuracy. Needs a careful design |
| **Homomorphic encryption** | Compares while the data stays encrypted | Slow for large searches, practical for 1:1 |
| **Split computation** | Two parties each hold a part and compare together | Complex to operate |
| **Match on the user's device or chip** | The template never leaves the customer | Best for privacy, not possible for duplicate search |

## What to do in practice

1. **Do you need to store it?** For a one-time selfie check, delete the embedding after the decision.
2. Encrypt every template with its own data key, and keep the main key in a hardware-backed service.
3. Store templates apart from names. Link them by a random ID.
4. Save the **model version** with each template. When the model changes, old templates cannot be compared with new ones.
5. Plan renewal: can you create new templates without inviting every customer again? That needs a stored source photo, which is a new risk. Decide on purpose.
6. Limit and log exports. Most leaks start with a copy for "testing".

!!! success "Key takeaways"
    - An embedding is personal and biometric data, even without a photo.
    - Encryption at rest is the minimum. It does not protect during the comparison.
    - The best protection is not to store the template at all.

<div class="ek-next" markdown>
[Protecting biometric data](../07-regulations-standards/biometric-data-protection.md)
[Encryption](../09-infrastructure/data-encryption-strategy.md)
[Duplicate search](face-deduplication.md)
[Vector search](../09-infrastructure/vector-database-face-search.md)
</div>
