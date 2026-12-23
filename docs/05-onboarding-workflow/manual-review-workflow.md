---
description: "Some cases need a person: a blurred stamp, an unusual name, a possible watchlist hit. Good review is quick, consistent and documented."
---

# Manual review

Some cases need a person: a blurred stamp, an unusual name, a possible watchlist hit. Good review is quick, consistent and documented. Bad review simply confirms what the computer said.

## The path of a case

```mermaid
graph LR
    A["Unclear case"] --> B["Queue by topic<br/>and urgency"]
    B --> D{"Reviewer<br/>decides"}
    D -->|"approve or reject"| E["Reason and code"]
    D -->|"need more"| F["Ask customer<br/>for one thing"]
    D -->|"not sure"| G["Second reviewer<br/>or specialist"]
    style E fill:#6366f126,stroke:#6366f1
```

## What the screen should show

1. **The question:** "Is the person on the selfie the holder of the ID?" and not just "please check".
2. **The evidence:** original images, zoom, both faces side by side, marked areas.
3. **The context:** device, earlier attempts, similar cases.
4. **Clear choices** with a reason from a short list and a free note.

Let the reviewer form an opinion **before** showing the score. People tend to follow a number, even when it is wrong.

## Comparing faces is harder than it looks

Tests show that untrained people make many mistakes when they compare the faces of strangers, often in one out of five pairs or more. Training, enough time and a second opinion help. Reviewers also cannot reliably recognize good deepfakes. Use tools for that and let people judge the context.

## How many people do you need?

```
reviewers = cases per day × minutes per case / productive minutes per person
```

**Example with assumed values:** 2,000 cases a day, 6 minutes each, 6.5 productive hours: 2,000 × 6 / 390 = **31 people**. Halving the number of unclear cases saves more than working faster.

## Keeping quality high

| Measure | How |
|---------|-----|
| **Hidden test cases** | Mix in cases with a known answer, including fakes |
| **Second look** | A colleague checks a small random share again |
| **Agreement** | Two people decide the same case. Discuss differences |
| **Time per case** | Very fast decisions deserve a look |
| **Learning loop** | Reasons go back to rules, models and texts |

Protect the people as well: breaks, changing tasks, no private phones in the room, only the data needed for the task.

!!! success "Key takeaways"
    - Show the question and the evidence first, the score later.
    - Measure quality with hidden test cases.
    - Every decision has a reason that someone else can follow.

<div class="ek-next" markdown>
[Decision engine](decision-engine-architecture.md)
[Error analysis](../08-ai-ml-techniques/error-analysis-ekyc.md)
[Explaining decisions](../07-regulations-standards/algorithmic-accountability.md)
[Manual to automated KYC](../10-case-studies/manual-to-automated.md)
</div>
