---
description: "Many documents carry a code that holds the same data as the print. Reading it is faster and more accurate than OCR."
---

# Barcodes and QR codes

Many documents carry a code that holds the same data as the print. Reading it is faster and more accurate than OCR. The key question is whether the code is **signed**: only then does it prove anything.

## Signed or not?

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--ok"><span class="ek-outcome__title">Signed</span><p>The issuer adds a digital signature. Any change of the data is detected, even offline. Example: Aadhaar Secure QR code, visa seals from ICAO.</p></div>
<div class="ek-outcome ek-outcome--warn"><span class="ek-outcome__title">Not signed</span><p>The code only repeats the data. Anyone can create a correct one with free software. Example: the barcode on US driving licences.</p></div>
</div>

An unsigned code is still useful. Careless forgers change the print and forget the code, so compare both.

## Codes you will meet

| Code | Found on | Content |
|------|----------|---------|
| **PDF417** | US and Canadian driving licences | Name, birth date, address, licence number in AAMVA format. Not signed |
| **QR code** | Aadhaar, many newer IDs, PDF certificates | Signed data or a web link |
| **Data Matrix, Aztec** | Some European documents and permits | Different per country |
| **Digital seal (VDS)** | Visas, some permits and certificates | Data with signature, ICAO standard |
| **Code 128, Code 39** | Older cards | Usually only the document number |

## The Aadhaar Secure QR code

The large QR code on Aadhaar letters, cards and PDF files contains **compressed binary data with a signature of UIDAI**, and not plain XML as often stated.

<ol class="ek-flow ek-flow--numbered">
<li><strong>Scan</strong>The code contains one very long number.</li>
<li><strong>Unpack</strong>Convert it to bytes and decompress.</li>
<li><strong>Verify</strong>Check the signature with UIDAI's public certificate.</li>
<li><strong>Use</strong>Name, birth date, gender, address, photo, last four digits.</li>
</ol>

- The **photo** in the code is small, but genuine. Use it for the face match, or compare it with the printed photo.
- The full Aadhaar number is **not** included.
- Old small QR codes contain unsigned text. Do not accept them as proof.
- **Offline e-KYC** is something different: a signed XML file in a protected ZIP archive that the customer downloads.
- Since December 2025 UIDAI also issues a **verifiable credential** through the Aadhaar app.

## Reading codes from photos

- Large QR codes need a sharp, close photo. Ask for a separate picture of the code.
- Use a decoder made for camera images. ZXing, ML Kit and Apple Vision are common choices.
- **Do not open web links** from a code automatically. A fake document can lead to a fake verification page. Check that the address belongs to the real issuer, and query it from your server.

!!! success "Key takeaways"
    - A signature turns a code into proof. Without it the code is only a copy.
    - Compare code, print and MRZ in every case.
    - The Aadhaar Secure QR code is signed binary data and works offline.

<div class="ek-next" markdown>
[MRZ](mrz-parsing.md)
[NFC chips](nfc-chip-reading.md)
[India Stack](../04-digital-identity/india-stack.md)
[Check the data](document-data-verification.md)
</div>
