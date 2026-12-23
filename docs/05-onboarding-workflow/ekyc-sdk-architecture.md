---
description: "An eKYC SDK is the part of the product that lives inside the customer's app or website."
---

# SDK architecture

An **eKYC SDK** is the part of the product that lives inside the customer's app or website. It opens the camera, guides the user, protects the recording and sends it to the server. It does not decide anything, because it runs on a device you do not control.

## The parts

```mermaid
graph TD
    subgraph P["On the phone"]
        A["Camera"] --> B["Live checks:<br/>face, card, blur, light"]
        B --> C["Guidance<br/>on the screen"]
        B --> D["Recording for<br/>this session"]
        E["Device and app<br/>integrity"] --> D
    end
    subgraph S["On the server"]
        F["Verify session<br/>and signature"] --> G["Document, liveness,<br/>face match, decision"]
    end
    P -->|"signed and encrypted"| S
```

| Part | Task |
|------|------|
| **Camera** | Right resolution, focus and exposure, automatic capture |
| **Live checks** | Small models that say "closer", "more light", "one face only" |
| **User interface** | Text, colors, languages, voice guidance. Adjustable to the customer's brand |
| **Session** | Short-lived token, random challenge from the server, time limit |
| **Integrity** | Signals about emulator, root, virtual camera, changed app |
| **Transport** | Encryption, retry after a lost connection, small files |

## Platforms compared

| | iOS | Android | Browser |
|---|-----|---------|---------|
| **Camera control** | Very good | Good, differs by phone | Limited |
| **Proof of a genuine app** | App Attest | Play Integrity | None |
| **Virtual camera** | Difficult without jailbreak | Possible on rooted phones and emulators | **Easy on computers** |
| **Chip reading (NFC)** | Yes | Yes | No |
| **Local models** | Core ML, LiteRT, ONNX | LiteRT, ONNX | WebAssembly, WebGPU |

The browser is the easiest to integrate and the hardest to protect. For higher risk, continue in the app. The page on [injection attacks](../02-biometrics-face/injection-attack.md) explains why.

## Design rules

1. **No secrets in the app.** Any key inside it will be found. The backend creates the session, the app gets a token that expires.
2. **The server repeats every check** that matters.
3. **Report signals, not verdicts.** "Device looks rooted" goes to the server. The app does not show it.
4. **Fail kindly.** No camera, no network or an old phone needs a clear message and another way.
5. **Keep it small.** Load models after installation where the store allows it.
6. **Collect only what is needed.** Every permission needs a reason that the user understands.

## Versions

Banks update their apps slowly, so old SDK versions live for years. Publish an end date for each version, let the server switch features on and off, and make it possible to block a version with a security problem.

!!! success "Key takeaways"
    - The SDK captures, guides and protects. The server decides.
    - Prefer native apps when the risk is high.
    - Plan for old versions from the beginning.

<div class="ek-next" markdown>
[Integration patterns](sdk-integration-patterns.md)
[Injection attacks](../02-biometrics-face/injection-attack.md)
[On-device processing](../02-biometrics-face/on-device-biometric-processing.md)
[API design](api-design-ekyc.md)
</div>
