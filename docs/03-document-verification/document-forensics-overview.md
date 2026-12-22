# Document forensics overview

**Document forensics** in eKYC detects whether an identity document has been tampered with, forged, or digitally manipulated. It answers the critical question: "Is this document authentic, or has it been altered?"

## Types of document fraud

```mermaid
graph TD
    A[Document Fraud] --> B[Physical Fraud]
    A --> C[Digital Fraud]

    B --> B1[Counterfeit<br/>Complete fake document]
    B --> B2[Forged<br/>Genuine document with altered data]
    B --> B3[Stolen blank<br/>Real blank document with fake data]
    B --> B4[Impostor use<br/>Someone else's genuine document]

    C --> C1[Photo substitution<br/>Replace face photo]
    C --> C2[Text editing<br/>Change name, DOB, ID number]
    C --> C3[Splicing<br/>Combine parts from different documents]
    C --> C4[AI-generated<br/>Fully synthetic fake document]

    style C fill:#f43f5e26,stroke:#f43f5e
    style B fill:#f59e0b26,stroke:#f59e0b
```

## Forensic detection methods

### Error level analysis (ELA)

| Aspect | Details |
|--------|---------|
| **How it works** | Re-save JPEG at known quality, compare error levels — manipulated regions show different error patterns |
| **Detects** | Photo splicing, text editing, region replacement |
| **Limitation** | Ineffective on uncompressed images or high-quality re-saves |

### Noise analysis

| Aspect | Details |
|--------|---------|
| **How it works** | Analyze sensor noise pattern — manipulated regions have inconsistent noise |
| **Detects** | Copy-move, splicing from different sources |
| **Techniques** | Noise level estimation, noise inconsistency maps |

### Copy-move detection

| Aspect | Details |
|--------|---------|
| **How it works** | Find duplicate regions within the document (e.g., cloned background to hide text) |
| **Techniques** | SIFT/SURF keypoint matching, PatchMatch, deep feature matching |
| **Detects** | Background cloning to cover original text, replicated security patterns |

### Font consistency analysis

| Aspect | Details |
|--------|---------|
| **How it works** | Verify all text uses expected font — edited text often has different font characteristics |
| **Detects** | Text field replacement where attacker uses different font |
| **Techniques** | Font classification model, character-level feature comparison |

### Deep learning forensics

| Model | Approach | Detects |
|-------|----------|---------|
| **ManTraNet** | Manipulation tracing network — pixel-level prediction | General manipulation |
| **MVSS-Net** | Multi-View Multi-Scale supervision | Splicing, copy-move |
| **CAT-Net** | Compression Artifact Tracing | JPEG double compression from editing |
| **Custom CNN** | Binary classifier on document regions | Document-specific tampering |

## Forensic pipeline for eKYC

```mermaid
graph TD
    A[Document Image] --> B[Preprocessing<br/>Enhance, normalize]
    B --> C[Parallel Forensic Checks]

    C --> D[ELA Analysis<br/>Compression artifacts]
    C --> E[Noise Analysis<br/>Noise inconsistency]
    C --> F[Copy-Move Detection<br/>Duplicate regions]
    C --> G[Font Consistency<br/>Text uniformity]
    C --> H[Edge Analysis<br/>Splicing boundaries]
    C --> I[Deep Forensic Model<br/>Learned manipulation features]

    D & E & F & G & H & I --> J[Forensic Score Aggregation]
    J --> K{Authenticity Score}
    K -->|High confidence authentic| L[Pass]
    K -->|Suspicious| M[Manual review]
    K -->|Clearly tampered| N[Reject]

    style L fill:#10b98126,stroke:#10b981
    style N fill:#f43f5e26,stroke:#f43f5e
```

## Accuracy expectations

| Fraud Type | Detection Rate | False Positive Rate |
|-----------|---------------|-------------------|
| **Obvious text editing** (font mismatch, alignment) | 95%+ | < 1% |
| **Photo substitution** | 90%+ | < 2% |
| **Professional text editing** (matching font) | 60-80% | 3-5% |
| **High-quality counterfeit** | 40-70% | 5-10% |
| **AI-generated fake** | 30-60% (evolving) | Variable |

!!! success "Key takeaways"
    - Document forensics uses **multiple complementary methods** — no single technique catches everything
    - **ELA and noise analysis** are effective baselines; **deep learning** adds learned manipulation patterns
    - **Text editing** is the most common digital fraud — font consistency analysis is critical
    - Detection accuracy varies widely: **obvious edits** (95%+) to **AI-generated fakes** (30-60%)
    - A **multi-signal forensic pipeline** with score aggregation is the production approach
    - This is an **arms race** — attackers improve tools, so forensic models need continuous updates

<div class="ek-next" markdown>
[Digital Tampering Detection](digital-tampering-detection.md)
[Document Liveness](document-liveness.md)
[Synthetic Document Detection](synthetic-document-detection.md)
[Security Feature Validation](security-feature-validation.md)
</div>
