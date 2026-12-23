---
status: published
date: 2026-12-21
title: The architecture of proof: from documenting software to demonstrating its behaviour
summary: This week's developments are particularly relevant to the intersection of enterprise technical writing, security governance, and software development.
tags: ["API Design", "Developer Portals", "Governance", "Security", "Verification"]
description: How technical documentation makes claims verifiable through compliance evidence, API discovery, OpenAPI serialization, and automated review.
homepage_deck: Good documentation gives readers a way to verify what software does. This issue follows that idea through compliance, APIs, and interface design, then turns it into an Evidence Registry lab.
homepage_jumps: {"1-release-of-the-week-drata-ai-for-compliance": "Briefing", "this-weeks-programming-laboratory-the-evidence-registry": "Evidence Registry lab", "the-technical-writers-reading-desk": "Reading desk"}
homepage_feature: this-weeks-programming-laboratory-the-evidence-registry
---

This week's developments are particularly relevant to the intersection of enterprise technical writing, security governance, and software development.

Drata has introduced compliance agents capable of mapping regulatory requirements and collecting supporting evidence. Redocly has implemented standardized, permission-aware API discovery and expanded its support for OpenAPI 3.2. GitHub has strengthened automated security review, introduced new workload authentication capabilities, and expanded the artifacts available during pull-request review.

There is a common thread connecting these developments: technical knowledge is increasingly expected to have a demonstrable relationship with the systems it describes.

A security assertion needs supporting evidence. An API reference needs a discoverable contract. An automated reviewer needs an attributable identity. A frontend needs to accurately represent the state of the underlying application.

This week's central concept is [**verifiability by design**](#margin-note-verifiability): building documentation systems in which important claims can be investigated, tested, and traced back to their supporting evidence.

## **1. Release of the week: Drata AI for Compliance**

**December 16, 2026 · Open beta**

Drata introduced a collection of compliance agents designed to automate parts of framework mapping and evidence collection. Its December 17 Drataverse NEXT announcement also discussed AI governance, continuous vendor monitoring, and machine-accessible trust centers.

The two capabilities that deserve the closest attention are:

- Agentic Framework Mapping: an organization uploads an unsupported regulatory framework or internal standard. The system proposes relationships between its requirements and existing controls, accompanied by reasoning and confidence scores. Reviewers accept or reject the proposed mappings.
- Agentic Evidence Collection: the system gathers evidence from connected environments such as AWS and GitHub, assesses its relevance to controls, and identifies evidence requiring renewal. Human approval precedes delivery to auditors.

Primary sources: [December 16 product announcement](https://drata.com/updates/drata-ai-for-compliance-is-now-in-open-beta) and [December 17 Drataverse NEXT recap](https://drata.com/blog/drataverse-next-announcements).

### **Why framework mapping is fundamentally an information architecture problem**

Consider a company maintaining a control requiring periodic review of privileged user access.

That control might support requirements from SOC 2, ISO 27001, an internal security policy, and a customer's contractual security requirements. Each framework describes its expectations differently, although the organization's operational practices may satisfy several of them simultaneously.

Historically, establishing these relationships has required substantial manual interpretation. Compliance professionals must read requirements, understand their scope, identify relevant controls, and determine whether the controls actually satisfy the stated expectations.

An AI mapping system can propose these relationships. However, its proposal remains an interpretation requiring validation.

The underlying data structure is a many-to-many relationship:

![A framework contains requirements, control mappings connect requirements to controls, and controls produce evidence](./assets/2026-12-21-framework-to-control-mapping.png)

A control can support multiple requirements. A requirement can depend on multiple controls. The mapping between them is an entity worthy of its own record because it contains information that belongs to neither the control nor the requirement individually.

That information might include the mapping's rationale, review status, reviewer identity, framework version, and limitations.

This is an excellent practical illustration of relational database normalization. The junction table represents a meaningful institutional judgment rather than merely resolving a technical database constraint.

### **Confidence is not compliance**

Suppose an agent proposes that an access-review control satisfies a regulatory requirement with 95% confidence.

What does that percentage establish?

Without a documented and calibrated interpretation of the score, it cannot be treated as a 95% probability that the organization is compliant. It might reflect the model's assessment of semantic similarity or the strength of the proposed relationship.

Compliance requires additional judgments about applicability, implementation, operating effectiveness, evidence quality, and the assessment period.

A technical writer designing this interface must preserve those distinctions. A label such as `Mapping confidence: 95%` communicates something materially different from `Compliance: 95%`.

The first describes an assessment of a proposed relationship. The second implies a much broader conclusion about the organization.

**Practical takeaway:** Build a small relational framework-mapping database. Give each proposed mapping its own rationale, review status, and supporting evidence. This is an unusually relevant programming exercise for someone with experience in enterprise security documentation.

## **2. Developer portals: Redocly implements standardized API discovery**

**December 17, 2026 · Redocly Framework 1.0.0**

Redocly added an API catalog at `/.well-known/api-catalog`, following RFC 9727. The catalog is enabled by default and lists API descriptions and reference pages accessible to the particular visitor.

The same release added support for OpenAPI 3.2's `prefixEncoding` and `itemEncoding` fields in rendered documentation and the interactive API console.

Primary source: [Redocly platform changelog](https://redocly.com/docs/platform/changelog).

Standards reference: [RFC 9727: API Catalog](https://www.rfc-editor.org/rfc/rfc9727.html).

### **Why a well-known endpoint matters**

Imagine an organization operating dozens of APIs across several product teams. Each team maintains its own specification, documentation, and release lifecycle.

A human developer might discover these APIs through a navigation menu or internal developer portal. An automated consumer needs a more predictable discovery mechanism.

A standardized [discovery endpoint](#margin-note-api-discovery) establishes a known location at which software can obtain information about available APIs.

This is fundamentally different from requiring an agent to interpret a website's navigation structure. Discovery becomes an explicit interface supported by the platform.

The particularly interesting aspect of Redocly's implementation is that the catalog reflects the APIs accessible to the visitor.

That introduces an important relationship between information architecture and authorization. Different consumers may legitimately receive different representations of the same developer portal.

Consider an illustrative enterprise environment:

| API                  | Public developer | Enterprise customer | Internal engineer |
| -------------------- | ---------------- | ------------------- | ----------------- |
| Authentication       | Visible          | Visible             | Visible           |
| Enterprise reporting | Restricted       | Visible             | Visible           |
| Internal diagnostics | Restricted       | Restricted          | Visible           |

The catalog should reflect those differences without revealing restricted resources to unauthorized consumers. The underlying API and documentation endpoints must still enforce their own access controls.

A filtered catalog is a discovery mechanism, not a substitute for authorization.

### **A programming exercise in permission-aware discovery**

```
interface ApiEntry {
  id: string;
  title: string;
  specificationUrl: string;
  requiredPermissions: string[];
}

function discoverApis(
  entries: ApiEntry[],
  permissions: string[]
): ApiEntry[] {
  return entries.filter(entry =>
    entry.requiredPermissions.every(permission =>
      permissions.includes(permission)
    )
  );
}
```

This is illustrative application logic, not an RFC-compliant catalog implementation. It demonstrates how the same collection of resources can produce different discovery results according to the consumer's permissions.

In a production system, permissions must come from a trusted server-side identity and authorization mechanism. Accepting an arbitrary permission list supplied by a browser would defeat the security model.

**Practical takeaway:** Read RFC 9727 alongside OpenAPI. Learn to distinguish API discovery, API description, API invocation, authentication, and authorization. These are separate architectural responsibilities that documentation platforms increasingly need to coordinate.

## **3. OpenAPI 3.2: documentation must explain serialization, not merely data structures**

Redocly's December 17 support for `prefixEncoding` and `itemEncoding` deserves separate consideration.

These OpenAPI 3.2 fields provide more detailed ways to describe the encoding of array elements in relevant request-body representations.

The broader lesson is that an application's logical data model and the representation transmitted over a network are distinct things.

Consider an application that accepts a photograph and associated metadata.

The developer might represent the request internally as an object containing a file and a description. That object must subsequently be serialized into a representation the receiving server understands.

Depending on the contract, the transmitted representation might involve JSON, multipart form data, URL-encoded values, or another media type.

A correct object definition does not automatically establish a correct HTTP request.

This explains why API documentation can become confusing even when the documented fields and their types are accurate. The missing information concerns how those values are transformed into the actual request.

For technical writers, this is a compelling reason to study the following sequence as one connected process:

![An application object is serialized into an HTTP request body that the server parses into validated application data](./assets/2026-12-21-http-request-serialization.png)

Each transition introduces conditions that may cause an otherwise reasonable integration to fail.

A documentation system that generates examples from OpenAPI needs to understand the encoding contract rather than simply displaying the logical schema.

**Practical takeaway:** Experiment with sending JSON and multipart requests to a small local API. Inspect the request headers and body in your browser's developer tools. Compare what your JavaScript object looks like with what is actually transmitted.

Recommended reading: [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) and [MDN: Using FormData objects](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects).

## **4. Docs-as-code: GitHub strengthens automated security review**

**December 15, 2026 · Generally available**

GitHub made three Copilot code-review security capabilities generally available: secret detection, dependency vulnerability detection, and license compliance checks.

Secret detection combines recognized credential patterns with AI-based detection of less recognizable secrets. Dependency checks examine newly introduced or updated packages against reviewed advisories. License checks identify packages outside a built-in collection of commonly accepted licenses.

The checks are disabled by default and require configuration. The license check does not independently enforce an organization's custom license policy.

Primary source: [GitHub's December 15 Copilot code review announcement](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/).

### **Why this matters for documentation repositories**

A modern documentation repository is a software supply chain in miniature.

It may contain a React frontend, npm dependencies, Markdown processing libraries, API playground components, search integrations, and deployment workflows.

A writer adding an interactive diagram library introduces executable third-party code. A writer adding a troubleshooting example might inadvertently commit a credential. A documentation generator might introduce a package whose license requires further review.

These are software governance responsibilities even though the repository's principal purpose is technical communication.

The interesting distinction in GitHub's announcement is between detecting a potential problem and enforcing an organizational decision.

A review comment identifying a dependency license is a detection event. An organization's policy determines whether that license is acceptable. A required CI check or repository rule can enforce the resulting decision.

These responsibilities should remain separate.

For example, a documentation team might maintain the following conceptual policy:

```
publication_policy:
  exposed_credentials:
    decision: block
  critical_dependency_vulnerability:
    decision: block
  unrecognized_dependency_license:
    decision: require_review
  formatting_violation:
    decision: require_correction
```

This is an illustrative policy model, not GitHub configuration syntax.

The value of representing policies explicitly is that the organization can distinguish the observation from the decision that follows it.

**Practical takeaway:** Review the dependencies and CI configuration of a personal documentation website. Understand what each dependency contributes, what permissions each workflow possesses, and which checks actually prevent publication.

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

**Publication record · December 21, 2026**

- Weekly public-source research completed.
- New developments compared with the December 14 briefing.
- Intended publication path: `briefs/2026-12-21.md`.
- Repository publication not performed.

**Research and publication limitations:** This edition prioritizes newly dated Drata, Redocly, and GitHub announcements. I did not establish a new React core release during the reporting period, so the frontend section examines a concrete documentation-platform defect instead. The Redis incident is supported by secondary reporting and is included as an educational example rather than verified remediation guidance. All proposed schemas, code samples, and portfolio records are illustrative and have not been executed or tested. The destination repository and publication directory remain unconfirmed, so no website update is claimed.
