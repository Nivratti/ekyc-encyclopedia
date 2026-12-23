---
description: "Artificial intelligence did not invent identity fraud. It made it cheaper, faster and better looking. What once needed a specialist now needs an app."
---

# AI-powered fraud

Artificial intelligence did not invent identity fraud. It made it **cheaper, faster and better looking**. What once needed a specialist now needs an app. The defense has to stop relying on "that looks real".

## What the tools do

| Tool | Used for | What it still cannot do |
|------|----------|--------------------------|
| **Live face swap** | Selfie checks, video calls | Get into a protected camera stream |
| **Generated faces** | Photos on fake IDs, profiles | Pass a live check on their own |
| **Generated documents** | Upload forms | Produce a valid signature, a chip or a register entry |
| **Cloned voices** | Phone calls to customers and call centers | Answer on a second channel |
| **Language models** | Convincing messages without mistakes, in every language | |
| **Automation** | Thousands of applications, learning which one passes | Hide the common device, network and rhythm |

The third column is the plan for the defense.

## From appearance to origin

```mermaid
graph LR
    A["Old question:<br/>does it look real?"] --> B["Gets weaker<br/>every year"]
    C["Better question:<br/>where does it come from?"] --> D["Signed data, genuine device,<br/>trusted source"]
    style B fill:#f43f5e26,stroke:#f43f5e
    style D fill:#10b98126,stroke:#10b981
```

| Move from | To |
|-----------|-----|
| Photo of an ID | [Chip](../03-document-verification/nfc-chip-reading.md), signed code, wallet, register |
| Uploaded selfie | Protected live capture with a random challenge |
| Trust in a voice | Call back on the known number, confirmation in the app |
| Judging one case | Comparing [thousands of cases](network-analysis-fraud.md) |

## Defense also uses AI

Models find [deepfakes](../02-biometrics-face/deepfake-detection.md), repeated backgrounds and unusual behavior. They need constant new examples, and they make mistakes. Use them to decide where a stronger check is needed.

## Prepare the people

- Show staff real examples of deepfake calls. Good ones cannot be recognized by looking closely.
- Set rules that do not depend on recognition: no payment on the strength of a video call alone.
- Test yourselves: let a team attack your onboarding with free tools twice a year.

!!! success "Key takeaways"
    - Assume that images and voices can be faked perfectly.
    - Check origin, signature and device instead of appearance.
    - Automation leaves traces across many cases.

<div class="ek-next" markdown>
[Deepfake detection](../02-biometrics-face/deepfake-detection.md)
[Injection attacks](../02-biometrics-face/injection-attack.md)
[AI-generated documents](../03-document-verification/synthetic-document-detection.md)
[AI arms race](../11-business-strategy/ai-arms-race-strategy.md)
</div>
