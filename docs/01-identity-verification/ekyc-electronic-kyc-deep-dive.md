---
description: "Most countries accept electronic identity checks, but they regulate them in different ways. Some list the exact methods."
---

# eKYC rules by country

Most countries accept electronic identity checks, but they regulate them in different ways. Some list the exact methods. Others only describe the result and leave the method to you. For the technology, start with [What is eKYC](../00-foundations/what-is-ekyc.md).

## Two styles of regulation

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Methods are listed</span><p>The rule names the permitted methods and their steps. You follow the list. India, Japan, Germany.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Results are described</span><p>The rule asks for a reasonable level of certainty. You choose the method and justify it. USA, UK, Singapore.</p></div>
</div>

## Country overview

| Country | Basis | What is accepted |
|---------|-------|------------------|
| **India** | RBI KYC Directions, 2025, one for each type of institution | Listed methods, see below |
| **USA** | CIP rule: a "reasonable belief" about the identity | Documents, data matching or both. No method is prescribed |
| **UK** | Money Laundering Regulations 2017, industry guidance (JMLSG) | Electronic verification from reliable, independent sources |
| **EU** | National laws until July 2027, then Regulation (EU) 2024/1624 | An identity document, or an e-ID at level substantial or high |
| **Germany** | Anti-money laundering act and BaFin circular 3/2017 | ID card chip, video identification, post office |
| **Singapore** | MAS Notice 626 and related guidance | Myinfo, or remote checks with extra controls |
| **Japan** | Rules under the Act on Prevention of Transfer of Criminal Proceeds | From April 2027 chip reading or the digital certificate, no more document photos |
| **UAE** | Central Bank rules | Emirates ID with digital verification |

The EU banking authorities have also drafted detailed rules on remote checks. The draft puts e-IDs first and asks firms to justify other remote methods. It was sent to the European Commission in autumn 2026 and was not yet in force in December 2026.

## India in detail

| Method | How it works | Limits |
|--------|--------------|--------|
| **Aadhaar e-KYC with biometrics** | Fingerprint, iris or face, checked by UIDAI | Only for permitted entities. Biometrics are never stored |
| **Aadhaar e-KYC with OTP** | Code sent to the registered phone | Balance up to ₹1 lakh, credits up to ₹2 lakh a year, term loans up to ₹60,000 a year, full KYC within one year |
| **Offline Aadhaar** | Signed file or Secure QR code shared by the customer | The signature must be checked |
| **Video KYC (V-CIP)** | Live call with a trained official | Counts as face to face. See [Video KYC](vkyc-video-kyc.md) |
| **Digital KYC** | An officer photographs the customer and the original ID, with location stamp | Needs an officer on site |
| **DigiLocker documents** | Digitally signed documents from the issuer | Signature must be checked |
| **Central KYC record** | Download with the KYC identifier and consent | Must be current. See [cKYC](ckyc-central-kyc.md) |

**Aadhaar is voluntary for bank customers.** The Supreme Court limited its use by private companies in 2018. A law from 2019 allows banks and some others to offer it as an option, and since 2025 further private entities can apply for permission. Always offer another ID.

## Duties that come with eKYC

### Biometric data

| Region | Main points |
|--------|-------------|
| **EU** | Special category under GDPR Article 9: explicit consent or a law that allows it, an impact assessment, and in practice an alternative for people who refuse |
| **India** | DPDP Act: clear notice, consent or another lawful ground, security, deletion when no longer needed |
| **Illinois, USA** | BIPA: written notice and consent before collection. Facebook paid $650 million in 2021 |
| **Texas, USA** | State biometric law, enforced by the attorney general. Meta agreed to pay $1.4 billion in 2024 |

### Records

| Region | Keep for |
|--------|----------|
| **India** | Five years after the relationship ends |
| **EU and UK** | Five years after the relationship ends. Some EU countries extend it |
| **USA** | Five years after the account closes for identity data |

Keep what the law asks for and delete the rest. A stored selfie video that nobody needs is only a risk.

## Match the method to the risk

There is no worldwide list of eKYC levels for banks. Decide by risk, and write the reasoning down:

- **Lower risk:** e-ID, or document and selfie, with low account limits
- **Normal risk:** document or chip, liveness, face match, one independent data source
- **Higher risk:** add chip reading, a video call or a personal meeting, and [source of funds](sof-sow-source-of-funds-wealth.md)

!!! success "Key takeaways"
    - First find out whether your regulator lists methods or describes results.
    - In India, OTP-based accounts are limited until full KYC is done.
    - EU rules are moving towards e-IDs, Japan towards chips.
    - Biometric data brings its own duties, separate from the banking rules.

<p class="ek-sources" markdown="span">**Sources:** [KYC requirements in India, December 2026](https://complead.ai/blog/kyc-requirements-in-india), [Regulation (EU) 2024/1624](https://eur-lex.europa.eu/eli/reg/2024/1624/oj), [Japan's change in 2027](https://www.biometricupdate.com/202506/japan-tightens-rules-for-remote-bank-account-openings-mandates-ic-chip-based-idv).</p>

<div class="ek-next" markdown>
[India - RBI KYC](../07-regulations-standards/rbi-kyc-master-direction.md)
[EU - AML rules](../07-regulations-standards/eu-aml-regulations.md)
[Other regions](../07-regulations-standards/regional-kyc-regulations.md)
[Privacy laws](../07-regulations-standards/global-privacy-laws-ekyc.md)
</div>
