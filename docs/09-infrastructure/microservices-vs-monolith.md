---
description: "Should an eKYC system be one application or many small services?"
---

# Microservices or monolith

Should an eKYC system be one application or many small services? For most teams the best answer is in between: **one well-ordered application, plus separate services for the models.**

## Three shapes

| | One application | One application and model services | Many services |
|---|-----------------|------------------------------------|---------------|
| **Team** | Up to about ten people | Up to several teams | Many independent teams |
| **Deployment** | One step | Two or three steps | Automation is mandatory |
| **Graphics cards** | Everything runs on expensive machines | Only the models do | Only the models do |
| **Finding errors** | Easy | Easy | Needs tracing across services |
| **Typical mistake** | Everything grows together | Interface changes without notice | A distributed tangle |

```mermaid
graph LR
    A["Main application<br/>API, sessions, rules,<br/>adapters, review"] --> B["Face models"]
    A --> C["Document models"]
    A --> D[("Database, queue,<br/>photo storage")]
    style A fill:#6366f126,stroke:#6366f1
```

## Good reasons to split

- The part needs **other hardware**, such as graphics cards
- It must be **protected more strictly**, such as the store of face templates
- It **scales differently** by a large factor
- **Another team** owns it and releases on its own schedule
- It has another **language or license**

"Modern architecture" is not one of them. Each split replaces a function call by a network call, which can be slow, fail or arrive twice.

## Before you split

1. Draw the border inside the application first: own module, own tables, one interface.
2. Move it out only when it has been stable for a few months.
3. Give each service its own data. Two services writing to one table are still one application.
4. Set time limits, repeats and a plan for failure for every call.
5. Trace a session through all services with one ID.

!!! success "Key takeaways"
    - Separate the models first. It is almost always worth it.
    - Split because of hardware, protection or teams.
    - Borders in the code cost little and keep all options open.

<div class="ek-next" markdown>
[System architecture](ekyc-system-architecture.md)
[Model serving](../08-ai-ml-techniques/model-serving-architecture.md)
[Multi-tenancy](multi-tenant-architecture.md)
</div>
