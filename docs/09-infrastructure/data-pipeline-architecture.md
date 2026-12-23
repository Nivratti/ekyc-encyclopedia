---
description: "Every piece of eKYC data has a life: it is captured, used, kept for a while and deleted. The data pipeline organizes this life."
---

# Data pipeline

Every piece of eKYC data has a life: it is captured, used, kept for a while and deleted. The **data pipeline** organizes this life. Most teams plan the first half well and discover the second half during an audit.

## The life of a photo

<ol class="ek-flow ek-flow--numbered ek-flow--six">
<li><strong>Capture</strong>On the phone, for this session.</li>
<li><strong>Accept</strong>Check type and size, encrypt, give it an ID.</li>
<li><strong>Use</strong>Models and reviewers read it.</li>
<li><strong>Keep</strong>Evidence for the time the law requires.</li>
<li><strong>Archive</strong>Cheap storage, few rights.</li>
<li><strong>Delete</strong>Everywhere, with a record.</li>
</ol>

## Four kinds of data, four rules

| Data | Used for | Keep |
|------|----------|------|
| **Raw recordings** (video, unused tries) | The check itself, disputes | Days to weeks, unless the law asks for more |
| **Evidence** (ID photo, selfie, results) | Proof of identification | As the law requires, often five years after the relationship ends |
| **Face templates** | Duplicate search, login | As long as the purpose exists |
| **Figures without personal data** | Statistics, improvement | As long as you like |

Decide this **per country and customer type**, store it as a rule, and give each file a deletion date from the first day.

## From operation to analysis

Do not let analysts work on the production database. Send events without personal data, such as "check finished, 3.2 seconds, unclear, glare, Android", to a separate store. It answers almost every question about the business.

Photos for training models are a **separate purpose.** They need their own legal basis, an own store with few people, and a list of which photo went into which version of the data set. Otherwise you cannot fulfill a deletion request.

## Deleting properly

- A daily job deletes what is due, and reports what it deleted and what failed.
- Think of **copies:** thumbnails, caches, search indexes, face index, review tool, backups, training data, suppliers.
- A **legal hold** stops the deletion for a single case, for example during an investigation.
- Test it: take a deleted customer and try to find anything.

!!! success "Key takeaways"
    - Give every file a purpose and a deletion date.
    - Analysis works with events, not with customer photos.
    - Deletion includes copies, indexes, backups and suppliers.

<div class="ek-next" markdown>
[Image and video storage](image-video-storage.md)
[GDPR](../07-regulations-standards/gdpr-ekyc.md)
[DPDP Act](../07-regulations-standards/india-dpdp-act.md)
[Analytics](../05-onboarding-workflow/ekyc-analytics-reporting.md)
</div>
