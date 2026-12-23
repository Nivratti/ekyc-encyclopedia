---
description: "A synthetic identity is a person who does not exist. It combines real data, such as a child's Social Security number, with an invented name and address."
---

# Synthetic identities

A **synthetic identity** is a person who does not exist. It combines real data, such as a child's Social Security number, with an invented name and address. Nobody complains, because there is no victim who receives a strange bill.

## How it grows

<ol class="ek-flow ek-flow--numbered">
<li><strong>Create</strong>Real number, invented person, new phone and email.</li>
<li><strong>Build trust</strong>Small accounts, bills paid on time, often for months or years.</li>
<li><strong>Raise limits</strong>More credit, more banks.</li>
<li><strong>Cash out</strong>Everything is used at once, then silence.</li>
</ol>

The bank records a bad loan and often never learns that it was fraud. Therefore statistics are weak. A much quoted estimate, about $6 billion a year for US lenders, dates from 2016.

## Where it works

It is mainly a problem where a **number plus a credit history** counts as an identity, as in the USA. Countries with a register or e-ID that returns name, birth date and photo make it much harder: the invented person has no entry.

There the same criminals use other ways: forged documents of real people, or real people who sell their accounts.

## Signals

| Signal | Why |
|--------|-----|
| **Number does not fit the name or birth date** | Ask the source, for example eCBSV in the USA |
| **No past** | A 45-year-old whose first trace is two years old |
| **Many people, one address, phone or device** | One workshop behind them. See [network analysis](network-analysis-fraud.md) |
| **Same face, other names** | [Duplicate search](../02-biometrics-face/face-deduplication.md) |
| **Too tidy** | Perfect payments, no normal life: no salary, no groceries |
| **Added as a second card holder** | A common trick to borrow a good history |

## What about AI-generated faces?

A face from a generator looks convincing on an ID card. In a live selfie check it is not enough: the attacker still has to pass [liveness](../02-biometrics-face/face-liveness-detection-overview.md) and [injection detection](../02-biometrics-face/injection-attack.md). It becomes dangerous where a photo upload is accepted.

## Defense

1. Compare number, name **and** birth date with an official source.
2. Require a live selfie for every new customer, also for credit without a branch visit.
3. Search for duplicates of faces, devices, phones and addresses.
4. Raise limits slowly for people without a past, and look again before big steps.
5. Mark early payment failures without any contact as possible fraud, and learn from them.

!!! success "Key takeaways"
    - No victim, no complaint. You have to look for it.
    - A register match on all fields is the best single control.
    - Single accounts look perfect. The links betray them.

<div class="ek-next" markdown>
[Network analysis](network-analysis-fraud.md)
[Check the data](../03-document-verification/document-data-verification.md)
[USA without a national ID](../10-case-studies/usa-no-national-id.md)
[AI-powered fraud](ai-powered-fraud.md)
</div>
