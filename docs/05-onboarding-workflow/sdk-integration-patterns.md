---
description: "There are four common ways to add identity checks to a product. They trade control against effort and security."
---

# Integration patterns

There are four common ways to add identity checks to a product. They trade control against effort and security.

## Compared

| Pattern | What you build | Security of the capture | Effort | Choose it when |
|---------|----------------|-------------------------|--------|----------------|
| **Native SDK** | Call the SDK inside your app | Best | Medium | You have an app and real risk |
| **Hosted page** | Send the user to the provider's page and back | Good, limited by the browser | Low | You want to start quickly, or only have a website |
| **Embedded web component** | Load the capture inside your page | Browser limits, plus your page's own weaknesses | Low to medium | The look of your site matters |
| **API only** | Build camera, guidance and protection yourself | As good as your own work, often **weak** | High | You have a specialized team, or images come from a controlled device |

!!! warning "API only accepts whatever it is sent"
    An endpoint that takes any image is open to [injection](../02-biometrics-face/injection-attack.md). Use it only behind devices you control, such as a branch scanner.

A **web view** inside an app is a mix: quick to build, but with browser limits. If you have an app anyway, use the native SDK.

## The flow is always the same

```mermaid
sequenceDiagram
    participant U as User
    participant A as Your app
    participant B as Your backend
    participant K as eKYC service
    U->>A: Start
    A->>B: Start verification
    B->>K: Create session<br/>(secret key)
    K-->>B: Session ID and<br/>short-lived token
    B-->>A: Token
    A->>K: SDK captures and uploads
    K-->>B: Notice: finished
    B->>K: Fetch the result<br/>(secret key)
    K-->>B: Result
    B-->>A: Next step
```

**Your backend reads the result from the service.** Never accept "approved" from the app or from the address of the page the user returns to. Both can be changed by the user.

## Checklist before launch

- Secret key only on the backend
- Token valid for one session and a few minutes
- Webhook signature checked, see [webhooks](webhook-callback-architecture.md)
- Behavior tested for: user closes the app, loses the network, returns the next day
- Camera permission explained before the system asks
- One phone from each price class tested

!!! success "Key takeaways"
    - Native SDK for risk, hosted page for speed.
    - Results travel from server to server.
    - Test interruptions, not only the perfect path.

<div class="ek-next" markdown>
[SDK architecture](ekyc-sdk-architecture.md)
[API design](api-design-ekyc.md)
[Webhooks](webhook-callback-architecture.md)
[Channels](multi-channel-onboarding.md)
</div>
