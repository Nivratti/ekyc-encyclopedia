---
description: "Sanctions screening compares customers and payments with official lists of people, companies, ships and countries that you may not do business with."
---

# Sanctions screening

**Sanctions screening** compares customers and payments with official lists of people, companies, ships and countries that you may not do business with. Unlike most KYC rules, this one is not risk-based. Serving a listed person is illegal, whatever the amount.

## The main lists

| List | Published by | Applies to |
|------|--------------|------------|
| **UN Security Council list** | United Nations | All UN members, through national law |
| **SDN and other OFAC lists** | US Treasury | US persons, and anyone using US dollars or the US financial system |
| **EU consolidated list** | European Union | People and companies in the EU |
| **UK Sanctions List** | UK government | People and companies in the UK |
| **India** | Ministry of Home Affairs and the UN lists | Regulated entities in India |

Banks with international payments usually screen against all of them.

**Look at owners too.** Under US rules a company is blocked when listed persons own 50% or more of it together, even if the company itself is on no list. The EU and the UK have similar rules and also look at control.

## How screening works

```mermaid
graph TD
    A["Name, date of birth,<br/>country, ID number"] --> B["Clean and compare<br/>names, aliases, spellings"]
    B -->|"no match"| C["Continue"]
    B -->|"possible match"| D["Trained analyst<br/>compares the details"]
    D -->|"different person"| E["Clear and record why"]
    D -->|"same person"| F["Freeze, do not proceed,<br/>report to the authority"]
    style C fill:#10b98126,stroke:#10b981
    style E fill:#10b98126,stroke:#10b981
    style D fill:#f59e0b26,stroke:#f59e0b
    style F fill:#f43f5e26,stroke:#f43f5e
```

A possible match is a question, not an answer. Hold the account, but do not tell the customer "you are on a sanctions list".

## When to screen

- Before the account opens
- Before a payment leaves or is credited, including the other party
- **When a list changes:** screen the whole customer base again, at least daily
- When a customer's name, owner or country changes

## Matching names

| Method | Good for |
|--------|----------|
| **Edit distance** (Levenshtein, Jaro-Winkler) | Typing errors and small differences |
| **Sound-based** (Double Metaphone and similar) | Names that sound alike |
| **Word order** | "Kumar Anil" and "Anil Kumar" |
| **Transliteration tables** | Names from Arabic, Cyrillic, Chinese or Indian scripts |
| **Known aliases** | Other names on the list itself |

The match threshold decides the workload. A strict one misses spelling variants, a loose one floods the analysts. Test it with names you know should match, and keep the test set.

!!! success "Key takeaways"
    - Sanctions rules are strict. There is no low-risk exception.
    - Screen again whenever the lists change, not only at onboarding.
    - Check the owners, because a clean company name can hide a listed owner.
    - A hit goes to a trained person, and the reason for every decision is stored.

<div class="ek-next" markdown>
[Politically exposed persons](pep-politically-exposed-persons.md)
[Adverse media](adverse-media-screening.md)
[Terrorism financing](cft-combating-financing-of-terrorism.md)
[Beneficial owners](ubo-ultimate-beneficial-owner.md)
</div>
