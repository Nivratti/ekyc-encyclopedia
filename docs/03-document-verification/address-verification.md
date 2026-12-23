---
description: "A business often has to know where a customer lives: for the risk assessment, for letters and because the law asks for it. Addresses are harder to verify than names."
---

# Proof of address

A business often has to know where a customer lives: for the risk assessment, for letters and because the law asks for it. Addresses are harder to verify than names. They change often, every country writes them differently, and the usual proof is a simple PDF.

## Accepted evidence

| Evidence | Strength | Note |
|----------|----------|------|
| **ID with a current address** | High, when verified | Aadhaar, many European ID cards |
| **Official register or e-ID** | High | Registration offices, Myinfo, Aadhaar e-KYC |
| **Bank data shared by the customer** | Good | Open banking, account aggregator |
| **Letter from an authority** | Good | Tax notice |
| **Bank statement, utility bill** | Low to medium | Easy to edit. Usually not older than two or three months |
| **Location of the phone** | Low | Shows where the person is now, not where they live |

**India:** when the official document does not show the current address, a utility bill of at most two months, a tax receipt or a similar paper is accepted for the time being. The customer then provides an updated official document within three months.

## Checking a bill

1. Ask for the **original PDF**, not for a photo of a printout. The file structure can show [editing](digital-tampering-detection.md).
2. Compare name and address with the application.
3. Check the date and whether the issuer serves this address.
4. Test the numbers: do the items add up to the total?
5. Look for the same bill with other names in your own files.

## Comparing addresses

Exact comparison fails: "Flat 4B, MG Road" and "4-B, M.G. Rd." are the same place.

- Split the address into house, street, area, city and postal code.
- Unify abbreviations and spelling.
- Compare the **postal code and house number** strictly and the rest tolerantly.
- Use an official address list or a geocoding service to confirm that the place exists.

## When nothing is available

Millions of people have no bill in their own name: young adults, shared flats, migrants, informal settlements. Offer alternatives: a letter with a code sent to the address, a visit by an agent, a confirmation by the landlord or employer, or a product with lower limits until the proof arrives.

!!! success "Key takeaways"
    - Data from an official source beats any uploaded bill.
    - A PDF is easy to change. Treat it as weak evidence.
    - Compare addresses in parts, with tolerance.
    - Plan for customers without a bill.

<div class="ek-next" markdown>
[Check the data](document-data-verification.md)
[Digital tampering](digital-tampering-detection.md)
[India - RBI KYC](../07-regulations-standards/rbi-kyc-master-direction.md)
[Emerging markets](../11-business-strategy/ekyc-emerging-markets.md)
</div>
