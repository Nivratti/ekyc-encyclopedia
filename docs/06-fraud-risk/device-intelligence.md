---
description: "The phone or computer tells a story of its own: is it a real device, was it changed, has it been here before under another name?"
---

# Device intelligence

The phone or computer tells a story of its own: is it a real device, was it changed, has it been here before under another name? These checks run in the background and cost almost nothing, so they come first.

## Signals

| Signal | What it can mean | How strong |
|--------|------------------|------------|
| **Emulator or phone farm** | Automated or organized attack | Strong |
| **Virtual camera or changed app** | [Injection](../02-biometrics-face/injection-attack.md) | Strong |
| **App or device proof fails** (Play Integrity, App Attest) | Modified app or system | Strong with others |
| **Same device, many names** | Ring, agent or family phone | Strong from about three |
| **Rooted or jailbroken** | Easier to manipulate, but also used by hobbyists | Medium |
| **VPN or data center** | Hidden place. Also normal for privacy-minded people | Weak alone |
| **Location far from the address** | Travel, or somebody else | Weak alone |
| **Remote-control app running** | Victim is being guided by a scammer | Strong during payments |

## Recognizing a device again

| Method | Lasts | Note |
|--------|-------|------|
| **ID created by your app** | Until the app is removed | The normal case |
| **Protected storage** (Keychain, Keystore) | Often longer | Good for a key bound to the device |
| **Marks at Apple or Google** (DeviceCheck, device recall) | After a new installation | A few bits, enough for "used for fraud" |
| **Browser features** | Days to weeks | Imprecise and restricted by browsers |

Apps **cannot** read the serial number or IMEI on current phones. Older guides still recommend it.

## Privacy

Recognizing a device is a kind of tracking. In the EU reading data from a device needs consent unless it is strictly necessary for the service the user asked for. Security can be such a reason, but document it. Use the data for fraud prevention only, keep it short and explain it in the privacy notice.

## In the decision

- **Ask for more, do not block,** when a signal is weak.
- **Do not show the reason.** "Emulator detected" helps only the attacker.
- **Evaluate on the server.** Anything the app reports can be faked.
- **Expect errors.** Used phones have had other owners, and families share one.

!!! success "Key takeaways"
    - Cheap, early and invisible. The best first filter.
    - Combine at least two signals before you act.
    - Device numbers such as the IMEI are not available. Plan without them.

<div class="ek-next" markdown>
[Injection attacks](../02-biometrics-face/injection-attack.md)
[Behavioral analytics](behavioral-analytics-fraud.md)
[Risk scoring](risk-scoring-engines.md)
[SDK architecture](../05-onboarding-workflow/ekyc-sdk-architecture.md)
</div>
