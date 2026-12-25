---
status: published
date: 2026-12-21
title: Software that checks its own manual
summary: Three releases from Drata, Redocly, and GitHub show verifiability by design across compliance, API discovery, OpenAPI 3.2 serialization, and docs-as-code review.
tags: ["API Design", "Developer Portals", "Governance", "Security", "Verification"]
description: How technical documentation makes claims verifiable through compliance evidence, API discovery, OpenAPI serialization, and automated review.
homepage_deck: A manual can be clear, precise, and out of date. This week’s Evidence Registry lab shows how to link a claim to the records readers can use to check whether it still holds.
homepage_jumps: {"1-release-of-the-week-drata-ai-for-compliance": "Briefing", "this-weeks-programming-laboratory-the-evidence-registry": "Evidence Registry lab", "the-technical-writers-reading-desk": "Reading desk"}
homepage_feature: this-weeks-programming-laboratory-the-evidence-registry
---

Good documentation lets readers verify what software actually does. This week, three releases show that shift across compliance, APIs, and code review:

* **Drata** launched [Drata AI for Compliance](https://drata.com/updates/drata-ai-for-compliance-is-now-in-open-beta) in open beta, adding agents that map regulatory rules to internal controls and gather audit evidence.
* **Redocly** updated [Redocly Framework](https://redocly.com/docs/platform/changelog) with standardized, permission-aware API discovery and expanded OpenAPI 3.2 support.
* **GitHub** made automated security, dependency, and license checks generally available in [Copilot code review](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/).

This week's central concept is [**verifiability by design**](#margin-note-verifiability): building documentation systems in which important claims can be investigated, tested, and traced back to their supporting evidence.

## **1. Release of the week: Drata AI for Compliance**

**December 16, 2026 · Open beta**

Drata released compliance agents in [open beta](https://drata.com/updates/drata-ai-for-compliance-is-now-in-open-beta) that automate framework mapping and evidence collection, alongside updates from [Drataverse NEXT](https://drata.com/blog/drataverse-next-announcements) on continuous vendor monitoring and machine-readable trust centres. Two features stand out:

* **Agentic Framework Mapping:** Upload a regulatory framework or internal standard. The system matches its requirements to your existing security controls, attaches reasoning and a confidence score, and waits for a human to approve or reject each link.
* **Agentic Evidence Collection:** The system pulls audit evidence from connected tools like AWS and GitHub, checks its relevance, and flags expired items for human review before auditors see them.

### **Why this is a database problem**

One internal security control—such as a quarterly access review—often satisfies rules across SOC 2, ISO 27001, and customer contracts at the same time. In database terms, this is a **many-to-many relationship**:

![A framework contains requirements, control mappings connect requirements to controls, and controls produce evidence](./assets/2026-12-21-framework-to-control-mapping.png)

The link between a rule and a control deserves its own record (a junction table) because it holds the audit trail:

```sql
CREATE TABLE control_framework_mappings (
  mapping_id         UUID PRIMARY KEY,
  framework_rule_id  TEXT NOT NULL,
  control_id         TEXT NOT NULL,
  framework_version  TEXT NOT NULL,
  approved_by        TEXT NOT NULL,
  rationale          TEXT NOT NULL,
  evidence_url       TEXT NOT NULL,
  reviewed_at        TIMESTAMP NOT NULL
);
```

### **Confidence scores and compliance**

If an AI agent rates a control match at `95% confidence`, that number only measures how strongly the model believes two texts relate. It works as a triage signal for a human reviewer. Interface labels should reflect that exact boundary: `Mapping confidence: 95%` stays accurate, while `Compliance: 95%` overstates what the system actually proved.

**In practice:** Teams treating compliance as a relational database keep the rationale, reviewer identity, and evidence link attached to every control match.

## **2. Developer portals: Redocly adds standardized API discovery**

**December 17, 2026 · Redocly Framework 1.0.0**

[Redocly](https://redocly.com/docs/platform/changelog) added a default API catalog at `/.well-known/api-catalog`, following [RFC 9727](https://www.rfc-editor.org/rfc/rfc9727.html). The catalog lists every API description and reference page that a given visitor is allowed to see.

### **Why a standard address matters**

Large organizations often run dozens of APIs across separate teams. Human developers can browse navigation menus to find them, but automated tools need a predictable address to query.

A standardized [discovery endpoint](#margin-note-api-discovery) establishes a known location at which software can obtain information about available APIs.

Redocly's catalog also adapts to who is asking. A public developer, an enterprise customer, and an internal engineer can hit the same endpoint and receive different lists:

| API | Public developer | Enterprise customer | Internal engineer |
| :--- | :--- | :--- | :--- |
| Authentication | Visible | Visible | Visible |
| Enterprise reporting | Hidden | Visible | Visible |
| Internal diagnostics | Hidden | Hidden | Visible |

The catalog only handles discovery. Each underlying API still enforces its own server-side access controls. Under RFC 9727, a request to `/.well-known/api-catalog` returns an `application/linkset+json` document with the `https://www.rfc-editor.org/info/rfc9727` profile, linking each API anchor to its machine-readable specification (`service-desc`), health endpoint (`status`), and human documentation (`service-doc`):

```json
{
  "linkset": [
    {
      "anchor": "https://developer.example.com/apis/foo_api",
      "service-desc": [
        {
          "href": "https://developer.example.com/apis/foo_api/spec",
          "type": "application/yaml"
        }
      ],
      "status": [
        {
          "href": "https://developer.example.com/apis/foo_api/status",
          "type": "application/json"
        }
      ]
    }
  ]
}
```

**In practice:** Serving a permission-filtered catalog at a standard address lets automated tools discover available APIs without exposing private endpoints or weakening server-side authorization.

## **3. OpenAPI 3.2: Documenting how data travels**

Redocly's release also expands support for [OpenAPI 3.2](https://learn.openapis.org/specification/media-types.html), including `prefixEncoding` (encoding by item position) and `itemEncoding` (encoding applied to each item in a sequence). Both fields describe how structured data is [serialized](#margin-note-serialization) inside an HTTP request body.

### **From OOP model to wire format**

An application's in-memory object and the bytes it sends across a network are two different things. Inside your codebase, an [OOP class](#margin-note-oop-class) encapsulates related fields as a single typed unit:

```typescript
class PhotoSubmission {
  constructor(
    public readonly caption: string,
    public readonly tags: string[],
    public readonly imageBytes: Uint8Array,
    public readonly mimeType: "image/jpeg" | "image/png"
  ) {}

  toMultipartParts(): [object, Uint8Array] {
    return [
      { caption: this.caption, tags: this.tags },
      this.imageBytes
    ];
  }
}
```

Before that `PhotoSubmission` instance leaves the client, the HTTP library flattens it into a [wire format](#margin-note-wire-format):

![An application object is serialized into an HTTP request body that the server parses into validated application data](./assets/2026-12-21-http-request-serialization.png)

OpenAPI 3.2's `prefixEncoding` documents the exact media type expected for each [positional part](#margin-note-part-order) of the resulting `multipart/form-data` stream:

```yaml
requestBody:
  content:
    multipart/form-data:
      schema:
        type: array
        prefixItems:
          - type: object
          - type: string
            format: binary
      prefixEncoding:
        - contentType: application/json
        - contentType: image/jpeg
```

On the wire, the server never sees a `PhotoSubmission` class. It receives raw HTTP [boundaries and headers](#margin-note-multipart-labels) that must match the contract:

```http
POST /photos HTTP/1.1
Content-Type: multipart/form-data; boundary=---amypark

-----amypark
Content-Disposition: form-data; name="metadata"
Content-Type: application/json

{"caption":"Sunset over Lake Ontario","tags":["oshawa","lake"]}
-----amypark
Content-Disposition: form-data; name="file"; filename="sunset.jpg"
Content-Type: image/jpeg

<binary image bytes>
-----amypark--
```

API integrations often break at this [serialization boundary](#margin-note-serialization-boundary) even when every property name and data type in the class is right. Accurate docs explain both the object schema and the wire format.

**In practice:** Inspecting raw HTTP payloads alongside the OOP model that produced them shows where a valid data schema still breaks during network transmission.

Recommended reading: [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) and [MDN: Using FormData objects](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects).

## **4. Docs-as-code: GitHub expands automated security review**

**December 15, 2026 · Generally available**

GitHub moved three [Copilot code review](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/) checks to general availability: **Secret Protection AI Scan** (combining 500+ deterministic secret patterns with AI detection for unstructured credentials), **Dependency vulnerabilities** (checking added or updated packages against the GitHub Advisory Database and naming severity plus the first patched version), and **License compliance**. All three are off by default under **Settings → Copilot → Code review**.

### **Why this matters for docs repos**

A modern documentation repository is a full software project. It bundles React frontends, npm packages, Markdown parsers, and deployment scripts. Adding an interactive diagram library pulls in third-party dependencies, and pasting a troubleshooting snippet can accidentally leak an API key.

GitHub's update separates detection from enforcement. Copilot flags risky dependencies, license issues, or exposed keys in pull request comments, leaving repository rulesets, required status checks, and open source license compliance policies to decide whether a merge proceeds. Modeled as a conceptual publication policy, that split looks like this:

```yaml
publication_policy:
  exposed_credentials:
    detector: secret_protection_ai_scan
    decision: block
  critical_dependency_vulnerability:
    detector: github_advisory_database
    decision: block
  unrecognized_dependency_license:
    detector: license_compliance
    decision: require_review
  formatting_violation:
    detector: linter
    decision: require_correction
```

**In practice:** Treating a docs repository with the same branch-protection and secret-scanning rules as application code catches leaked keys and risky packages before they ship to a live portal.

## **5. Workload identity: GitHub Apps can trust Actions workflows**

**December 18, 2026**

GitHub's changelog records a new capability allowing GitHub Apps to trust Actions workflows as credentials.

Source: [GitHub December changelog](https://blog.github.com/changelog/).

This continues the movement toward workload-based authentication rather than relying exclusively on persistent credentials distributed among automation environments.

For documentation engineering, consider a scheduled workflow that generates a weekly briefing, commits a Markdown file, and triggers a website deployment.

That workflow needs an identity authorized to perform a specific repository operation. It does not inherently need the broad permissions of the human who owns the repository.

The security design should establish:

- Which workload is requesting access.
- Which repository and operations it may access.
- How long the authorization remains valid.
- How its actions are attributed and audited.

The distinction becomes increasingly important when agents perform repository operations independently of the person who originally configured them.

For your own weekly briefing publication workflow, this is directly applicable. Ideally, the publishing identity would have narrowly scoped access to the intended repository, with the ability to create or update the relevant Markdown content and no unnecessary administrative privileges.

**Practical takeaway:** Study GitHub Apps, GitHub Actions permissions, OpenID Connect, and workload identity federation. Together, these explain how automation can operate under its own attributable authority.

## **6. React and frontend engineering: an empty result is not an unavailable result**

**December 18, 2026 · Redocly platform fixes**

Redocly corrected a defect in which pull requests displayed an empty diff when the actual file diff exceeded the display limit. The interface now explicitly communicates that the diff is too large to display.

Other fixes addressed preview links pointing to unsuccessful deployments, missing explanations following disallowed sign-in methods, keyboard accessibility, and dark-mode readability.

Source: [Redocly December 18 changelog](https://redocly.com/docs/platform/changelog).

The empty-diff defect is an exceptionally useful example for someone learning React and systems development.

An [empty diff](#margin-note-empty-diff) communicates that there are no changes. An unavailable diff communicates that the system cannot display the changes.

Those are different facts.

If a reviewer sees an empty diff, they might reasonably conclude that nothing requires inspection. If the diff is unavailable because it exceeds a limit, the reviewer needs another way to investigate the proposed changes.

The frontend has a responsibility to represent that distinction.

### **Model permitted states explicitly**

A beginner might represent a diff using a string:

```
const [diff, setDiff] = useState("");
```

Unfortunately, an empty string could mean that the request has not completed, that the file contains no changes, that the response failed, or that the diff cannot be displayed.

A discriminated union provides a more precise representation:

```
type DiffState =
  | { status: "loading" }
  | { status: "unchanged" }
  | { status: "available"; content: string }
  | { status: "too-large" }
  | { status: "error"; message: string };
```

The React component can now handle each condition explicitly.

```
function DiffViewer({ state }: { state: DiffState }) {
  switch (state.status) {
    case "loading":
      return <p role="status">Loading changes...</p>;
    case "unchanged":
      return <p>No changes detected.</p>;
    case "available":
      return <pre>{state.content}</pre>;
    case "too-large":
      return <p>Diff exceeds the display limit.</p>;
    case "error":
      return <p role="alert">{state.message}</p>;
  }
}
```

This example deliberately omits fetching, retry behaviour, and alternative diff retrieval. Its purpose is to demonstrate accurate representation of application state.

The underlying principle extends far beyond code review. A trust center must distinguish missing evidence from failed evidence. A search interface must distinguish no matching results from a failed search. A permissions interface must distinguish denied access from an unavailable authorization service.

Each condition implies a different appropriate response from the user.

**Practical takeaway:** Learn TypeScript discriminated unions and exhaustive state handling. These are powerful mechanisms for translating technical-writing distinctions into frontend architecture.

Recommended reading: [TypeScript: Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) and [React: Conditional Rendering](https://react.dev/learn/conditional-rendering).

## **7. Security incident documentation: the Redis signing-key example**

**December 17, 2026 · Incident coverage**

App Developer Magazine reported that Redis's response to a security incident included replacing its package signing key. Users installing Redis Open Source through the affected package repository were instructed to replace the previous APT or RPM signing key before subsequent updates.

Source: [Redis Security Incident Prompts Key Rotation](https://appdevelopermagazine.com/redis-security-incident-prompts-key-rotation/).

This is a useful real-world example of security documentation functioning as an operational intervention.

A package signing key establishes a relationship between a software distribution and a trusted publisher. When the relevant trust material changes, existing installations may need to update their configuration before they can continue verifying packages.

The documentation challenge is considerable. An effective incident communication must identify affected installation methods, distinguish relevant environments, explain the required remediation, provide authoritative instructions, and establish how administrators can verify successful completion.

A generic instruction to update Redis would be insufficient if the administrator first needs to update the trust configuration used by the package manager.

This is also a useful illustration of why security advisories should contain explicit applicability conditions. Users who installed software through different distribution channels may require different actions.

**Practical takeaway:** Study package signing, public-key verification, Linux package repositories, and key rotation. For any real remediation, consult the current authoritative Redis instructions rather than treating this briefing as an operational runbook.

## **8. AI tooling: interactive MCP applications and review artifacts**

GitHub's December changelog also records public previews of pull-request artifacts on December 15 and interactive MCP Apps in the Copilot application on December 16.

References: [GitHub changelog](https://blog.github.com/changelog/) and [MCP Apps public preview](https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/).

These developments point toward a richer relationship between automated work and the material humans inspect when reviewing that work.

An agent can produce a textual explanation of a proposed documentation change. It can also potentially produce supporting artifacts: a rendered preview, test output, a structured comparison, or an interactive representation of relevant records.

Those artifacts have different evidentiary properties.

A screenshot demonstrates what a particular rendering looked like under particular conditions. A test report records the outcome of specific checks. A generated explanation interprets the significance of the available information.

A reviewer benefits from understanding which kind of artifact they are examining and what it can establish.

For documentation engineers, this suggests an opportunity to improve pull-request review packages. Instead of presenting reviewers with only a Markdown diff, a workflow could associate the change with rendered output, link-check results, example-test results, and evidence supporting altered technical claims.

The goal is to make review more informative rather than merely more automated.

**Practical takeaway:** Extend a documentation repository's CI pipeline to produce one inspectable review artifact. A Markdown validation report or a test-results file is a perfectly adequate starting point.

# **This week's programming laboratory: the Evidence Registry**

This week's developments suggest a small portfolio project that would connect your technical-writing experience with database programming, TypeScript, React, and security governance.

The application maintains a collection of technical claims and records the evidence available to support them.

For example:

| Claim                                   | Supporting evidence                | Status          |
| --------------------------------------- | ---------------------------------- | --------------- |
| Privileged access is reviewed quarterly | Approved access-review record      | Current         |
| Production backups are encrypted        | Infrastructure configuration       | Review required |
| Deleted workspaces can be restored      | No supporting record               | Unverified      |
| API tokens expire after 90 days         | Configuration and integration test | Current         |

All records in this example are fictional.

## **Establish the data model**

![Evidence Registry schema linking claims and evidence through claim-evidence mappings that undergo review](./assets/2026-12-21-evidence-registry-data-model.png)

[Open the full-size Evidence Registry data model](./assets/2026-12-21-evidence-registry-data-model.png)

The most important entity is `CLAIM_EVIDENCE`.

Evidence does not necessarily establish every claim to which it appears relevant. The [mapping](#margin-note-evidence-mapping) preserves the reasoning explaining why a particular artifact supports a particular assertion.

Review records then preserve the history of decisions about that relationship.

This is a more defensible model than attaching a single `verified` Boolean to every documentation page. A page can contain several claims, and those claims may have different evidence, review histories, and validity periods.

## **Implement the evaluation function**

```
type EvidenceStatus =
  | "unverified"
  | "expired"
  | "review-required"
  | "current";

interface EvidenceRecord {
  expiresAt: string;
  approved: boolean;
}

function evaluateEvidence(
  evidence: EvidenceRecord | null,
  now: Date
): EvidenceStatus {
  if (!evidence) return "unverified";

  const expiry = Date.parse(evidence.expiresAt);

  if (!Number.isFinite(expiry)) {
    return "unverified";
  }

  if (expiry <= now.getTime()) {
    return "expired";
  }

  return evidence.approved
    ? "current"
    : "review-required";
}
```

The function establishes the status of an individual evidence record under a simplified policy. It does not establish regulatory compliance or prove that the associated technical claim is true.

That limitation is intentional. Good software functions make narrowly defined guarantees that callers can understand and test.

## **A manageable 90-minute development sprint**

| Time       | Action                                                                    |
| ---------- | ------------------------------------------------------------------------- |
| 15 minutes | Create the four PostgreSQL tables.                                        |
| 10 minutes | Insert four fictional technical claims.                                   |
| 15 minutes | Associate claims with evidence records.                                   |
| 15 minutes | Implement and test the evidence-status function.                          |
| 25 minutes | Build a React table showing claims and their evidence status.             |
| 10 minutes | Write the README explaining the application's guarantees and limitations. |

Avoid integrating an AI model in the first version. Establish the knowledge model and review rules before introducing automated interpretation.

Later, an agent could propose evidence mappings while your application independently evaluates expiration, approval status, and access permissions.

# **The technical writer's reading desk**

| Priority | Resource                                                                                                                                                                         | What to investigate                                             |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| 1        | [Drata AI for Compliance](https://drata.com/updates/drata-ai-for-compliance-is-now-in-open-beta)                                                          | Framework mapping, evidence collection, human review            |
| 2        | [RFC 9727](https://www.rfc-editor.org/rfc/rfc9727.html)                                                                                                   | Standardized API discovery                                      |
| 3        | [Redocly changelog](https://redocly.com/docs/platform/changelog)                                                                                          | OpenAPI 3.2, permission-aware catalogs, frontend state defects  |
| 4        | [GitHub security review announcement](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/) | Detection versus policy enforcement                             |
| 5        | [TypeScript narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)                                                                     | Modelling mutually exclusive application states                 |
| 6        | [Drataverse NEXT recap](https://drata.com/blog/drataverse-next-announcements)                                                                             | Continuous governance and agent-accessible trust infrastructure |

# **The larger pattern: technical writing as evidence engineering**

Across the last several editions, we have followed the emergence of proactive documentation maintenance, machine readership analytics, synchronized knowledge sources, and automated publication policies.

This week adds another dimension: the systematic relationship between technical assertions and the evidence supporting them.

The traditional technical writer investigates a system and communicates what they learn. The documentation engineer can additionally build infrastructure that preserves the investigation itself.

A database can retain the relationship between a claim and its supporting records. An API can expose those relationships to authorized consumers. A frontend can communicate uncertainty accurately. An automated workflow can identify expired evidence. An AI agent can propose interpretations for human review.

These capabilities are particularly valuable in enterprise security and compliance, where an apparently minor documentation statement may influence procurement decisions, contractual expectations, or audit findings.

Given your background in technical writing and trust documentation, alongside your current programming studies, I would pay particular attention to evidence engineering as a potential professional specialization. It connects your existing understanding of technical communication with relational modelling, software architecture, access management, and automated governance.

The intellectual advantage is that you already understand many of the semantic problems that these systems need to solve. Programming gives you additional mechanisms for solving them.

**The concept to carry forward this week is verifiability by design.** A dependable knowledge system should preserve the relationships that allow someone to investigate its claims, identify their limitations, and determine whether the available evidence supports the conclusions being communicated.

That is a substantially more ambitious undertaking than generating accurate-looking prose. And a considerably more interesting one. 🔬
