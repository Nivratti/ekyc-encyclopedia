---
description: "Self-sovereign identity is the idea that people should hold their own identity data and decide who sees it, instead of leaving it with platforms or authorities."
---

# Self-sovereign identity (SSI)

**Self-sovereign identity** is the idea that people should hold their own identity data and decide who sees it, instead of leaving it with platforms or authorities. The idea has shaped today's wallets, even though most of the original projects are gone.

## The idea and the reality

| Promise | What became of it |
|---------|-------------------|
| **I hold my data** | Yes. Wallets keep credentials on the phone |
| **I show only what is needed** | Yes. Selective disclosure is part of the new standards |
| **No one tracks where I use it** | Mostly. It depends on the details of format and revocation |
| **No central authority** | No. Somebody has to issue and vouch for the credential |
| **A blockchain is needed** | No. Certificates and trust lists do the job |

"Self-sovereign" does not mean that you confirm yourself. A bank needs a statement from a source it trusts. And the **issuer** can revoke a credential, not the holder.

## Compared with other models

| | Central | Platform login | Wallet |
|---|---------|----------------|--------|
| **Data is kept by** | State | Platform | Person |
| **Who learns about each use** | State | Platform | Only the receiver |
| **Who can block it** | State | Platform | The issuer, by revocation |
| **When the phone is lost** | Nothing changes | Nothing changes | Credentials have to be issued again |

## Open problems

- **Recovery.** A lost phone must not mean a lost identity, and recovery must not become a way for thieves.
- **Pressure to share.** When it is easy, everyone asks for everything. Rules on who may ask for what are needed.
- **People without a suitable phone.**
- **Who pays?** Issuers have costs, receivers have the benefit.

!!! success "Key takeaways"
    - The principles live on in government wallets, without a blockchain.
    - Control over sharing is not the same as confirming yourself.
    - Recovery and exclusion are harder than cryptography.

<div class="ek-next" markdown>
[Identity wallets](identity-wallets.md)
[Verifiable credentials](w3c-verifiable-credentials.md)
[Digital identity](digital-identity-overview.md)
</div>
