---
description: "An eKYC system is a treasure chest: ID copies, faces, addresses and phone numbers of many people in one place. A password can be changed after a theft."
---

# Security architecture

An eKYC system is a treasure chest: ID copies, faces, addresses and phone numbers of many people in one place. A password can be changed after a theft. A face and a date of birth cannot. Security therefore starts with **having less to steal**.

## What attackers want

| Goal | Typical way | Most important protection |
|------|-------------|---------------------------|
| **Steal data** | Public storage, stolen access keys, weak service of a supplier | Less data, encryption with separate keys, no standing access |
| **Get a false approval** | Fake photo or video, changed app, edited API call | [Injection protection](../02-biometrics-face/injection-attack.md), decision only on the server |
| **Copy a result** | Forged notification to your backend | [Signed notifications](../05-onboarding-workflow/webhook-callback-architecture.md) |
| **Misuse from inside** | Curious or bribed employee | Limited view, reasons, logs, two people for exports |
| **Blackmail** | Ransomware, stolen backups | Separate backups, [practiced recovery](disaster-recovery.md) |
| **Hidden break-in** | Harmful package or model file | Fixed versions, checksums, checks in the build |

## Layers

<ol class="ek-flow">
<li><strong>Less data</strong>Do not collect it, or delete it early.</li>
<li><strong>Hard to reach</strong>Private networks, strong login, short-lived rights.</li>
<li><strong>Useless when stolen</strong>Encrypted, with keys elsewhere.</li>
<li><strong>Noticed quickly</strong>Logs, alarms, known patterns.</li>
</ol>

## Rules for uploaded files

Every photo comes from a stranger. Treat it that way:

- Check type and size before opening, and limit the number of pixels. A small file can unpack to gigabytes.
- Decode in a service without network access and with few rights.
- Keep image libraries up to date. They have a long history of holes.
- Text on an ID is **input**, not a command. Escape it in the review tool, and never let a language model follow instructions printed on a document.

## Access for people

1. Single sign-on with a second factor that resists phishing (passkey or security key)
2. Reviewers see **one case at a time**, masked where possible, without download
3. Engineers have no access to production photos. Exceptions need a reason, an end time and a second person
4. Every view of a photo is [logged](audit-logging-compliance.md)
5. Rights are checked every quarter

## Before an incident

Decide who leads, who speaks and who informs the authorities. Deadlines are short: in the EU 72 hours, and in India six hours for a report to CERT-In. Keep a list of customers and contracts ready, and practice once a year.

## Proof for customers

Banks ask for ISO 27001 or SOC 2, a yearly penetration test by an outside company, and answers to long questionnaires. For the biometric part add tests against [ISO 30107-3](../02-biometrics-face/iso-30107-pad-testing.md). A certificate shows that a process exists. It does not replace the protection itself.

!!! success "Key takeaways"
    - The safest data is the data you do not have.
    - Treat every upload as hostile, including the text in the picture.
    - Limit and log what your own people can see.

<div class="ek-next" markdown>
[Encryption](data-encryption-strategy.md)
[Audit logs](audit-logging-compliance.md)
[Biometric data protection](../07-regulations-standards/biometric-data-protection.md)
[Template protection](../02-biometrics-face/template-protection.md)
</div>
