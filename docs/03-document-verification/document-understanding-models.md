---
description: "OCR returns lines of text. Document understanding answers the next question: what does each line mean?"
---

# Document understanding models

OCR returns lines of text. **Document understanding** answers the next question: what does each line mean? These models look at the words, their position and the image together, the way a person does.

## Three generations

| Generation | Examples | How it works |
|------------|----------|--------------|
| **OCR plus layout model** | LayoutLM, LayoutLMv3, LiLT | Reads text and positions from OCR, then labels each word |
| **Without OCR** | Donut | Looks at the image and writes the fields directly |
| **Vision-language models** | Large general models, open and commercial | Answers questions about any image: "What is the date of birth?" |

```mermaid
graph LR
    A["Card image"] --> B["OCR:<br/>words and positions"]
    A --> C["Layout model"]
    B --> C
    C --> D["name, birth date,<br/>number, expiry"]
    D --> E["Validation"]
    style E fill:#6366f126,stroke:#6366f1
```

## Choosing a model

| Model | Languages | License of the weights | Note |
|-------|-----------|------------------------|------|
| **LayoutLMv3** | English, plus a Chinese version | Non-commercial (CC BY-NC-SA) | Often recommended, but not free for products |
| **LayoutXLM** | Many | Non-commercial (CC BY-NC-SA) | The multilingual relative |
| **LiLT** | Any, combine it with a text model of your choice | MIT | Good choice for products and mixed scripts |
| **Donut** | Depends on training | MIT | Needs many examples of your documents |

Licenses change. Read the model card before you build on it.

## Large vision-language models

They read documents they have never seen, which is valuable for rare types and for proof of address. Their weaknesses matter in eKYC:

- They **invent** unreadable characters without a warning.
- The same image can give different answers.
- They have no reliable confidence value.
- Text on the document can contain instructions for the model.
- An external service means that ID images leave your system.

Use them to **propose** values. Accept a value only when a check digit, a second reading or a register confirms it.

## How many examples do you need?

For a layout model, 50 to 200 labeled images per document type are a common start. Include poor photos. Label difficult cases by hand twice and compare, because labeling errors limit the result.

!!! success "Key takeaways"
    - Layout models help when templates no longer scale.
    - Check the license. Popular weights are not free for commercial use.
    - Vision-language models propose, rules decide.

<div class="ek-next" markdown>
[OCR pipeline](ocr-pipeline-id-documents.md)
[Foundation models](../08-ai-ml-techniques/foundation-models-ekyc.md)
[Check the data](document-data-verification.md)
[Active learning](../08-ai-ml-techniques/active-learning.md)
</div>
