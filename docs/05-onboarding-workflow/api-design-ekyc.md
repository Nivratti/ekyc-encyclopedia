---
description: "A verification takes several steps and some of them are slow. A good eKYC API therefore works with sessions: create one, upload the evidence, wait for the result."
---

# API design

A verification takes several steps and some of them are slow. A good eKYC API therefore works with **sessions**: create one, upload the evidence, wait for the result.

## Endpoints

| Request | Purpose |
|---------|---------|
| `POST /v1/sessions` | Create a session with country, checks and return address |
| `POST /v1/sessions/{id}/documents` | Upload front, back or chip data |
| `POST /v1/sessions/{id}/selfie` | Upload the recording |
| `POST /v1/sessions/{id}/submit` | Start the evaluation |
| `GET /v1/sessions/{id}` | Read status and result |
| `DELETE /v1/sessions/{id}/media` | Delete images after your retention period |

Uploads come from the SDK with the session token. Everything else comes from your backend with a secret key.

## States

```mermaid
graph LR
    A["created"] --> B["collecting"]
    B --> C["processing"]
    C --> D["approved"]
    C --> E["in_review"]
    C --> F["rejected"]
    E --> D
    E --> F
    B -->|"time limit"| G["expired"]
    style D fill:#10b98126,stroke:#10b981
    style F fill:#f43f5e26,stroke:#f43f5e
    style E fill:#f59e0b26,stroke:#f59e0b
```

Keep the list short and stable. Details belong into the checks, not into new states.

## A result that is easy to use

```json
{
  "id": "ses_7Kd2",
  "status": "in_review",
  "checks": [
    { "type": "document_authenticity", "result": "pass" },
    { "type": "face_match", "result": "pass", "score": 78, "threshold": 60 },
    { "type": "liveness", "result": "unclear", "reasons": ["low_light"] },
    { "type": "sanctions", "result": "pass", "list_date": "2026-12-22" }
  ],
  "ruleset": "retail-v12",
  "completed_at": "2026-12-22T10:15:00Z"
}
```

- **Three values per check:** `pass`, `fail`, `unclear`. Two are not enough.
- **Reasons as codes** that your app can translate into helpful messages.
- **Version of rules and models,** so that you can explain the decision next year.
- **Separate endpoint for personal data,** with its own permission. Most systems only need the status.

## Rules that save trouble

| Rule | Why |
|------|-----|
| **Idempotency key** for each creating request | A repeated request after a timeout must not create two sessions |
| **Errors with a stable code** | `{"code": "document_expired"}` is better than a sentence |
| **"Not found" and "not allowed" look the same** | Otherwise attackers can guess valid IDs |
| **Rate limits per key** | One customer's mistake does not affect others |
| **Version in the path,** old version supported for at least a year | Banks need time |
| **Test mode with fixed results** | Developers can try every outcome without real IDs |

!!! success "Key takeaways"
    - Sessions, uploads, then an asynchronous result.
    - Pass, fail and unclear, each with a reason code.
    - Personal data only where it is needed.

<div class="ek-next" markdown>
[Webhooks](webhook-callback-architecture.md)
[Integration patterns](sdk-integration-patterns.md)
[Security architecture](../09-infrastructure/security-architecture.md)
[Decision engine](decision-engine-architecture.md)
</div>
