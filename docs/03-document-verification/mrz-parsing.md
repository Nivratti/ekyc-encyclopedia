---
description: "The MRZ is the block of letters, digits and < signs at the bottom of a passport or on the back of an ID card."
---

# MRZ - the machine-readable zone

The **MRZ** is the block of letters, digits and `<` signs at the bottom of a passport or on the back of an ID card. It follows [ICAO 9303](../07-regulations-standards/icao-9303-travel-documents.md), uses one fixed font and contains check digits. It is the easiest and most reliable printed text on a document.

## Three layouts

| Format | Lines | Characters per line | Used on |
|--------|-------|---------------------|---------|
| **TD1** | 3 | 30 | ID cards, residence permits |
| **TD2** | 2 | 36 | Some older ID cards |
| **TD3** | 2 | 44 | Passports |
| **MRV-A, MRV-B** | 2 | 44 or 36 | Visas |

## A passport MRZ, field by field

This is the official specimen from ICAO, with the invented country Utopia (UTO).

<div class="ek-mrz">
<span class="ek-m7">P&lt;</span><span class="ek-m1">UTO</span><span class="ek-m2">ERIKSSON&lt;&lt;ANNA&lt;MARIA&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;</span><br>
<span class="ek-m3">L898902C3</span><span class="ek-m7">6</span><span class="ek-m1">UTO</span><span class="ek-m4">740812</span><span class="ek-m7">2</span><span class="ek-m5">F</span><span class="ek-m6">120415</span><span class="ek-m7">9</span>ZE184226B&lt;&lt;&lt;&lt;&lt;<span class="ek-m7">1</span><span class="ek-m7">0</span>
</div>

| Field | Line and position | Value | Check digit |
|-------|-------------------|-------|-------------|
| <span class="ek-key ek-m7">Document type</span> | 1, 1–2 | P | |
| <span class="ek-key ek-m1">Issuing country</span> | 1, 3–5 | UTO | |
| <span class="ek-key ek-m2">Name</span> | 1, 6–44 | ERIKSSON, ANNA MARIA | |
| <span class="ek-key ek-m3">Document number</span> | 2, 1–9 | L898902C3 | position 10 |
| <span class="ek-key ek-m1">Nationality</span> | 2, 11–13 | UTO | |
| <span class="ek-key ek-m4">Date of birth</span> | 2, 14–19 | 12 August 1974 | position 20 |
| <span class="ek-key ek-m5">Sex</span> | 2, 21 | F | |
| <span class="ek-key ek-m6">Expiry date</span> | 2, 22–27 | 15 April 2012 | position 28 |
| Optional data | 2, 29–42 | ZE184226B | position 43 |
| Overall check | 2, 44 | | over positions 1–10, 14–20 and 22–43 |

## The check digit

Multiply each character by 7, 3, 1, 7, 3, 1 and so on, add everything, and keep the last digit. Digits count as themselves, A is 10, B is 11, up to Z with 35, and `<` is 0.

For `L898902C3`: 21·7 + 8·3 + 9·1 + 8·7 + 9·3 + 0·1 + 2·7 + 12·3 + 3·1 = **316**, so the check digit is **6**.

```python
def check_digit(text):
    """ICAO 9303: digits keep their value, A = 10 to Z = 35, '<' = 0."""
    total = 0
    for i, char in enumerate(text):
        if char.isdigit():
            value = int(char)
        else:
            value = 0 if char == "<" else ord(char) - 55
        total += value * (7, 3, 1)[i % 3]
    return str(total % 10)

def parse_passport(line1, line2):
    """Read the two lines of a TD3 machine-readable zone."""
    if len(line1) != 44 or len(line2) != 44:
        raise ValueError("A passport MRZ has two lines of 44 characters")

    surname, _, given_names = line1[5:].partition("<<")
    optional = line2[28:42]
    checks = {
        "number": line2[9] == check_digit(line2[0:9]),
        "birth": line2[19] == check_digit(line2[13:19]),
        "expiry": line2[27] == check_digit(line2[21:27]),
        # An empty optional field may have '<' instead of a check digit.
        "optional": line2[42] == check_digit(optional)
        or (line2[42] == "<" and not optional.strip("<")),
        "all": line2[43] == check_digit(line2[0:10] + line2[13:20] + line2[21:43]),
    }
    return {
        "issuer": line1[2:5].rstrip("<"),
        "surname": surname.replace("<", " ").strip(),
        "given_names": given_names.replace("<", " ").strip(),
        "number": line2[0:9].rstrip("<"),
        "nationality": line2[10:13].rstrip("<"),
        "birth": line2[13:19],
        "sex": line2[20],
        "expiry": line2[21:27],
        "checks": checks,
    }
```

## Reading it reliably

- **Fix confusable characters by position.** Birth and expiry dates contain only digits, so O means 0, I means 1, B means 8.
- **Try again with another frame** when a check digit fails. Do not repair by guessing until it fits.
- **Dates have two-digit years.** An expiry date lies in the future or recent past. A birth year greater than the current one belongs to the last century.
- **Long document numbers** on ID cards can continue in the optional field. A `<` in place of the check digit shows it.
- **Names can be shortened** when they do not fit, and accents are replaced: Ü becomes UE.

!!! warning "A correct check digit does not mean a genuine document"
    The formula is public. Every online generator can produce a valid MRZ. The check digits find **reading errors**. Against forgery you need the [chip](nfc-chip-reading.md), a register or [forensics](document-forensics-overview.md), and you should compare the MRZ with the printed fields and the barcode.

!!! success "Key takeaways"
    - Read the MRZ first. It has a fixed font and check digits.
    - Positions decide whether a character is a letter or a digit.
    - It proves correct reading, not authenticity.

<div class="ek-next" markdown>
[NFC chips](nfc-chip-reading.md)
[ICAO 9303](../07-regulations-standards/icao-9303-travel-documents.md)
[Barcodes and QR codes](barcode-qr-reading.md)
[Check the data](document-data-verification.md)
</div>
