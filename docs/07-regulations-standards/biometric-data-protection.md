---
description: "A leaked password can be changed. A face cannot. That is why most laws give biometric data special protection, and why eKYC systems should hold as little of it as possible, for as short a time as possible."
---

# Protecting biometric data

A leaked password can be changed. A face cannot. That is why most laws give biometric data special protection, and why eKYC systems should hold as little of it as possible, for as short a time as possible.

## What counts as biometric data

| Data | Biometric? |
|------|------------|
| **Selfie or video used to recognize a person** | Yes |
| **Face embedding** | Yes. Attackers can rebuild a similar face from it |
| **Fingerprint or iris template** | Yes |
| **Photo on an ID document** | Personal data. It becomes biometric data once it is processed for face matching |
| **Voice recording used to recognize a person** | Yes |
| **A single score, such as "match 82"** | Usually personal data, not biometric data |

An embedding is not anonymous. Treat it like the photo it came from.

## How to protect it

| Measure | In practice |
|---------|-------------|
| **Collect less** | One selfie and one short video, not a whole session |
| **Separate** | Biometric data in its own store, linked by a random ID |
| **Encrypt** | AES-256 at rest with keys in a key management service, TLS 1.2 or 1.3 in transit |
| **Limit access** | Named roles, approval for exports, no copies on laptops |
| **Log** | Who opened which image, when and why |
| **Delete on time** | Automatic deletion, also in backups, with proof |
| **Protect templates** | [Template protection](../02-biometrics-face/template-protection.md) following ISO/IEC 24745 |
| **No hidden reuse** | Training models with customer data needs its own legal basis |

## Keep or delete?

```mermaid
graph TD
    A["Selfie, video, embedding"] --> B{"Does a law require<br/>you to keep it?"}
    B -->|"Yes, as KYC evidence"| C["Keep encrypted until<br/>the period ends"]
    B -->|No| D{"Needed for duplicate search<br/>or re-login, with a legal basis?"}
    D -->|Yes| E["Keep only the template,<br/>set an end date"]
    D -->|No| F["Delete after the decision"]
    style F fill:#10b98126,stroke:#10b981
```

## If data leaks

- **EU:** tell the authority within 72 hours, and the people affected when the risk is high.
- **India:** tell the Data Protection Board and the people affected without delay, with details within 72 hours. This duty starts in May 2027.
- **Everywhere:** know in advance who decides, who writes the message and how to reach customers.

!!! success "Key takeaways"
    - Embeddings are biometric data, not harmless numbers.
    - The safest biometric data is the data you no longer have.
    - Set a legal basis and an end date for every type of data before launch.

<div class="ek-next" markdown>
[GDPR](gdpr-ekyc.md)
[India DPDP Act](india-dpdp-act.md)
[Template protection](../02-biometrics-face/template-protection.md)
[Encryption](../09-infrastructure/data-encryption-strategy.md)
</div>
