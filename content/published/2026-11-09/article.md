---
status: published
date: 2026-11-09
title: The new problem: who controls the documentation agent?
summary: The most consequential question for documentation engineering this week is no longer whether AI can generate a useful technical explanation. It is whether an organization can safely allow an agent to investigate…
tags: ["AI Agents", "Governance", "Security"]
description: How to govern documentation agents with explicit authority, provenance, review, and evidence that a change is ready to publish.
---

The most consequential question for documentation engineering this week is no longer whether AI can generate a useful technical explanation. It is whether an organization can safely allow an agent to investigate product changes, consult internal knowledge, execute tools, and propose updates without confusing access to information with authority to act.

That distinction has become central to the architecture of modern developer portals. A documentation assistant might retrieve an API reference, inspect a repository, query a service catalog, and create a pull request. Each operation crosses a different trust boundary. A successful retrieval establishes that information was available; it does not establish that the information is authoritative, current, or safe to execute.

This edition focuses on five developments worth understanding as documentation platforms become operational systems: agentic docs-as-code workflows, developer portals as governed knowledge infrastructure, the growing importance of provenance in AI-assisted documentation, trust documentation as an evidence lifecycle, and React interfaces that accurately communicate system state.

Research note: I could not verify fresh November 2–8 release announcements in this run. The analysis below builds on established developments from the preceding weeks, with primary-source documentation links for follow-up. I am deliberately separating architectural conclusions from claims about newly shipped features.

## **1. Docs-as-code is becoming workflow engineering**

The traditional docs-as-code model gave technical writers the advantages of software development: version control, pull requests, automated builds, repeatable publishing, and review history. Its underlying assumption was that a human recognized the need for a documentation change and initiated the work.

Agentic workflows change that starting point. A repository event, issue, API specification change, or failed example can initiate an investigation before a writer has been asked to update anything.

GitHub's [October 28 announcement of generally available Agentic Workflows](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available/) is an important example. The system allows natural-language workflow definitions to be compiled into GitHub Actions workflows, while retaining the execution controls of the Actions environment.

The architectural benefit comes from separating two kinds of work.

Deterministic operations have known success conditions. A link checker can establish whether a URL responds successfully. A TypeScript compiler can establish whether an example type-checks. A schema validator can determine whether an OpenAPI document conforms to the expected structure.

Interpretive operations require judgment. Determining whether a changed authentication middleware implementation affects the published authentication guide is one such operation. The answer depends on whether the change alters externally observable behaviour, error conditions, permissions, or supported configurations.

A reliable workflow assigns these responsibilities deliberately:

![A product change triggers impact investigation and a proposed correction. Failed checks or declined approval return findings for revision. Passing checks and human approval lead to merge and publication.](./assets/2026-11-09-agentic-documentation-workflow.png)

[Open the full-size agentic documentation workflow](./assets/2026-11-09-agentic-documentation-workflow.png)

The crucial design choice is that the agent produces a proposal, not a new authoritative fact. The workflow preserves the distinction between a hypothesis about documentation drift and a confirmed defect.

This matters especially when product changes are conditional. A feature flag may enable a new limit for enterprise customers without changing the behaviour of standard accounts. An agent that replaces every reference to the previous limit could introduce inaccuracies even if its search-and-replace operation is technically flawless.

**Practical takeaway:** Build documentation impact detection before automated rewriting. The first useful output is a reviewable report identifying the changed capability, potentially affected pages, supporting evidence, and unresolved questions. Once that process reliably identifies meaningful changes, add drafting and publication stages.

## **2. Developer portals are becoming knowledge-control planes**

A developer portal is often introduced as a convenient place to find documentation, APIs, service ownership, and engineering tools. That description is increasingly incomplete.

Modern portals coordinate several independently maintained sources. API specifications may originate in application repositories. Service metadata may come from catalog descriptors. Security policies may live in governance systems. Documentation pages may be generated through MkDocs or another framework. Search and AI retrieval systems then create additional representations of that information.

The portal is therefore responsible for preserving relationships among sources that may change independently.

Backstage illustrates this direction through its software catalog, TechDocs integration, and extensible plugin architecture. Its documentation is available at [Backstage Docs](https://backstage.io/docs/).

Consider a service called `billing-api`. The portal might know its owner, repository, lifecycle stage, API specification, and documentation location. Those are different records describing one operational entity.

If the service changes ownership but the documentation metadata does not, a reader may be directed to the wrong team. If the API specification changes but the rendered reference fails to synchronize, the portal may continue serving outdated information. If the portal's search index is older than the published site, an AI assistant may retrieve a different version from the one a human sees.

The important concept is **referential integrity across knowledge systems**.

In a relational database, a foreign key can prevent a record from referring to a nonexistent parent. In a documentation portal, the same principle becomes more complicated because the referenced objects may live in separate repositories, APIs, and deployment systems.

A useful conceptual model is:

```
interface KnowledgeSource {
  id: string;
  repository: string;
  revision: string;
  lastSuccessfulSync: string;
  syncStatus: "healthy" | "delayed" | "failed";
}

interface DocumentationPage {
  id: string;
  title: string;
  sourceId: string;
  sourceRevision: string;
  publishedRevision: string;
  owner: string;
}
```

This allows a portal to distinguish publication from synchronization.

A page may be successfully published while its connection to the authoritative repository has failed. That is not necessarily proof that the content is wrong, but it means the system cannot establish that the content reflects the latest source.

The distinction should be visible to maintainers and, where consequential, to readers.

The same principle applies to permissions. A private repository, an authenticated portal, and an MCP retrieval interface may have different authorization mechanisms. The system must ensure that a document's permitted audience does not accidentally expand as the content moves between them.

**Practical takeaway:** When evaluating developer portal technology, examine source synchronization, ownership metadata, version relationships, access-control propagation, and search freshness alongside navigation and visual design. These are the mechanisms that determine whether a portal remains trustworthy as it grows.

## **3. AI documentation tooling needs provenance, not just retrieval**

The emergence of MCP, repository-aware agents, and reusable documentation skills has made it easier for AI systems to retrieve relevant technical material. But retrieval is only the beginning of a trustworthy answer.

Suppose an agent answers a developer's question about rotating API credentials. It finds a runbook, an old support ticket, and a current API reference. All three mention credential rotation, but they may describe different product versions or operational contexts.

A retrieval system optimized solely for semantic similarity can return all three. The agent must still determine which source governs the current answer.

That requires information about authority and provenance.

A mature knowledge record should ideally carry enough metadata to answer: Who owns this information? Which product version does it describe? When was it verified? Is it canonical guidance or supporting discussion? Has it been superseded?

A useful TypeScript representation might be:

```
type KnowledgeAuthority =
  | "canonical"
  | "approved-supporting"
  | "historical"
  | "unverified";

interface KnowledgeRecord {
  id: string;
  title: string;
  authority: KnowledgeAuthority;
  productVersion: string;
  owner: string;
  verifiedAt?: string;
  supersededBy?: string;
}
```

The benefit is not that the agent can mechanically determine truth from these fields. Metadata can itself be wrong or outdated.

The benefit is that the system makes its assumptions inspectable.

An agent can be instructed to prefer current canonical documentation over historical support discussion, identify conflicts, and escalate when no authoritative source resolves the question.

This is particularly important for agent memory. GitHub's [October 28 GitHub intelligence announcement](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/) describes repository-aware memory and broader contextual retrieval. These capabilities can improve continuity, but remembered conventions should not silently override current specifications.

The same caution applies to agent-generated documentation feedback. A failed command is evidence that a procedure deserves investigation. It does not independently prove that the documentation is incorrect. The failure may result from a permission problem, an unsupported environment, an outdated client, or an agent's own mistake.

The right output is a structured finding with evidence and uncertainty preserved.

**Practical takeaway:** Treat AI retrieval as evidence gathering. Build a source hierarchy, preserve document version and ownership metadata, and require the agent to distinguish confirmed defects from suspected inconsistencies. A useful answer should reveal the limits of its supporting evidence.

## **4. Trust and compliance documentation is becoming an evidence lifecycle**

B2B trust documentation is often discussed in terms of reports, certifications, security policies, and customer questionnaires. Those artifacts matter, but the underlying system is more interesting.

A security claim has a lifecycle. It is established, supported by evidence, reviewed, distributed, and eventually reverified or superseded.

Consider the statement:

> Production systems undergo regular vulnerability assessment.

The statement may remain unchanged for years. The evidence supporting it does not.

A scanner may run daily. Findings may require triage. A penetration test may have an annual validity period. A compliance framework may change its requirements. A customer may request evidence covering a particular reporting interval.

The knowledge system therefore needs to separate the enduring claim from time-bounded evidence.

```
interface TrustClaim {
  id: string;
  statement: string;
  controlId: string;
  owner: string;
}

interface EvidenceRecord {
  id: string;
  claimId: string;
  collectedAt: string;
  verifiedAt?: string;
  expiresAt?: string;
  status: "verified" | "stale" | "unknown";
}
```

This distinction becomes essential during incidents.

A vendor may initially be investigating whether a newly disclosed vulnerability affects its infrastructure. Later, it may confirm exposure, complete remediation, and publish validation results.

Those are not contradictory statements if they are attached to the times at which they were established.

A trust center should preserve that history rather than silently replacing earlier updates with the final conclusion.

The same principle governs framework migrations. Evidence collected under one version of a standard should remain associated with the requirements that governed its collection. A newer framework may introduce different controls or interpretations.

Systems such as Drata and Vanta operate in this broader space, where policy documentation, evidence collection, monitoring, and customer-facing assurance intersect.

For a technical writer, the career opportunity is significant. The work involves translating complex security and governance requirements into maintained information structures. Programming provides the tools to represent control relationships, evidence freshness, approval workflows, and authorization rules explicitly.

**Practical takeaway:** Model trust documentation around claims, controls, evidence, applicability, and time. A published statement should never be treated as permanently verified merely because its supporting evidence was valid when the page was first written.

## **5. React is increasingly useful as a language for expressing knowledge state**

There is a subtle reason React and TypeScript are valuable to technical writers beyond their usefulness for building documentation websites.

They force decisions about what states a system can represent.

Imagine a documentation dashboard with a green status indicator. What does green mean? Does it mean the page exists, that the build passed, that the source synchronized, that the content was reviewed, or that the current product behaviour was verified?

Those are different claims.

A visual interface that collapses them into one status may communicate more certainty than the underlying data supports.

TypeScript makes it possible to define the permitted states explicitly:

```
type SourceStatus =
  | "synchronized"
  | "sync-failed"
  | "unknown";

type VerificationStatus =
  | "verified"
  | "stale"
  | "unverified";
```

A React component can then present the two dimensions independently.

```
function DocumentHealth({
  sourceStatus,
  verificationStatus
}: {
  sourceStatus: SourceStatus;
  verificationStatus: VerificationStatus;
}) {
  return (
    <section aria-label="Documentation health">
      <p>Source: {sourceStatus}</p>
      <p>Verification: {verificationStatus}</p>
    </section>
  );
}
```

The programming is elementary. The information architecture is not.

A failed synchronization does not prove that the content is stale. A recent synchronization does not prove that the content is accurate. A successful build does not prove that the procedure works.

Separating these states prevents the interface from presenting one observation as proof of another.

This is also where accessibility and documentation design reinforce each other. Semantic HTML communicates structure to assistive technologies and automated testing tools. A status component should expose its meaning through text and accessible names rather than relying exclusively on colour or visual placement.

The most relevant frontend trend is therefore the increasing importance of **component contracts**: defined inputs, valid states, expected interactions, accessibility semantics, and predictable outputs.

Design-system documentation becomes especially valuable when AI tools generate interfaces using existing components. A component description must explain when to use the component, what its states mean, and which combinations are invalid.

**Practical takeaway:** Learn React by building components that communicate real system states. A small, well-modelled status interface teaches more about dependable B2B software than a visually elaborate dashboard whose labels have ambiguous meanings.

## **This week's practical build: a Documentation Evidence Gate**

The strongest small project for this week is a React and TypeScript application that evaluates whether a proposed documentation change is ready for review or publication.

The project should deliberately avoid automatic content generation in its first iteration. The goal is to establish the rules governing a change before introducing an agent capable of proposing one.

Start with a proposal object:

```
interface DocumentationProposal {
  id: string;
  documentId: string;
  baseRevision: string;
  proposedRevision: string;

  evidenceUrls: string[];

  checks: {
    links: "passed" | "failed" | "pending";
    examples: "passed" | "failed" | "pending";
  };

  reviewStatus:
    | "draft"
    | "under-review"
    | "approved"
    | "rejected";
}
```

Then implement a policy evaluator:

```
function canPublish(
  proposal: DocumentationProposal
): boolean {
  return (
    proposal.checks.links === "passed" &&
    proposal.checks.examples === "passed" &&
    proposal.reviewStatus === "approved"
  );
}
```

The important lesson is that `canPublish` evaluates a defined condition. It does not establish that the proposed content is objectively correct, nor does it perform authorization checks or publication itself.

A production system would also verify that the proposal is based on the current document revision, that the approving identity has appropriate permissions, and that the checks were performed against the exact revision being published.

Those additional requirements are where the exercise becomes a genuine systems-design problem.

### **Try the publication gate**

**Static snapshot of the default state.** The controls are inactive in this draft.

![Publication gate blocked. Link validation passed, code example validation is pending, and human review is in Draft. Code examples must pass and human approval is required.](./assets/2026-11-09-publication-gate-snapshot.png)

[Open the full-size publication gate snapshot](./assets/2026-11-09-publication-gate-snapshot.png)

In the original example, change the validation and review states to see how the policy responds.

Link validation

Passed / Failed / Pending

Code example validation

Passed / Failed / Pending

Human review

Draft

**Publication gate blocked**

The proposal has not satisfied every required condition.

Code examples must pass.

Human approval is required.

Once the deterministic rules work, add unit tests for each combination of validation and review state. Then create a React interface showing the proposal, evidence, and current decision.

The next meaningful step would be connecting the system to GitHub so a draft pull request can supply the proposed revision and CI results. An agent could eventually investigate changes and prepare proposals, while the evidence gate remains independently controlled.

This is a compact project with substantial professional value. It exercises TypeScript interfaces, state modelling, pure functions, React state, automated testing, Git workflows, and the distinction between policy evaluation and authorization.

## **The larger pattern: trustworthy automation requires explicit authority**

The developments shaping documentation engineering are converging on a common architecture.

Software changes generate events. Agents investigate possible documentation consequences. Knowledge systems retrieve supporting information. Automated checks establish narrow facts about proposed changes. Human reviewers resolve uncertainty and approve consequential updates. Publishing systems distribute the result, while monitoring identifies future drift.

The difficult work is maintaining the boundaries among those operations.

An agent can observe a mismatch without knowing which source is correct. A test can pass without proving that an entire procedure is reliable. A document can be published without being synchronized. A compliance claim can remain accurate while its evidence becomes stale.

The documentation engineer's contribution is to ensure those distinctions survive the system.

For a technical writer studying programming, this is a particularly productive direction. TypeScript helps define valid knowledge states. React makes those states understandable. Git preserves revision history. CI/CD validates selected properties of changes. APIs connect documentation to authoritative sources. Security and governance practices determine which actors may move information from one state to another.

**The concept to carry forward this week is authority separation.** The system that discovers a possible correction should not automatically be the system that approves it. The system that retrieves evidence should not silently decide its authority. And the interface that displays a successful operation should communicate exactly what succeeded.

That is how documentation automation becomes a dependable part of B2B software infrastructure, rather than a faster mechanism for producing unverified explanations. 🔬
