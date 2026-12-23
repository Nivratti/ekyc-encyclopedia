---
description: "No vendor is best for every country, document and risk level. This page groups the types of vendor, names examples, and shows how to choose with your own data."
---

# Vendor landscape

No vendor is best for every country, document and risk level. This page groups the types of vendor, names examples, and shows how to choose with your own data.

!!! note "Examples, not a ranking"
    Names are listed alphabetically and are not recommendations. Products and owners change often, so check the current state.

## Types of vendor

| Type | Choose it when | Examples |
|------|----------------|----------|
| **Full service** | You want one SDK, one contract and quick launch | Entrust (Onfido), HyperVerge, IDfy, IDnow, Incode, Jumio, Persona, Signzy, Sumsub, Veriff |
| **Face and liveness specialists** | Biometrics is your main risk, or you build your own flow | FaceTec, Idemia, Innovatrics, iProov, NEC, Paravision |
| **Document specialists** | You need many document types or deep forgery checks | Microblink, Mitek, Regula, Resistant AI |
| **Data and screening** | You need registers, watchlists or credit data | ComplyAdvantage, Dow Jones, GBG, LexisNexis Risk Solutions, LSEG World-Check, Moody's, Trulioo |
| **Orchestration** | You combine several vendors and own the rules | Alloy, or your own decision service |

## How to choose

### 1. Write down what you need

- Countries, document types and languages, with the share of customers for each
- Expected volume per month and in the busiest hour
- Legal needs: data location, retention, audit rights, on-premise
- Phones and browsers you must support
- What happens when the vendor is down

### 2. Ask for evidence, not claims

| Topic | Ask for |
|-------|---------|
| Liveness | Lab report against ISO/IEC 30107-3, with level, date and product version |
| Injection attacks | Test results against CEN/TS 18099, or a clear description of the defenses |
| Face match | False match and false non-match rates, results by age, sex and skin tone |
| Documents | Coverage list with versions, not only a number of documents |
| Security | ISO/IEC 27001 or SOC 2 report, penetration test summary |
| Privacy | Where data is stored, who can see it, whether it trains models |

### 3. Test with your own customers' data

1. Collect a sample that looks like your traffic, with consent. Include difficult cases.
2. Add known attacks: printed photos, screens, edited documents, injected video.
3. Agree on the measures before the test starts.
4. Give every vendor the same data at the same time.
5. Look at the errors, not only the averages.

The page on [benchmarking vendors](../10-case-studies/ekyc-benchmarking.md) explains sample sizes.

## What it costs

Prices depend on volume, country, modules and data sources. Compare offers on **cost per approved customer**, not cost per check, and include retries, manual review, register fees and minimum commitments.

!!! success "Key takeaways"
    - Choose by country, document and risk, not by brand.
    - A lab letter covers one product version at one time. Ask for the date.
    - Your own test data tells you more than any brochure.
    - Read the exit clause before you sign.

<div class="ek-next" markdown>
[Benchmarking vendors](../10-case-studies/ekyc-benchmarking.md)
[Build or buy](../11-business-strategy/build-vs-buy.md)
[Several vendors](../05-onboarding-workflow/vendor-orchestration.md)
[Document vendors](../03-document-verification/document-verification-vendors.md)
</div>
