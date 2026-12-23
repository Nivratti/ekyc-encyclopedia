---
description: "eKYC in Africa: account levels with limits, agents, mobile money, and products that work with simple phones and slow networks."
---

# Africa

Africa made mobile money big. In several countries more people have a wallet on their phone than a bank account. eKYC here has to solve another problem than in Europe: not "is this passport genuine?" but **"how can we serve someone who has no passport, no address and a simple phone?"**

## The starting point

| Fact | Consequence |
|------|-------------|
| Several hundred million people have no official ID | Other proof must be possible, with low limits |
| Many streets have no names or numbers | Use a description, a landmark or a location instead of a utility bill |
| Simple phones are common | Menus by code (USSD), text messages and agents |
| Networks are slow or fail | Capture offline, send later, small files |
| More than a thousand languages | Voice and pictures, not only text |

## Levels instead of all or nothing

<ol class="ek-flow ek-flow--numbered">
<li><strong>Basic</strong>Phone number and ID number or a simple proof. Low balance, small payments.</li>
<li><strong>Medium</strong>ID compared with the register, photo. Higher limits.</li>
<li><strong>Full</strong>Address or income in addition. All services.</li>
</ol>

**Nigeria** is the best-known example, with three levels. Since 2024 even the lowest one needs a bank verification number (BVN) or a national number (NIN). The lesson: levels reduce the paperwork, but a unique number behind every account is still necessary, because otherwise limits are avoided with ten accounts.

## National systems

| Country | System | Use |
|---------|--------|-----|
| **Nigeria** | NIN, BVN | Lookup with a face comparison |
| **Kenya** | National ID, new digital card *Maisha* | Lookup, agents |
| **Ghana** | Ghana Card | The only accepted ID for bank business since 2022 |
| **Ethiopia** | Fayda | New digital ID, built on the open platform MOSIP |
| **South Africa** | Smart ID, population register | Face and data checked with the Department of Home Affairs |

## Agents make it work

The shop around the corner is the branch. That needs care:

- Check and train the agent before the start, and register the device.
- Take the customer's photo live in the app, also without a network. Encrypt it on the phone.
- Let the customer confirm by an own message or code, so that the agent cannot open accounts alone.
- Watch agents with many identical faces, places or times.
- Pay for active customers, not for the number of registrations.

## Technology under these conditions

- Models that run on the phone and give hints without a network
- Photos reduced to a sensible size, sent in parts, continued after an interruption
- Face models tested with **dark skin tones and simple cameras.** Ask vendors for results by group. See [fairness and bias](../02-biometrics-face/biometric-fairness-bias.md)
- Fingerprint readers for places where faces are often covered

!!! success "Key takeaways"
    - Levels with limits bring people in, a unique number keeps them honest.
    - Agents are the channel. Control and pay them wisely.
    - Test with local phones, networks and faces.

<div class="ek-next" markdown>
[Emerging markets](../11-business-strategy/ekyc-emerging-markets.md)
[Simplified due diligence](../01-identity-verification/sdd-simplified-due-diligence.md)
[Channels](../05-onboarding-workflow/multi-channel-onboarding.md)
[Fairness and bias](../02-biometrics-face/biometric-fairness-bias.md)
</div>
