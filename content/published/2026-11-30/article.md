---
status: published
date: 2026-11-30
title: When documentation becomes executable, who maintains the instructions?
summary: The emerging relationship between procedural knowledge, agent orchestration, software contracts, and organizational authority.
tags: ["Docs as Code", "Governance", "Verification"]
description: How teams can maintain executable documentation with independent verification, publisher identity, and a review process that handles uncertainty.
---

*The emerging relationship between procedural knowledge, agent orchestration, software contracts, and organizational authority.*

There is a rather fascinating inversion occurring in technical documentation.

Historically, programmers wrote instructions for computers, and technical writers wrote instructions for people operating those computers. The two disciplines occupied adjacent but reasonably distinct territories. A function performed an operation; a documentation page explained how and why somebody might invoke it.

AI agents are making that boundary increasingly permeable.

A Markdown file can influence which tools an agent invokes. A repository instruction can determine how it reviews a pull request. A documented procedure can become the basis for an automated sequence of operations. A design-system reference can influence the actual construction of a frontend application.

The documentation itself has not necessarily become executable in the traditional computational sense. Rather, it has become an input to a system capable of execution.

That is a consequential distinction. It means that documentation quality increasingly affects operational behaviour, and that an ambiguous instruction can introduce something resembling a software defect.

This week's briefing examines the implications of that transition, particularly for someone moving from professional technical writing into software development and documentation engineering.

Reporting period: November 23–29, 2026. Fresh primary-source announcements were relatively sparse in the initial research. This edition distinguishes dated developments from longer-term architectural analysis rather than manufacturing a week's worth of releases.

## **1. The most consequential release this week: Anthropic's Claude Ship**

On November 23, Anthropic introduced Claude Ship, a collection of agents designed to participate in the software delivery process beyond initial code generation.

The offering combines its existing Code Review capability with two new beta capabilities: PR Steward, which helps address problems arising during pull-request review, and Claude Approvals, which can approve routine changes according to organizational policy. It is available to Claude Team and Enterprise customers working with GitHub repositories.

*Source: investing.com.*

The three capabilities correspond to three fundamentally different responsibilities.

**Code Review**

Identifies potential defects in a proposed change.

Responsibility: investigation

**PR Steward · Beta**

Addresses failed checks, merge conflicts, and review feedback.

Responsibility: remediation

**Claude Approvals · Beta**

Evaluates whether routine changes satisfy team-defined approval policies.

Responsibility: delegated decision-making

The third responsibility is the most consequential.

Until recently, the dominant model of AI-assisted software development preserved a relatively clear boundary: the agent proposed a change, and a human decided whether to accept it.

Claude Approvals introduces a more explicit mechanism for delegating some of that decision-making. Teams can configure approval criteria, including review findings and natural-language classifications, while escalating riskier changes to human reviewers.

This brings us to an interesting problem in documentation engineering: **how do we write a policy that another system can reliably apply?**

Consider the following instruction:

> Automatically approve minor documentation changes that do not affect product behaviour.

A human technical writer might have a reasonably good intuitive understanding of this sentence. An automated approval system must interpret several ambiguous concepts.

What constitutes a minor change? Does replacing a single word count? What if that word changes a permission requirement from optional to mandatory? What if a correction changes the documented retention period from 30 days to 90 days?

The textual size of a change has almost no necessary relationship to its semantic consequences.

A one-character change in an API example could alter an endpoint. A one-word change in a security statement could expand a company's apparent contractual commitment. Conversely, a substantial rewrite might improve readability without changing a single technical claim.

### **Documentation changes require semantic classification**

Consider four hypothetical pull requests:

| Proposed change                              | Lines changed | Potential risk |
| -------------------------------------------- | ------------- | -------------- |
| Rewrite an introductory tutorial             | 180           | Low            |
| Change a retention period from 30 to 90 days | 1             | High           |
| Correct a heading typo                       | 1             | Low            |
| Change an authentication prerequisite        | 3             | High           |

A policy based on diff size would perform poorly here.

A more meaningful classification system would consider the type of claim affected, the intended audience, the authority of the supporting evidence, and the consequences of publishing an incorrect statement.

The policy itself therefore becomes a technical artifact requiring careful maintenance.

```
documentation_policy:
  automatic_approval:
    allowed:
      - spelling
      - formatting
      - verified_link_repair

  human_review_required:
    - security_claims
    - permission_requirements
    - product_limits
    - contractual_commitments
    - destructive_operations
    - compliance_statements
```

This is an illustrative policy schema, rather than an actual Claude Approvals configuration.

Its purpose is to show how editorial judgment can be translated into structured decision criteria.

The important career implication is that organizations will need people who understand both the semantics of technical information and the behaviour of automated systems applying policies to that information.

That is a remarkably natural extension of technical writing into software governance.

**Practical takeaway:** Learn to distinguish textual changes from semantic changes. When designing documentation approval workflows, classify changes according to their consequences rather than their size.

## **2. Docs-as-code: the emerging problem of correlated verification**

Last week's briefing examined GitHub Copilot Evals, introduced in public preview on November 17. The underlying project repository provides a particularly useful technical reference for understanding how evaluation infrastructure is being assembled.

GitHub's implementation supports reusable evaluation definitions, saved results, automation blueprints, local execution, and an MCP server. It allows developers to compare the behaviour of customized agents before and after changes to their instructions or configuration.

*Source: GitHub Changelog.*

Combined with this week's Claude Ship announcement, it suggests an increasingly complete automated workflow:

![An agent proposes documentation, a reviewer investigates, an agent repairs defects, policy evaluates eligibility, and the approved revision is published.](./assets/2026-11-30-automated-workflow.svg)

Conceptual architecture for agent-assisted documentation delivery.

At first glance, this looks like a system with multiple layers of quality assurance.

But what happens when all the agents rely on the same incorrect source?

Imagine that a documentation generator retrieves an obsolete API specification. A reviewing agent retrieves the same specification and concludes that the proposed documentation is accurate. A remediation agent corrects a formatting problem. An approval agent sees that the review passed and approves publication.

Every participant behaved consistently with its available information.

The resulting documentation is still wrong.

This is a **common-mode failure**: several apparently independent safeguards fail because they share an underlying dependency.

The presence of multiple reviewers does not necessarily establish independent verification. Two agents consulting the same outdated specification are reproducing the same evidentiary limitation.

### **Independence matters more than reviewer count**

Consider an API guide that claims an endpoint returns HTTP status `201` after creating a resource.

An agent can verify this claim against an OpenAPI specification. Another agent can examine the implementation. A deterministic integration test can invoke the endpoint in a controlled environment.

These checks have different evidentiary value.

The specification describes the declared contract. The implementation provides evidence about the intended execution path. The integration test observes actual behaviour under particular conditions.

If all three agree, we have a stronger basis for confidence than if three agents simply agree after reading the specification.

### **Correlated versus independent verification**

![Three agents share one obsolete specification in correlated verification. Complementary verification compares the API contract, source code, and runtime tests.](./assets/2026-11-30-verification.svg)

Even complementary evidence can share dependencies, and a runtime test only establishes behaviour within its tested conditions. Nevertheless, explicitly diversifying evidence sources makes the verification process substantially more informative.

This is where a documentation engineer can bring a different perspective to automated review.

Instead of asking how many agents reviewed a document, ask which independent observations support its claims.

**Practical takeaway:** Build documentation evaluations around evidence diversity. For technical claims, combine declared contracts, implementation inspection, and executable tests wherever feasible.

## **3. Developer portals: separating discovery from authority**

A continuing architectural concern in developer portals is the assumption that information becomes more trustworthy when it becomes easier to retrieve.

Search improvements, vector databases, MCP servers, and AI assistants make information more accessible. But accessibility and authority are independent properties.

An obsolete troubleshooting guide might be the most semantically relevant document for a particular question. It might contain precisely the vocabulary the developer uses. It might even be the most frequently retrieved result.

None of those properties establishes that its instructions remain supported.

The problem becomes more pronounced as organizations connect agents to several knowledge systems simultaneously.

Imagine a developer portal containing a software catalog, API references, runbooks, architecture decisions, release notes, and historical support discussions. Each collection has a legitimate purpose, but each represents a different kind of knowledge.

A release note records a change at a particular point in time. An architecture decision record explains why a decision was made. An API reference describes a supported contract. A runbook describes an operational procedure under particular conditions.

These artifacts should remain distinguishable after indexing.

### **A better model for knowledge retrieval**

Consider the following relational design:

![One knowledge source can have many documents. Each document can have many revisions, and each revision can have many retrieval events.](./assets/2026-11-30-document-provenance-model.svg)

[Open the full-size document provenance model](./assets/2026-11-30-document-provenance-model.svg)

Illustrative relational model for preserving document provenance and retrieval history.

The significant relationship is between a retrieval event and a particular document revision.

If an agent answers a question using revision 12 of a guide, the system should be able to identify revision 12 even after revision 13 has been published.

Otherwise, an investigator examining the answer later may open the current document and find entirely different information from what the agent originally consumed.

The system has lost part of its historical context.

A URL alone is often insufficient provenance because the content at that URL can change. Revision identifiers, commit hashes, immutable artifact identifiers, and content hashes provide stronger references.

This is a useful application of relational database concepts to documentation systems. Primary keys identify entities. Foreign keys preserve relationships. Revision records preserve changes over time. Retrieval events record which representation of knowledge was actually consumed.

For someone with technical-writing experience who is studying databases and programming, this is fertile ground. Information architecture becomes considerably more powerful when it can be expressed through persistent relationships rather than navigation hierarchies alone.

**Practical takeaway:** Explore developer portals such as [Backstage](https://backstage.io/docs/) with particular attention to catalog metadata, ownership, document relationships, and the distinction between canonical content and supporting material. The data model beneath the portal deserves as much attention as the interface.

## **4. Trust and compliance: the identity of the publisher matters**

One relevant development from the preceding reporting period deserves closer examination.

On November 19, GitHub expanded support for streaming enterprise audit logs to Amazon S3 using OpenID Connect for GitHub Enterprise Cloud customers with data residency. This allows eligible organizations to authenticate the streaming integration without storing long-lived AWS credentials on GitHub.

*Source: github.blog.*

This is a relatively narrow infrastructure announcement, but it connects directly to an increasingly important concern in documentation automation: machine identity.

Suppose an automated documentation workflow performs the following operations:

1. Retrieves internal product information.
2. Generates a customer-facing security statement.
3. Creates a pull request.
4. Obtains approval.
5. Publishes the updated statement.

Each operation requires some form of authority. The agent may need read access to internal systems, write access to a repository, and permission to initiate a publication workflow.

If the automation operates using a long-lived credential belonging to an employee, several problems arise. The credential may have permissions unrelated to the task. Its lifecycle may be tied to the employee's account. Investigators may have difficulty distinguishing the employee's actions from the automation's actions.

Federated identity offers a different architectural approach.

Rather than maintaining a permanent secret in the automation environment, an eligible workload can establish its identity and obtain temporary credentials according to configured trust relationships.

![Automation obtains an identity token from an identity provider. A trust policy validates the claims before temporary scoped credentials allow an operation and audit record.](./assets/2026-11-30-workload-identity.svg)

Simplified workload identity federation pattern.

Temporary credentials reduce certain risks associated with persistent secrets. They do not eliminate the need for restrictive permissions, correct trust policies, monitoring, or audit trails.

The architectural lesson is that the identity performing an operation should be independently distinguishable from the person who requested or approved it.

### **What this means for trust documentation**

A customer-facing security statement should ideally have an attributable publication history.

An organization should be able to establish who drafted it, which evidence supported it, which identity verified the evidence, who approved publication, and which service performed the actual deployment.

This resembles a chain of custody for technical knowledge.

```
interface PublicationEvent {
  documentRevisionId: string;

  initiatedBy: string;
  executedBy: string;
  approvedBy: string;

  evidenceIds: string[];

  publishedAt: string;
  commitSha: string;
}
```

These identities need not belong to three different people. Some may represent automated services. The important point is that the responsibilities are represented separately.

In B2B software, particularly where security assurances and compliance obligations intersect, that distinction can become essential during an audit or incident investigation.

Given your previous experience in security and trust documentation, workload identity and authorization architecture are especially worthwhile areas to study. They connect your existing professional knowledge to the infrastructure supporting modern software delivery.

**Practical takeaway:** Study OpenID Connect, workload identity federation, service accounts, role-based access control, and audit logging as interconnected concepts. Together, they explain how an organization establishes who or what performed an operation and under whose authority.

## **5. React and frontend engineering: representing uncertainty without corrupting the data model**

I did not verify a new React core release during this week's reporting period, so the frontend section will concentrate on a practical architectural problem rather than manufacture a framework announcement.

One of the most useful things a technical writer can learn from React is the distinction between stored state and derived state.

Consider a trust center displaying whether supporting evidence remains current.

A beginner might define an object like this:

```
interface Evidence {
  verifiedAt: string;
  expiresAt: string;
  isExpired: boolean;
}
```

At first glance, this looks perfectly reasonable.

But `isExpired` is determined by the expiration date and the current time. Storing it independently introduces the possibility that the fields will disagree.

The evidence could expire at midnight while `isExpired` remains `false` because nothing updated the database.

The system now contains contradictory representations of the same condition.

A stronger model stores the underlying facts and derives the current status.

```
interface Evidence {
  verifiedAt: string | null;
  expiresAt: string | null;
}

function getEvidenceStatus(
  evidence: Evidence,
  now: Date
): "current" | "expired" | "unknown" {
  if (!evidence.verifiedAt || !evidence.expiresAt) {
    return "unknown";
  }

  const verified = Date.parse(evidence.verifiedAt);
  const expiry = Date.parse(evidence.expiresAt);

  if (
    !Number.isFinite(verified) ||
    !Number.isFinite(expiry) ||
    verified > now.getTime() ||
    expiry < verified
  ) {
    return "unknown";
  }

  return now.getTime() >= expiry
    ? "expired"
    : "current";
}
```

The React component receives the evidence and communicates its derived condition.

```
function EvidenceStatus({
  evidence,
  now
}: {
  evidence: Evidence;
  now: Date;
}) {
  const status = getEvidenceStatus(evidence, now);

  return (
    <section aria-label="Evidence validity">
      <p>Verified: {evidence.verifiedAt ?? "Unknown"}</p>
      <p>Expires: {evidence.expiresAt ?? "Unknown"}</p>
      <p>Status: {status}</p>
    </section>
  );
}
```

A production application would additionally need to update its current-time input appropriately, establish timezone conventions, and enforce relevant policies on the server.

The useful lesson is that the frontend presents a conclusion derived from underlying facts.

## **Derived-evidence-status lab**

**Static snapshot of the original lab.** The date slider and checkbox are inactive in this draft.

![The record was verified November 1 and expires November 25. With a simulated date of November 20 and a verification record available, the result is Current.](./assets/2026-11-30-derived-evidence-status-snapshot.png)

[Open the full-size derived-evidence-status snapshot](./assets/2026-11-30-derived-evidence-status-snapshot.png)

Simulated November 2026 evidence record

Verification date

**November 1**

Expiration date

**November 25**

Simulated current date

**November 20**

Nov 1

15

25

30

Verification record available

## **Current**

The verification record is available and within its validity period.

The status is recalculated from the inputs. It is never independently edited.

In the original lab, move the simulated date past November 25 and then remove the verification record.

Notice that the system can represent an expired record and an unknown verification condition differently.

That distinction has real consequences in enterprise software. An expired security assessment does not necessarily mean the underlying control has failed. It means the available assessment no longer establishes current verification.

The frontend must preserve that meaning.

This is why React is an interesting tool for technical writers. It makes information architecture tangible. The semantics of a status become something a developer can represent, test, and display.

Recommended primary reading: [React: Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure).

## **6. AI knowledge engineering: documentation for an audience that can act**

The traditional technical-writing discipline distinguishes audiences according to expertise, goals, permissions, and context.

Agent-facing documentation introduces another dimension: the reader may possess tools that can modify the system being described.

Consider a conventional API operation description:

```
deleteWorkspace

Deletes the specified workspace.
```

This may be technically correct, but it is operationally inadequate.

A human developer might recognize that deletion warrants further investigation. An agent may interpret the description as sufficient information to select and invoke the operation.

A more complete description would communicate the consequences, required permissions, confirmation conditions, and whether recovery is possible.

```
operation: deleteWorkspace

description: >
  Permanently deletes a workspace and its
  associated resources.

required_permission: workspace.delete

side_effects:
  - removes workspace
  - removes associated resources

reversible: false

confirmation_required: true
```

Again, this is an illustrative metadata model, rather than a standardized MCP or OpenAPI schema.

The critical distinction is that descriptive metadata does not itself enforce the policy.

An agent can misunderstand a description. A malicious client can ignore it entirely. The application must independently enforce authorization and any required confirmation mechanism.

This gives us three distinct layers:

**Descriptive layer**

Documentation explains what an operation does and when it is appropriate.

**Decision layer**

The agent interprets the request and determines whether to propose the operation.

**Enforcement layer**

The application validates authorization, prerequisites, and execution constraints.

An organization's documentation should accurately describe the enforcement layer, while the enforcement layer remains responsible for its own behaviour.

This is particularly relevant to MCP tool descriptions and agent skills. As these artifacts become more influential in automated workflows, writers need to understand which instructions are advisory, which conditions are machine-validated, and which guarantees are enforced by the underlying application.

Useful primary references include the [Model Context Protocol specification](https://modelcontextprotocol.io/specification) and the [OpenAPI specification](https://spec.openapis.org/oas/latest.html).

**Practical takeaway:** When documenting an operation, think beyond its inputs and outputs. Document its preconditions, postconditions, side effects, authorization requirements, and failure behaviour. These concepts connect API documentation directly to software contracts and systems design.

# **This week's portfolio project: a semantic documentation review gate**

Rather than starting another sprawling application, I would take this week's ideas and implement one small, deliberately bounded program.

Its purpose is to determine whether a proposed documentation change qualifies for automatic approval or requires further investigation.

You could implement it in TypeScript and React, or in C# using the programming concepts you are currently developing.

The interesting part is the decision logic. The interface can remain extremely simple.

## **The prototype**

## **Documentation Review Gate**

**Static snapshot of the original policy evaluator.** The controls and JSON copy button are inactive in this draft.

![A low-risk spelling or formatting change with verified evidence and passing automated validation is eligible for automatic approval under the illustrative policy.](./assets/2026-11-30-documentation-review-gate-snapshot.png)

[Open the full-size Documentation Review Gate snapshot](./assets/2026-11-30-documentation-review-gate-snapshot.png)

Change classification

Spelling or formatting

Broken link repair

Security or compliance claim

Permission requirement

Product limitation

Destructive operation

Supporting evidence

Verified / Unknown / Conflict

Automated validation

Passed / Failed / Pending

Required human approval obtained

Semantic risk classification

Low risk

## **Eligible for automatic approval**

All conditions of this illustrative policy have been satisfied.

Copy decision record as JSON

In the original prototype, try changing the classification from formatting to a security claim without changing any other inputs.

The decision changes because the system evaluates the meaning of the change rather than its textual size.

That is the core idea.

### **The underlying TypeScript**

```
type ChangeType =
  | "formatting"
  | "link"
  | "security"
  | "permission"
  | "limit"
  | "deletion";

interface DocumentationChange {
  type: ChangeType;
  evidenceVerified: boolean;
  testsPassed: boolean;
  humanApproved: boolean;
}

function requiresHumanReview(
  type: ChangeType
): boolean {
  return [
    "security",
    "permission",
    "limit",
    "deletion"
  ].includes(type);
}

function canPublish(
  change: DocumentationChange
): boolean {
  if (!change.evidenceVerified) return false;
  if (!change.testsPassed) return false;

  if (requiresHumanReview(change.type)) {
    return change.humanApproved;
  }

  return true;
}
```

There are several important limitations in this first implementation.

The classification is supplied by the caller, so the program does not establish whether a change really belongs to its assigned category. The human approval flag does not identify an authorized reviewer. The evidence flag does not preserve the source or revision of the evidence. The function evaluates eligibility without performing publication.

These limitations are valuable because they give you an orderly progression for extending the system.

First, make the decision function work. Then write unit tests. Introduce persistent evidence records. Associate approval with an identity and an exact document revision. Finally, connect the application to GitHub.

Only after those foundations are established would I introduce an AI classifier.

The classifier could suggest that a proposed change affects a security claim. The policy evaluator would independently determine what that classification requires. If the classification is uncertain, the workflow could escalate the change rather than assume it is safe.

That separation gives you a compact but genuinely sophisticated documentation engineering project.

## **A 60-minute development sprint**

0–10 min

**Define the change types and data model.**

TypeScript interfaces or C# enums

10–25 min

**Implement the policy evaluation function.**

Boolean logic and separation of concerns

25–40 min

**Write six representative test cases.**

Unit testing and boundary conditions

40–55 min

**Build the minimal interactive interface.**

React state or WPF event handling

55–60 min

**Commit the prototype and document its limitations.**

Git and technical communication

This is small enough to complete in a focused session, while exercising concepts that transfer directly to professional documentation infrastructure.

## **What deserves your attention this week**

**Anthropic Claude Ship**

Study the separation between automated investigation, remediation, and approval. This is the most consequential newly reported development for documentation workflows this week.

[November 23 Reuters coverage](https://www.reuters.com/business/anthropic-launches-claude-ship-help-developers-ship-code-faster-2026-11-23/)

**GitHub Copilot Evals**

Examine how reusable evaluation definitions, test fixtures, and saved results can turn editorial expectations into repeatable tests.

[Implementation repository](https://github.com/github/evals)

**Workload identity federation**

Understand temporary credentials, trust relationships, and the attribution of automated operations. This is particularly relevant to security documentation and governance engineering.

[GitHub's November 19 infrastructure update](https://github.blog/changelog/2026-11-19-s3-audit-log-streaming-with-openid-connect-expands-to-ghe-com/)

**React state architecture**

Study the relationship between authoritative data, derived state, and presentation. Apply it to a documentation or compliance dashboard.

[Official React learning guide](https://react.dev/learn/choosing-the-state-structure)

# **The larger pattern: documentation as institutional decision infrastructure**

There is a recurring observation throughout these weekly briefings that is becoming increasingly difficult to ignore.

Technical documentation is gradually acquiring responsibilities that previously belonged to several separate organizational systems.

It describes software behaviour. It preserves technical decisions. It provides instructions to automated agents. It communicates security assurances. It supplies evidence for reviews. It influences which actions are considered appropriate.

And now, through policy-driven approval systems, some forms of written instruction are beginning to influence whether proposed changes become part of the production system.

This is an expansion of the consequences of writing.

A poorly written tutorial might confuse a developer. A poorly specified agent instruction might repeatedly generate defective changes. A poorly designed approval policy might authorize those changes. A poorly modelled trust interface might communicate certainty that the underlying evidence cannot support.

The technical writer's traditional concerns with precision, context, audience, authority, and maintainability become more important under these conditions.

Programming supplies mechanisms for expressing those concerns in new ways.

A database preserves provenance. A type system constrains permitted states. A test suite evaluates observable behaviour. An authorization system enforces decision rights. A React component communicates the resulting state. An automation pipeline coordinates the operations.

Each mechanism addresses a problem that technical writers have encountered for decades, but historically had limited ability to solve through prose alone.

That is what makes documentation engineering such an interesting career direction for someone who already understands enterprise technical communication and is acquiring programming skills.

You are learning the machinery through which editorial judgment can become an architectural property of a system.

**The concept to carry forward this week is semantic governance:** establish what a piece of information means, what consequences follow from changing it, what evidence supports it, and which actors have authority over its lifecycle.

The emerging documentation engineer will need to understand how to write the explanation, how to model the knowledge, and how to build the system that maintains the relationship between them.

That is a considerably more interesting professional future than simply producing more documentation in less time. 🔬
