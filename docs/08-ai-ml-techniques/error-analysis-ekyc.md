---
description: "An accuracy number tells you that something is wrong. Error analysis tells you what."
---

# Error analysis

An accuracy number tells you that something is wrong. **Error analysis** tells you what. Looking at a hundred wrong cases for two hours is often worth more than a week of training.

## The process

<ol class="ek-flow ek-flow--numbered">
<li><strong>Collect</strong>100 to 200 errors, chosen at random, both kinds.</li>
<li><strong>Look</strong>One by one, with the original image.</li>
<li><strong>Name the cause</strong>One main cause per case.</li>
<li><strong>Count</strong>Which cause appears most, and which costs most?</li>
<li><strong>Fix one</strong>Then measure again.</li>
</ol>

## Causes worth separating

| Cause | Example | Who can fix it |
|-------|---------|----------------|
| **Capture** | Glare, blur, cut off | App |
| **Preprocessing** | Wrong rotation, wrong color order | Engineering |
| **Wrong label** | The "error" was right | Labeling |
| **Not in the training data** | New card design, new mask | Data |
| **Really hard** | Twins, 20-year-old photo | Another method |
| **Rule or threshold** | Model fine, limit wrong | Product |
| **Attack** | Something new | Security |

In a first analysis a surprising share usually belongs to preprocessing and wrong labels. Both are cheap to fix.

## An example

| Cause of false rejections | Share | Effort |
|---------------------------|-------|--------|
| Glare on the ID photo | 34% | Small: better hint in the app |
| Old ID design | 22% | Medium: 200 new examples |
| Wrong label | 15% | Small |
| Beard since the ID photo | 12% | Large |
| Other | 17% | |

(Invented numbers.) The team wanted a larger face model. The table shows that a hint in the app brings more.

## Do not forget the silent errors

False rejections complain, false acceptances do not. Look for them actively: check a random share of **approved** cases, look at accounts that later became fraud, and test with your own fakes.

!!! success "Key takeaways"
    - Look at real cases before you change the model.
    - Sort by cause, then by cost and effort.
    - Search actively for wrong approvals.

<div class="ek-next" markdown>
[Evaluation method](evaluation-methodology.md)
[Manual review](../05-onboarding-workflow/manual-review-workflow.md)
[Active learning](active-learning.md)
[Explainable AI](explainable-ai-ekyc.md)
</div>
