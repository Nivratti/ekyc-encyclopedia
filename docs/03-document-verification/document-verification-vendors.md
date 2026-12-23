---
description: "Vendors differ less in marketing than in detail: which document versions they read, whether they find fakes or only read text, and where the data is processed."
---

# Document verification vendors

Vendors differ less in marketing than in detail: which document versions they read, whether they find fakes or only read text, and where the data is processed. This page sorts the types and lists the questions that show the difference.

!!! note "Examples, not recommendations"
    Names are in alphabetical order. Products and owners change, so check the current state.

## Types

| Type | What you get | Examples |
|------|--------------|----------|
| **Document specialists** | Capture, reading, chip, forgery checks. Often also on-premise | Microblink, Mitek, Regula, Resistant AI (forgery), Thales |
| **Full identity services** | Document and face in one flow | Entrust (Onfido), HyperVerge, IDfy, IDnow, Incode, Jumio, Signzy, Sumsub, Veriff |
| **Cloud text services** | Reading, no forgery check, no capture | Amazon Textract, Azure AI Document Intelligence, Google Document AI |
| **Open source** | Building blocks for reading | PaddleOCR, Tesseract, ZXing |

Cloud text services return text. They do **not** tell you whether the document is genuine.

## Questions that separate vendors

| Topic | Question |
|-------|----------|
| **Coverage** | Which versions of *these* ten documents do you support, front and back, since when? |
| **Reading** | Share of documents with all required fields correct, on phone photos? |
| **Chip** | Passive **and** chip authentication? Verified on the server? |
| **Forgery** | Which kinds of fakes are tested, with how many samples, and what is the false alarm rate? |
| **Screens and copies** | Is there a check, and how was it tested? |
| **Explanation** | Do we see the reason and the marked area? |
| **People** | Do your employees look at our customers' documents? In which country? |
| **Data** | Where is it stored, for how long, and is it used for training? |
| **Changes** | How long until a new ID design is supported? |

## A fair test

1. Collect 200 to 500 genuine photos of your own document mix, including poor ones, with permission.
2. Add at least 50 fakes of the types you worry about.
3. Hide which is which, and send the same files to every vendor.
4. Compare full-document accuracy, missed fakes and false alarms.
5. Look at every single miss together with the vendor.

With 50 fakes and none missed, the true miss rate can still be up to about 6%. See [error rates](../02-biometrics-face/biometric-performance-metrics.md#how-many-tests-are-enough).

!!! success "Key takeaways"
    - Coverage means versions, not a big total.
    - Reading and authenticity are two different products.
    - Your own photos decide the comparison.

<div class="ek-next" markdown>
[Vendor landscape](../00-foundations/ekyc-vendor-landscape.md)
[Benchmarking vendors](../10-case-studies/ekyc-benchmarking.md)
[Build or buy](../11-business-strategy/build-vs-buy.md)
[Document forensics](document-forensics-overview.md)
</div>
