---
description: "A criminal who fails at one bank tries the next one, often on the same day. Banks that share warnings can stop the second attempt."
---

# Sharing fraud data

A criminal who fails at one bank tries the next one, often on the same day. Banks that share warnings can stop the second attempt. The challenge is to share enough to help, and not so much that innocent people are blacklisted.

## Models

| Model | Example | How it works |
|-------|---------|--------------|
| **Membership organization** | Cifas in the UK, Early Warning Services in the USA | Members report confirmed cases and can search them |
| **State or regulator** | Information sharing under section 314(b) in the USA, mule and phone number warnings in India | Legal basis and rules are given |
| **Vendor network** | Device and identity networks of large providers | The provider sees patterns across customers |
| **Between two banks** | Contact between fraud teams | Quick, for current cases |

India's telecom ministry, for example, gives banks a risk rating for mobile numbers that were used in fraud.

## What to share

| Useful | Avoid |
|--------|-------|
| Confirmed fraud with date and type | Mere suspicions |
| Device and phone identifiers, as protected values | Full customer files |
| Patterns: template, background, text of the scam | Pictures of victims |
| Receiver accounts of stolen money | Reasons that only compliance may know |

**Faces are special.** A shared face database needs a clear legal basis, strong protection and very few false matches. In most countries it is not possible without a law or explicit consent.

A simple hash of a phone number is **not** anonymous, because all numbers can be tried in seconds. Use a secret key, a trusted party or methods in which both sides compare without revealing their lists.

## Rules for a fair system

1. Only confirmed cases, with evidence in the file
2. A hit leads to a closer look, not to an automatic refusal
3. End date for each entry
4. People can ask, object and get errors corrected quickly
5. Victims are marked as victims, for their protection

!!! success "Key takeaways"
    - Quick warnings between banks stop repeated attempts.
    - Share confirmed facts and patterns, not suspicions.
    - Hashing alone does not protect personal data.

<div class="ek-next" markdown>
[Network analysis](network-analysis-fraud.md)
[Money mules](money-mule-detection.md)
[Privacy laws](../07-regulations-standards/global-privacy-laws-ekyc.md)
[Template protection](../02-biometrics-face/template-protection.md)
</div>
