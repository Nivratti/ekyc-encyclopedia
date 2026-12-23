---
description: "There is no world ID. Passports follow one standard, driving licences follow almost none, and national ID cards lie in between."
---

# ID documents worldwide

There is no world ID. Passports follow one standard, driving licences follow almost none, and national ID cards lie in between. This page shows what to expect and where the traps are.

## The main types

| Document | Standard | Chip | Good to know |
|----------|----------|------|--------------|
| **Passport** | ICAO 9303 everywhere | In most countries | Easiest to read and verify |
| **National ID card** | ICAO size, national design | EU cards since 2021, others vary | Best choice inside one country |
| **Residence permit** | Same format across the EU | Yes in the EU | Shows the right to live there, not the nationality |
| **Driving licence** | National or per state | Rare | Common in the USA and the UK as ID |
| **Voter ID** | National | Rare | Important in India and Mexico |

## Sizes

<figure class="ek-chart" markdown>
![Three document sizes drawn to scale: TD1 85.6 by 54 mm, TD2 105 by 74 mm and TD3 125 by 88 mm](../assets/images/document-sizes-light.svg#only-light)
![Three document sizes drawn to scale: TD1 85.6 by 54 mm, TD2 105 by 74 mm and TD3 125 by 88 mm](../assets/images/document-sizes-dark.svg#only-dark)
<figcaption>The size alone already tells you which machine-readable zone to expect.</figcaption>
</figure>

## Country notes

| Country | Documents | Watch out for |
|---------|-----------|---------------|
| **India** | Aadhaar, PAN, voter ID, passport, driving licence | PAN is a tax card without address. Aadhaar exists as letter, plastic card and digital file. Mask the number when you store it |
| **USA** | Driving licence or state ID, passport | More than 50 issuers, each with several designs. The barcode on the back is not signed |
| **European Union** | ID card, passport, residence permit | Older cards without chip are still in use for some years |
| **Spain** | DNI for citizens, TIE for foreign residents | NIE is a number, not a card |
| **United Kingdom** | Passport, driving licence | No ID card. Physical residence permits were replaced by eVisas |
| **Singapore** | NRIC, FIN card | Digital IC in the Singpass app |
| **UAE** | Emirates ID | Also as a digital card in UAE PASS |
| **Nigeria** | NIN slip or card, voter card, passport | Many people have a number but no plastic card |
| **Kenya** | ID card, new Maisha card | Old and new cards in parallel |
| **Indonesia** | e-KTP | Chip cannot be read by normal apps |

## Common traps

- **Validity.** Aadhaar has no expiry date, and some older ID cards are valid for life. Your rule "must not be expired" needs an exception list.
- **Names.** One name only, very long names, different order, letters that the MRZ cannot show.
- **Dates.** 03/04/1990 is April in India and March in the USA. Other [calendars](multi-language-ocr.md#numbers-and-dates) exist too.
- **Digital versions.** A PDF or an app screen may be official, but a photo of it proves little. Verify the signature or ask the source.
- **Extensions.** Governments sometimes extend expired documents, as many did in 2020.

!!! success "Key takeaways"
    - Prefer documents with a chip or a signed code.
    - Decide per country which documents and versions you accept.
    - Build exceptions for validity, names and dates from the start.

<div class="ek-next" markdown>
[Classification](document-classification.md)
[ICAO 9303](../07-regulations-standards/icao-9303-travel-documents.md)
[Adoption by country](../00-foundations/ekyc-global-adoption.md)
[Barcodes and QR codes](barcode-qr-reading.md)
</div>
