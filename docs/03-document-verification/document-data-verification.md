---
description: "After reading a document you have text. Now you need to know whether it is true."
---

# Check the data

After reading a document you have text. Now you need to know whether it is **true**. A perfect picture of an invented number is still invented, and only an independent source can tell.

## From weak to strong evidence

| Check | Finds | Does not find |
|-------|-------|---------------|
| **Format and check digit** | Typing and reading errors | Any forger who knows the rule |
| **Agreement inside the document** (print, MRZ, barcode, chip) | Careless edits | A consistent fake |
| **Expiry date** | Old documents | Stolen but valid ones |
| **Digital signature** (chip, signed QR code) | Every change of the data | Use by another person |
| **Official register** | Numbers that do not exist or belong to someone else | Use by another person |

The last two still need a [face match with liveness](../02-biometrics-face/face-biometrics-in-ekyc.md). Data can be real and stolen at the same time.

## Official sources

| Country | Source | Answers |
|---------|--------|---------|
| **India** | Aadhaar **authentication** | Yes or no |
| **India** | Aadhaar **e-KYC** | Name, birth date, address, photo, with consent |
| **India** | PAN verification | Whether number, name and birth date fit |
| **India** | Driving licence and vehicle database | Licence details and validity |
| **India** | DigiLocker | Signed documents from the issuer |
| **USA** | AAMVA licence verification | Match or no match with the issuing state |
| **USA** | Social Security eCBSV | Whether name, number and birth date fit, with written consent |
| **Australia** | Document Verification Service | Match or no match |
| **Singapore** | Myinfo | Verified personal data with consent |
| **Brazil** | Serpro Datavalid | Data and face match with government records |

Access always needs a contract, a purpose and usually the customer's consent. Many countries offer no access for private companies at all.

## Comparing names

Exact comparison rejects too many honest people. Use rules:

1. Remove titles, extra spaces and accents, and use capital letters.
2. Compare word by word, in any order.
3. Accept initials for full names: R KUMAR and RAJESH KUMAR.
4. Accept small differences in long names, none in very short ones.
5. Send the rest to a person, and record the decision.

Birth date and number have to match exactly.

## Example: a format check for Aadhaar numbers

```python
D = [[0,1,2,3,4,5,6,7,8,9],[1,2,3,4,0,6,7,8,9,5],[2,3,4,0,1,7,8,9,5,6],[3,4,0,1,2,8,9,5,6,7],[4,0,1,2,3,9,5,6,7,8],
     [5,9,8,7,6,0,4,3,2,1],[6,5,9,8,7,1,0,4,3,2],[7,6,5,9,8,2,1,0,4,3],[8,7,6,5,9,3,2,1,0,4],[9,8,7,6,5,4,3,2,1,0]]
P = [[0,1,2,3,4,5,6,7,8,9],[1,5,7,6,2,8,3,0,9,4],[5,8,0,3,7,9,6,1,4,2],[8,9,1,6,0,4,3,5,2,7],
     [9,4,5,3,1,2,6,8,7,0],[4,2,8,6,5,7,3,9,0,1],[2,7,9,3,8,0,6,4,1,5],[7,0,4,6,9,1,3,2,5,8]]

def looks_like_aadhaar(number):
    """12 digits, does not start with 0 or 1, valid Verhoeff check digit."""
    digits = number.replace(" ", "")
    if len(digits) != 12 or not digits.isdigit() or digits[0] in "01":
        return False
    check = 0
    for i, digit in enumerate(reversed(digits)):
        check = D[check][P[i % 8][int(digit)]]
    return check == 0
```

It catches every single wrong digit and every pair of swapped neighbors. It does **not** prove that the number was issued. Never store the full number unless you are permitted to. Keep the last four digits.

## When a source is down

Decide in advance: wait, continue with limits, or use another source. Record that the check is still open and repeat it automatically. An error message is not a "no match".

!!! success "Key takeaways"
    - Format, agreement, signature, register: each step is stronger.
    - A match proves that the data exists, not who is holding the phone.
    - Use tolerant rules for names, strict ones for numbers and dates.

<div class="ek-next" markdown>
[NFC chips](nfc-chip-reading.md)
[Barcodes and QR codes](barcode-qr-reading.md)
[India Stack](../04-digital-identity/india-stack.md)
[Synthetic identities](../06-fraud-risk/synthetic-identity-fraud.md)
</div>
