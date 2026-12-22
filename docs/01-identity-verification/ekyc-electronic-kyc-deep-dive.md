# eKYC — Electronic KYC (regulatory deep dive)

This article focuses on the **regulatory and compliance aspects** of eKYC — how different jurisdictions legally define it, what's permissible, what's restricted, and the specific compliance obligations that come with performing identity verification digitally. For the technical overview, see [What is eKYC (Foundations)](../00-foundations/what-is-ekyc.md).

## Legal status of eKYC by jurisdiction

### Where eKYC is legally equivalent to in-person KYC

| Jurisdiction | Legal Basis | Conditions |
|-------------|------------|------------|
| **India** | RBI Master Direction on KYC (2016, amended) | Aadhaar-based, V-KYC, or digital KYC with OVD |
| **Singapore** | MAS Notice 626/824 | MyInfo-based or non-face-to-face with enhanced controls |
| **Estonia** | eIDAS + national law | eID/Smart-ID authentication accepted |
| **Germany** | BaFin Circular, GwG | VideoIdent or eID accepted |
| **UK** | MLR 2017 + JMLSG Guidance | Electronic verification accepted with risk-based approach |
| **UAE** | CBUAE regulations | Emirates ID + biometric accepted |
| **USA** | BSA/CIP (no explicit eKYC framework) | "Reasonable belief" of identity — method not prescribed |
| **EU (broad)** | 5AMLD/6AMLD + member state law | Remote identification accepted under conditions |

### Where eKYC is restricted or conditional

| Jurisdiction | Restriction |
|-------------|-------------|
| **Japan** | eKYC accepted but specific methods prescribed (photo ID + selfie, NFC, etc.) |
| **China** | Face recognition mandatory for financial accounts, subject to PIPL data protection |
| **Brazil** | BCB allows digital, but specific biometric requirements being developed |
| **Some African countries** | No formal eKYC framework yet — in-person remains default |

## eKYC regulatory models

```mermaid
graph TD
    A[eKYC Regulatory Models] --> B[Prescriptive<br/>Specific methods mandated]
    A --> C[Principles-Based<br/>Outcome-focused, method-agnostic]
    A --> D[Hybrid<br/>Principles + approved methods]

    B --> B1["India: Aadhaar OTP/Biometric,<br/>V-KYC with specific rules"]
    B --> B2["Germany: VideoIdent with<br/>specific agent requirements"]
    B --> B3["Japan: Prescribed photo ID<br/>methods in JFSA rules"]

    C --> C1["USA: 'Reasonable belief'<br/>of identity — any method"]
    C --> C2["UK: Risk-based, flexible<br/>methods with JMLSG guidance"]

    D --> D1["EU: Risk-based approach<br/>+ qualified trust services"]
    D --> D2["Singapore: Principles +<br/>MyInfo approved method"]

    style B fill:#f43f5e26,stroke:#f43f5e
    style C fill:#10b98126,stroke:#10b981
    style D fill:#f59e0b26,stroke:#f59e0b
```

## India's eKYC regulatory framework (detailed)

India has the most detailed eKYC regulatory framework globally:

### Accepted eKYC methods under RBI

| Method | Legal Basis | Requirements | Assurance Level |
|--------|-----------|--------------|-----------------|
| **Aadhaar OTP** | Section 11A of PML Act | Customer consent, OTP on registered mobile | Medium |
| **Aadhaar Biometric** | Section 11A of PML Act | Fingerprint/iris scan at certified device | High |
| **Offline Aadhaar (XML)** | RBI circular 2019 | Downloaded XML with QR + digital signature | Medium |
| **Video KYC (V-KYC)** | RBI Master Direction Jan 2020 | Live video, trained agent, geo-tagging, recording | High |
| **Digital KYC (DigiLocker)** | RBI Master Direction | DigiLocker-fetched documents accepted as OVDs | Medium |
| **cKYC download** | RBI Master Direction | Download verified KYC from central registry | High |
| **OVD-based digital** | RBI Master Direction 2023 | Photo of OVD + live selfie + verification | Medium |

### V-KYC specific requirements (RBI)

| Requirement | Details |
|-------------|---------|
| **Agent** | Must be trained bank/RE official |
| **Video** | Live, real-time video call (not pre-recorded) |
| **Recording** | Entire session must be recorded and stored |
| **Geo-tagging** | GPS coordinates of customer captured |
| **Document display** | Customer must display original documents on camera |
| **OTP** | Aadhaar OTP verified during call |
| **Face match** | Live face matched with ID photo (AI-assisted) |
| **Randomized questions** | Agent asks random verification questions |
| **Bandwidth** | Minimum video quality must be maintained |
| **Audit trail** | Complete log with timestamps |

### Post-Supreme Court Aadhaar ruling (2018)

The landmark Puttaswamy judgment impacted eKYC:

| Before Ruling | After Ruling |
|--------------|-------------|
| Aadhaar mandatory for bank accounts | Aadhaar voluntary for banks (but most popular method) |
| Private entities could use Aadhaar freely | Private use requires specific authorization |
| Biometric sharing with banks | Only yes/no response shared (not raw biometrics) |
| Banks stored Aadhaar data | Restrictions on Aadhaar data storage |

## Compliance obligations for eKYC providers

### Data protection

| Obligation | GDPR (EU) | DPDP Act (India) | CCPA (US) |
|-----------|-----------|-------------------|-----------|
| **Consent** | Explicit consent for biometrics | Purpose-specific consent | Notice at collection |
| **Data minimization** | Collect only what's needed | Collect only for stated purpose | — |
| **Storage limitation** | Delete when purpose fulfilled | Retain only as long as needed | Consumer right to delete |
| **Data portability** | Right to receive data | — | Right to know data collected |
| **DPIA** | Required for biometric processing | — | — |
| **Breach notification** | 72 hours to DPA | Notify DPB without delay | "Expedient" notification |
| **Cross-border transfer** | Adequacy decision or SCCs | Restrictions being finalized | — |

### Biometric data — Special considerations

!!! warning "Biometrics = High Sensitivity"
    Under GDPR, biometric data is a **"special category"** requiring:

    - **Explicit consent** (not just legitimate interest)
    - **Data Protection Impact Assessment (DPIA)** before processing
    - **Purpose limitation** — cannot reuse for other purposes
    - **Enhanced security** — encryption, access controls, pseudonymization
    - **No mandatory processing** — user must have alternative options

    In the US, **BIPA (Illinois Biometric Information Privacy Act)** requires informed consent and has generated billions in class-action settlements (Meta: $1.4B, Google, TikTok).

### Audit & record requirements

| Jurisdiction | What Must Be Stored | Retention | Accessibility |
|-------------|-------------------|-----------|---------------|
| **India (RBI)** | KYC records, verification results, V-KYC recordings | 5 years post-relationship | Must be available for RBI inspection |
| **EU (AMLD)** | CDD documentation, copies/references of ID, transaction records | 5 years (extendable to 10) | Available for FIU/supervisory requests |
| **USA (BSA)** | CIP records, SARs, CTRs | 5 years | Available for FinCEN/examiner review |

## eKYC acceptance levels

Different activities may require different eKYC assurance levels:

```mermaid
graph TD
    A[eKYC Assurance Levels] --> B[Level 1: Basic<br/>Low-risk, low-value]
    A --> C[Level 2: Standard<br/>Normal accounts]
    A --> D[Level 3: Enhanced<br/>High-value, high-risk]

    B --> B1["Methods: Database check, OTP<br/>Use: Prepaid wallets < $200, basic SIM"]
    C --> C1["Methods: Document + selfie + liveness<br/>Use: Bank accounts, lending, insurance"]
    D --> D1["Methods: V-KYC, NFC, or in-person<br/>Use: Private banking, large loans, PEPs"]

    style B fill:#10b98126,stroke:#10b981
    style C fill:#6366f126,stroke:#6366f1
    style D fill:#0ea5e926,stroke:#0ea5e9
```

!!! success "Key takeaways"
    - **eKYC's legal status varies significantly** — from fully equivalent (India, Singapore, UK) to conditionally accepted (Japan, Brazil)
    - **India has the most detailed eKYC regulations** — 7+ accepted methods, specific V-KYC requirements, cKYC mandate
    - **Biometric data triggers special compliance obligations** — GDPR special category, BIPA consent, DPIA requirements
    - **Record-keeping is non-negotiable** — 5+ years of storage with accessibility for regulators
    - **The trend is toward acceptance** — regulators globally are moving from restricting eKYC to actively enabling it
    - **Data protection and AML are often in tension** — eKYC providers must navigate both simultaneously

<div class="ek-next" markdown>
[KYC Deep Dive](kyc-know-your-customer.md)
[Video KYC (V-KYC)](vkyc-video-kyc.md)
[What is eKYC (Foundations)](../00-foundations/what-is-ekyc.md)
[GDPR and eKYC](../07-regulations-standards/gdpr-ekyc.md)
[DPDP Act India](../07-regulations-standards/india-dpdp-act.md)
[RBI KYC Master Direction](../07-regulations-standards/rbi-kyc-master-direction.md)
</div>
