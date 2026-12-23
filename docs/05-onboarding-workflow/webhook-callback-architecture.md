---
description: "A webhook is a message from the eKYC service to your backend: \"session finished\". It saves you from asking every few seconds."
---

# Webhooks

A **webhook** is a message from the eKYC service to your backend: "session finished". It saves you from asking every few seconds. It is also a door from the internet into your system, so it needs a lock.

## The safe pattern

```mermaid
sequenceDiagram
    participant K as eKYC service
    participant B as Your backend
    participant Q as Your queue
    K->>B: "Session ses_7Kd2 finished" with signature
    B->>B: Check signature and time
    B->>Q: Store the event
    B-->>K: 200 OK within a few seconds
    Q->>B: Process later
    B->>K: Fetch the full result
    K-->>B: Result
```

**The message contains only an ID and an event type.** Names, birth dates or document numbers do not belong in it, because webhooks end up in logs. The details are fetched with your secret key.

```json
{
  "event_id": "evt_91c4",
  "type": "session.completed",
  "session_id": "ses_7Kd2",
  "created_at": "2026-12-22T10:15:02Z"
}
```

## Check the signature

```python
import hashlib
import hmac
import time

MAX_AGE = 300            # seconds

def is_valid(body: bytes, timestamp: str, signature: str, secret: bytes) -> bool:
    """body is the raw request body, before any JSON parsing."""
    if not timestamp.isdigit() or abs(time.time() - int(timestamp)) > MAX_AGE:
        return False                                  # old message sent again
    signed = timestamp.encode() + b"." + body
    expected = hmac.new(secret, signed, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)   # constant-time comparison
```

Three details matter: use the **raw** body, include the **time** in the signature, and compare in **constant time**.

## Things that will happen

| Situation | What to do |
|-----------|------------|
| **The same event twice** | Remember `event_id` and ignore repetitions |
| **Wrong order** | Do not trust the order. Fetch the current state |
| **Your server is down** | The service repeats with growing pauses, for example over 24 hours |
| **A message is lost** | Ask for the status of open sessions once an hour |
| **Slow processing** | Answer first, work afterwards |
| **A new secret** | Accept old and new for a short time |

For providers: show every delivery with status and time, let customers send an event again, and stop with a warning after many failures.

!!! success "Key takeaways"
    - Small message, signed, without personal data.
    - Answer fast, process later, expect duplicates.
    - Fetch the result yourself instead of trusting the message.

<div class="ek-next" markdown>
[API design](api-design-ekyc.md)
[Integration patterns](sdk-integration-patterns.md)
[Security architecture](../09-infrastructure/security-architecture.md)
</div>
