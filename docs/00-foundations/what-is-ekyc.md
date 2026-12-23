---
description: "Electronic Know Your Customer (eKYC) verifies a customer's identity digitally and usually remotely."
---

# What is eKYC?

**Electronic Know Your Customer (eKYC)** verifies a customer's identity digitally and usually remotely. Instead of visiting a branch with photocopies, the customer uses a phone, and software checks the document, the data and the person.

## The four questions eKYC answers

<div class="ek-outcomes ek-outcomes--two">
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Is the document genuine?</span><p>Look for tampering, copies and screens. Read the chip when there is one.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Is the data true?</span><p>Compare the name, date of birth and number with an official or trusted source.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Is this the right person?</span><p>Compare a selfie with the photo on the ID or in the chip.</p></div>
<div class="ek-outcome ek-outcome--info"><span class="ek-outcome__title">Is the person really there?</span><p>Rule out printed photos, screens, masks and injected video.</p></div>
</div>

A process that skips one of these questions has a gap. For example, a face match without a liveness check accepts a good photo of the victim.

## How a typical check works

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Capture</strong>The customer photographs the ID.</li>
<li><strong>Read and check</strong>Software reads the text, codes or chip and looks for signs of fraud.</li>
<li><strong>Selfie</strong>Liveness is checked and the face is compared.</li>
<li><strong>Look up</strong>Data is compared with registers, sanctions lists and risk signals.</li>
<li><strong>Decide</strong>Approve, reject or send to a person.</li>
</ol>

The [end-to-end flow](ekyc-end-to-end-flow.md) explains each step.

## Types of eKYC

| Type | How it works | Strong because | Watch out for |
|------|--------------|----------------|---------------|
| **Document and selfie** | Photo of an ID plus a live selfie | Works with almost any ID and phone | Forged documents, poor photos |
| **Government e-ID or database** | Aadhaar e-KYC in India, Singpass Myinfo in Singapore | Data comes from the source | Only for people in that system, and only for permitted users |
| **NFC chip** | The phone reads the chip in a passport or ID card | Data is digitally signed, very hard to forge | Needs an NFC phone and a chip document |
| **Video KYC** | A trained official talks to the customer on a live call | Accepted where the law wants a person involved | Staff cost, waiting time, deepfakes |
| **Identity wallet** | The customer shares a verified credential | Fast, shares only what is needed | New: EU wallets are only starting |

Many products combine types, for example chip reading first and document photos as a fallback.

## The technology behind it

| Layer | What it does | Read more |
|-------|--------------|-----------|
| Capture | Guides the camera and checks image quality | [Document capture](../03-document-verification/document-capture-quality.md) |
| Reading | OCR, MRZ, barcodes and chips | [OCR pipeline](../03-document-verification/ocr-pipeline-id-documents.md) |
| Document checks | Finds edits, copies and screens | [Document forensics](../03-document-verification/document-forensics-overview.md) |
| Face match | Compares the selfie with the ID photo | [Matching and thresholds](../02-biometrics-face/face-matching-thresholds.md) |
| Liveness | Finds photos, screens and masks | [Face liveness](../02-biometrics-face/face-liveness-detection-overview.md) |
| Capture integrity | Finds virtual cameras and injected video | [Injection attacks](../02-biometrics-face/injection-attack.md) |
| Screening and risk | Sanctions, PEPs, device and behavior | [Risk scoring](../06-fraud-risk/risk-scoring-engines.md) |

## Limits

- **No check is perfect.** Every threshold trades false accepts against false rejects.
- **Attackers adapt.** Deepfakes and injected video need separate defenses from printed photos.
- **Not everyone can use it.** People without a smartphone, a readable ID or a steady hand need another way.
- **Rules differ.** A method accepted in one country may not be enough in another. See [eKYC rules by country](../01-identity-verification/ekyc-electronic-kyc-deep-dive.md).

!!! success "Key takeaways"
    - eKYC has to prove four things: a genuine document, true data, the right person and a live person.
    - Reading a chip or a government source is stronger than reading a photo.
    - A human review path and an offline alternative are part of a good design, not an afterthought.

<div class="ek-next" markdown>
[KYC vs eKYC](kyc-vs-ekyc.md)
[End-to-end flow](ekyc-end-to-end-flow.md)
[Challenges and limits](ekyc-challenges-and-limitations.md)
[India Stack](../04-digital-identity/india-stack.md)
</div>
