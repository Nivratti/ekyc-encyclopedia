---
description: "Encryption is easy to switch on and easy to get wrong. The method is hardly ever the problem. What matters is who can use the keys."
---

# Encryption

Encryption is easy to switch on and easy to get wrong. The method is hardly ever the problem. What matters is **who can use the keys**. If the application, the administrator and the backup all have the same key, encryption protects only against a stolen disk.

## Where to encrypt

| Place | Minimum | Better |
|-------|---------|--------|
| **On the way** | TLS 1.2, preferably 1.3, also between your own services | Certificates on both sides for services |
| **Stored** | AES-256 for disks, storage, databases, backups | A separate key per tenant and kind of data |
| **Single fields** | | ID numbers and face templates encrypted by the application, so that a database copy is not enough |
| **While computing** | | Protected areas of the processor (confidential computing) for special demands |

## Two levels of keys

```mermaid
graph LR
    K["Master key<br/>in the key service,<br/>never leaves it"] -->|"wraps"| D["Data key<br/>one per photo"]
    D -->|"encrypts"| P["Photo"]
    D -.->|"stored wrapped,<br/>next to the photo"| P
    style K fill:#6366f126,stroke:#6366f1
```

This is called **envelope encryption.** The key service only handles small keys, you can withdraw access in one place, and you can change the master key without touching millions of photos.

```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt(photo, customer_id, wrap_key):
    """wrap_key asks the key service to encrypt the data key with the master key."""
    key, nonce = AESGCM.generate_key(bit_length=256), os.urandom(12)
    context = customer_id.encode()          # ties the photo to this customer
    return {"key": wrap_key(key, context), "nonce": nonce,
            "data": AESGCM(key).encrypt(nonce, photo, context)}

def decrypt(record, customer_id, unwrap_key):
    context = customer_id.encode()
    key = unwrap_key(record["key"], context)
    return AESGCM(key).decrypt(record["nonce"], record["data"], context)
```

The `context` is worth the extra line. A photo copied to another customer's record can no longer be opened.

## Keys in daily life

1. **Separate rights.** The service that stores photos may encrypt. Only the services that need them may decrypt.
2. **Log and limit.** Ten thousand decryptions in an hour by a review tool are an alarm.
3. **Change** master keys on a schedule, and at once after an incident.
4. **Back up** the keys, or rather the access to them. Without keys your backups are worthless.
5. **No keys in code, images or tickets.** Use a store for secrets, and scan for leaks.

## Deleting by destroying keys

If each customer has an own data key, destroying it makes all copies unreadable, including those in old backups. This helps with deletion requests. Make sure that the wrapped key itself is not in those backups.

## Good to know

- **Hashing an ID number does not protect it.** All possible numbers can be tried. Use encryption, or a keyed hash with the key stored elsewhere.
- **Face templates** are personal data even when encrypted. See [template protection](../02-biometrics-face/template-protection.md).
- **Quantum computers:** data that must stay secret for decades deserves connections with the new hybrid key exchange, which current browsers and clouds already support.

!!! success "Key takeaways"
    - Keys and rights decide, not the length of the key.
    - One data key per photo, wrapped by a master key in a key service.
    - Bind encrypted data to its owner.

<div class="ek-next" markdown>
[Security architecture](security-architecture.md)
[Image and video storage](image-video-storage.md)
[Template protection](../02-biometrics-face/template-protection.md)
[Multi-tenancy](multi-tenant-architecture.md)
</div>
