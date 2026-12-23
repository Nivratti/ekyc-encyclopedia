---
description: "Voice biometrics recognizes a person by the sound of the voice. It works on any phone without a camera, which made it popular in call centers."
---

# Voice biometrics

**Voice biometrics** recognizes a person by the sound of the voice. It works on any phone without a camera, which made it popular in call centers. Cheap voice cloning has changed the picture: a voice alone is no longer good proof.

## Two modes

| Mode | How it works | Example |
|------|--------------|---------|
| **Fixed text** | The customer says a set phrase | "My voice is my password" |
| **Free speech** | Software listens during a normal conversation | Background check in a call center |

## Attacks

| Attack | How | Defense |
|--------|-----|---------|
| **Recording** | Play a recorded phrase | Random phrases, replay detection |
| **Synthetic speech** | Software reads any text in the victim's voice | Detection of synthetic speech, second factor |
| **Voice conversion** | The attacker speaks, software changes the voice live | The same, plus conversation checks |

A few seconds of public audio are enough for a convincing clone. The research series **ASVspoof** measures how well software finds such fakes. As with [deepfakes](deepfake-detection.md), detectors lose accuracy with tools they have not seen, and telephone quality removes many traces.

## Sensible use today

- **As one signal among several,** never as the only key to an account
- **As a warning sign:** a known fraudster's voice, or one voice in many accounts
- **In Video KYC,** to notice that sound and lips do not fit
- **For accessibility:** voice guidance through the selfie step helps blind users, without any recognition

Never let a voice match alone reset a password, change a phone number or release a payment. Call back on a known number or ask for confirmation in the app.

Voice data used for recognition is biometric data. Tell callers, and get consent where the law asks for it.

!!! success "Key takeaways"
    - Voice cloning has made voice-only login unsafe.
    - Still useful as an extra signal and for finding repeated fraudsters.
    - Confirm sensitive changes through a second channel.

<div class="ek-next" markdown>
[Deepfake detection](deepfake-detection.md)
[Account takeover](../06-fraud-risk/account-takeover.md)
[Video KYC](../01-identity-verification/vkyc-video-kyc.md)
</div>
