---
status: published
date: 2026-10-05
title: Google Docs now exposes review as structured data
summary: This week’s consequential change is not that agents can write more documentation.
tags: ["API Design", "Docs as Code"]
description: What structured reviews in Google Docs mean for documentation workflows, including review evidence, user-interface testing, and source control.
---

This week’s consequential change is not that agents can write more documentation.

It is that **review state is becoming programmable**.

Google made comments, suggestions, revision controls, and review-thread operations available through the Google Docs API and its preview MCP server. GitHub introduced code-defined dynamic workflows that can mix deterministic operations, agents, parallel work, and human pauses. GitHub also made Copilot review callable through REST and GraphQL APIs, while computer use opened a path toward testing documentation against legacy desktop interfaces.

At the same time, the September 30 Next.js security release demonstrated why documentation portals need much stronger operational discipline: several vulnerabilities could substitute content across routes, expose unpublished draft material, or leak development information through an MCP endpoint. Drata’s compliance releases showed the corresponding governance problem—standards themselves change, but evidence must remain attached to the version under which it was collected.

These releases point toward a common architecture:

```text
Agent proposes change
        ↓
Change is attached to a revision
        ↓
Automated checks gather evidence
        ↓
Review comments preserve disagreement
        ↓
Human accepts, rejects or requests work
        ↓
New authoritative revision is created
```

That is much healthier than:

```text
Agent rewrites page
        ↓
Page is published
```

The distinction is **controlled transition versus generated output**.

## Google Docs now exposes review as structured data

On September 30, Google made programmatic comments and suggestions generally available in the Google Docs API. Applications can now read anchored comment threads, create and reply to comments, edit or delete posts, write edits as suggestions, and accept, reject, or delete suggestion threads. On October 1, the preview Google Docs MCP server added corresponding comment-management operations. [developers.google.com](https://developers.google.com/workspace/docs/release-notes)

This matters because a comment is not merely text in the margin.

It has structure:

```ts
interface ReviewComment {
  documentId: string;
  anchor: DocumentRange;
  author: string;
  createdAt: string;
  status: "open" | "resolved";
  replies: Reply[];
}
```

A suggestion has even more consequential state:

```ts
interface Suggestion {
  baseRevisionId: string;
  operation: Insert | Replace | Delete;
  proposedBy: string;
  status: "pending" | "accepted" | "rejected";
}
```

When those objects are exposed through an API, documentation review can participate in workflows rather than remaining trapped inside a visual editor.

An automated system could now:

1. Draft a documentation change as a suggestion.
2. Anchor a comment explaining the evidence behind it.
3. assign a subject-matter expert;
4. watch for replies;
5. run a validation check;
6. accept the suggestion only after the required approval.

The crucial feature is that the agent’s contribution can remain explicitly provisional.

A suggested edit means:

> This is a candidate for the authoritative document.

It does not mean:

> The document now says this.

That epistemic distinction is one of the most important protections an AI documentation system can preserve.

### Revision control prevents stale agents from overwriting newer truth

The October 1 MCP update also added `writeControl` fields including `writeMode`, `requiredRevisionId`, and `targetRevisionId`. [developers.google.com](https://developers.google.com/workspace/docs/release-notes)

`requiredRevisionId` is especially important.

Suppose an agent reads revision 41:

```text
Revision 41:
API tokens expire after 24 hours.
```

While the agent is drafting, another writer creates revision 42:

```text
Revision 42:
API tokens expire after 12 hours.
```

The agent then attempts to submit an edit based on revision 41.

Without a revision check, the system might silently apply the stale change to revision 42.

With a required revision:

```text
Agent’s base:       revision 41
Current document:   revision 42
Result:             reject or require rebase
```

This is **optimistic concurrency control**, the same broad mechanism used by databases, APIs, and version-control systems to prevent one participant from unknowingly overwriting another participant’s newer work.

For a technical writer learning programming, this is an excellent example of why document collaboration is a systems problem. “Save the new text” sounds simple until several humans and agents can edit the same source simultaneously.

Then you need to represent:

- which revision was read;
- which revision was changed;
- whether the proposal still applies;
- whether conflicting changes exist;
- who is allowed to resolve them;
- what evidence accompanied the decision.

Google’s MCP tool reference now also describes annotations such as `readOnlyHint`, `destructiveHint`, `idempotentHint`, and `openWorldHint`. Those properties help an agent distinguish reading from mutation, repeatable operations from dangerous retries, and closed-system operations from calls that interact with external systems. [developers.google.com](https://developers.google.com/workspace/docs/release-notes)

The practical lesson is straightforward:

> Do not give an agent a generic `update_document` capability and assume the prompt will provide adequate governance.

The tool contract should distinguish proposing, commenting, accepting, rejecting, and directly modifying.

## A prompt is not a workflow

GitHub’s October 1 release of dynamic workflows is one of the clearest expressions yet of a principle documentation teams need to internalize.

A dynamic workflow is a program that defines how a task is performed. It can combine ordinary coded steps with one or more agents, run stages sequentially or in parallel, and pause for human input. GitHub’s examples include running release checks, asking an agent to assess failures, stopping for human review, and resuming afterward. The feature is currently in public preview. [GitHub Changelog](https://github.blog/changelog/2026-10-01-dynamic-workflows-in-copilot-cli-and-the-copilot-app/)

This is architecturally different from a large prompt.

A prompt says:

```text
Please research the release, find documentation impacts,
update the relevant pages, verify the examples, and open a PR.
```

A workflow says:

```text
1. Read changed files.
2. Extract affected public interfaces.
3. Compare them with the documentation index.
4. Run documentation tests.
5. Ask an agent to explain unresolved differences.
6. Produce structured findings.
7. Pause for a human decision.
8. Apply approved changes.
9. Run checks again.
10. Open a draft pull request.
```

The workflow defines the boundaries.

The agent supplies judgment within selected boundaries.

A documentation-oriented version might look conceptually like:

```ts
const impact = await detectDocumentationImpact(diff);

const [apiFindings, uiFindings, trustFindings] = await parallel(
  inspectApiChanges(impact),
  inspectUiChanges(impact),
  inspectTrustClaims(impact)
);

const proposal = await agentDraft({
  evidence: [apiFindings, uiFindings, trustFindings]
});

await runExamples(proposal);
await checkLinks(proposal);
await checkAccessibility(proposal);

await pauseForHumanReview(proposal);

await createDraftPullRequest(proposal);
```

Notice what the agent does not control.

It does not decide which checks exist.

It does not decide whether checks can be skipped.

It does not silently promote its own draft to authoritative content.

It operates inside an inspectable process.

That gives the team repeatability and observability. If the resulting documentation is wrong, you can ask which stage failed:

```text
Impact detection missed the page?

Evidence retrieval returned stale material?

Agent interpretation was wrong?

Automated example test was incomplete?

Human approved despite unresolved evidence?
```

With one giant prompt, those failure modes collapse into “the AI did something strange.”

For anyone studying systems development, this is the deep lesson:

> Reliability comes from decomposing a goal into states, transitions, checks, and decision rights.

Prompt craftsmanship is useful. Workflow architecture is more durable.

## Computer use could finally test GUI documentation—but only if we treat it as evidence collection

GitHub Copilot added public-preview computer use on October 1 in the Copilot CLI and Copilot application for macOS and Windows. It can inspect accessible application content and visual context, click controls, enter text, press keys, scroll, drag, and move through desktop workflows. It requests approval before controlling an application, and organizations can disable the capability. [GitHub Changelog](https://github.blog/changelog/2026-10-01-github-copilot-can-now-interact-with-desktop-apps/)

For documentation teams, the exciting use is not automatic screenshot production.

It is procedural verification.

Many B2B products still depend on:

- legacy Windows administration tools;
- desktop configuration clients;
- third-party control panels;
- enterprise applications without APIs;
- installation wizards;
- browser interfaces whose internal state is difficult to query.

Historically, a writer verified these instructions manually:

```text
Open Settings.
Select Connections.
Choose New Connection.
Enter the server address.
Select Test.
Confirm that “Connection successful” appears.
```

Computer use creates the possibility of a test that exercises the documented procedure against the interface.

The output should be evidence such as:

```ts
interface ProcedureRun {
  procedureId: string;
  productVersion: string;
  startedAt: string;
  completedAt?: string;
  result: "passed" | "failed" | "blocked";
  failedStep?: number;
  observedLabel?: string;
  expectedLabel?: string;
  screenshots: EvidenceReference[];
}
```

The valuable result is not “the agent completed the task.”

It is:

> Step four no longer matches the interface. The documentation says “New Connection,” but the current control is labelled “Add server.”

That finding can open a documentation issue without allowing the agent to rewrite the procedure automatically.

### Accessibility becomes part of testability

GitHub says computer use can read accessible application content as well as visual context. That detail matters.

A control with a meaningful accessible name gives an agent a relatively stable semantic target:

```text
button: "Add server"
```

A visually styled but semantically empty element may leave it searching by position:

```text
click approximately x=842, y=611
```

The first method can survive layout changes.

The second is brittle.

The accessibility tree is therefore becoming useful to at least three audiences:

```text
Assistive technology
Automated browser tests
Computer-use agents
```

This does not reduce accessibility to agent compatibility. Humans remain the reason to build accessible software. It does mean that well-labelled interfaces tend to be more machine-testable because they expose purpose rather than mere appearance.

A documentation engineer working with frontend teams can now make a strong operational argument:

> Semantic controls improve accessibility and make documented workflows easier to verify reliably.

## AI review is becoming an invocable service

On October 2, GitHub made Copilot code review available through its REST and GraphQL APIs. A requesting system can also specify the desired review-effort level. Separately, the default effort level changed to Balanced on September 28 unless an administrator had explicitly selected Lite. [GitHub Changelog](https://github.blog/changelog/2026-10-02-copilot-code-review-api-support-and-new-default-effort-level/)

The API is more consequential than another review button because it lets teams position AI review inside their own workflows.

A documentation pipeline could request specialized reviews after objective checks pass:

```text
Markdown builds successfully
        ↓
Links pass
        ↓
Code examples execute
        ↓
Accessibility checks pass
        ↓
Request AI semantic review
        ↓
Human evaluates findings
```

The AI reviewer might look for:

- contradictions between pages;
- unexplained terminology;
- procedures missing prerequisites;
- references to deprecated APIs;
- warning language that understates consequences;
- changes that need corresponding release notes.

The correct mental model is:

```text
AI review = findings generator
```

rather than:

```text
AI review = proof of correctness
```

An agent can flag that a command appears inconsistent with the repository. Running the command establishes whether it works. An agent can identify a possible contradiction between two pages. A product owner or authoritative specification may be needed to resolve which claim is correct.

The change in default review effort also reinforces last week’s governance lesson. A setting called `Default` is not a stable behavioural specification. GitHub changed what that default meant on September 28.

If review depth matters to a controlled process, record the explicit setting:

```yaml
documentation_review:
  reviewer: copilot
  effort: balanced
  required: true
  blocking: false
```

That is much safer than assuming the vendor’s evolving default will always match the organization’s intent.

## The Next.js security release makes documentation correctness a security property

Next.js released versions 16.3.8 and 15.5.27 on September 30 to address one high-, five medium-, and one low-severity vulnerability. Several are unusually relevant to documentation systems. [Next.js](https://nextjs.org/blog/september-2026-security-release)

Two vulnerabilities involved cache poisoning that could cause a statically generated or incrementally regenerated page to serve content belonging to another route. Another could allow a pending cache fill from an authenticated Draft Mode preview to leak unpublished material into ordinary responses and, in some circumstances, persist that material into a generated page. [Next.js](https://nextjs.org/blog/september-2026-security-release)

For a documentation portal, “content from another route” could mean:

- documentation for the wrong product;
- a different customer’s personalized content;
- instructions from another software version;
- a public page receiving gated material;
- an obsolete procedure replacing the current one.

This makes correctness and security inseparable.

A documentation team might traditionally classify “wrong page content” as an editorial defect. If cache behaviour causes one user’s content or an unpublished draft to appear for another user, it is also an authorization and confidentiality failure.

This becomes particularly important as documentation sites add:

- authenticated portals;
- customer-specific content;
- personalized examples;
- Draft Mode previews;
- embedded assistants;
- server-rendered knowledge;
- interactive API explorers.

Those sites are applications, regardless of whether most source files are Markdown.

### Even development-only MCP endpoints require threat modelling

The same Next.js release fixed a development-server MCP endpoint that did not verify request origin. A malicious website visited by a developer could potentially read development data including the local project path, source-code excerpts from error reports, route inventory, and logs. Production deployments were not affected. [Next.js](https://nextjs.org/blog/september-2026-security-release)

This is an important correction to a common assumption:

> Development tools are safe because they run locally.

A local service can still receive requests originating from a hostile webpage. If it exposes privileged project context, it needs origin controls and an appropriate trust boundary.

For documentation engineering, that means an MCP threat model should ask:

```text
Who can discover the endpoint?

Which origins can call it?

What repository information can it return?

Can it expose unpublished documentation?

Does it inherit developer credentials?

Is it present only in development?

How is it disabled or patched?
```

The practical action for teams using Next.js documentation portals is to patch to the stated fixed release for their supported branch and review whether Draft Mode, remote image optimization, Cache Components, or the development MCP endpoint appear in their architecture.

More broadly, documentation ownership must include dependency maintenance. A beautiful, accurate portal running a vulnerable framework is not a healthy documentation system.

## Compliance frameworks need migration semantics, not silent replacement

Drata’s October 2 AIUC-1 update provides an excellent example of version-aware compliance design.

AIUC publishes a new AIUC-1 version quarterly. Drata says customers remain on the version associated with their certification cycle, retaining their current audit work and evidence. The newer version appears when it becomes applicable to the customer’s next annual certification rather than replacing the active framework immediately. [Drata Product Updates](https://drata.com/updates/aiuc-1-version-update-july-2026)

This resembles a database or API migration.

A dangerous compliance implementation would do this:

```text
Current framework updated
        ↓
Old requirements disappear
        ↓
Existing evidence becomes ambiguously attached
```

A version-aware implementation does this:

```text
AIUC-1 version A
    ├── requirements
    ├── controls
    ├── evidence
    └── certification period

AIUC-1 version B
    ├── revised requirements
    ├── revised mappings
    └── future applicability
```

Evidence remains meaningful because its governing requirement remains identifiable.

This principle applies to every living policy corpus:

- security frameworks;
- software requirements;
- product documentation;
- API versions;
- accessibility standards;
- internal operating procedures.

Never silently rewrite the rule and leave the old evidence attached as though nothing changed.

A mature knowledge object needs fields such as:

```ts
interface GovernedRequirement {
  framework: string;
  frameworkVersion: string;
  requirementId: string;
  effectiveFrom: string;
  effectiveUntil?: string;
  applicability: string[];
  supersedes?: string;
}
```

The evidence relationship should point to the versioned requirement:

```ts
interface EvidenceRecord {
  requirementId: string;
  frameworkVersion: string;
  observedAt: string;
  source: string;
  result: "supports" | "contradicts" | "inconclusive";
}
```

That is how compliance documentation becomes auditable instead of merely current-looking.

### The EU Cyber Resilience Act pulls product documentation into compliance architecture

On September 29, Drata added an EU Cyber Resilience Act framework covering the Act’s 22 Annex I cybersecurity requirements, along with mapped controls, policy templates, and continuous evidence. Drata highlights secure development, vulnerability handling, security updates, support periods, software bills of materials, and documentation among the cross-functional responsibilities. Broader requirements become applicable on December 11, 2027, while some reporting obligations are already active. [Drata Product Updates](https://drata.com/updates/eu-cyber-resilience-act-eu-cra)

The notable shift is that trust documentation can no longer live solely in a compliance department.

A product’s public and internal knowledge must connect:

```text
Product requirement
        ↓
Engineering implementation
        ↓
Security test
        ↓
Vulnerability process
        ↓
Support commitment
        ↓
Technical documentation
        ↓
Compliance evidence
```

For technical writers, this creates work around lifecycle claims:

- Which product versions receive security updates?
- For how long?
- How are vulnerabilities reported?
- Which dependencies are included?
- What happens when a component reaches end of support?
- Which installation configurations remain secure?
- Which claims are customer-facing, regulatory, or internal?

These are documentation questions whose answers now need control ownership and evidence.

## Rich-text editing and Markdown can coexist if the source remains stable

Drata also added a rich-text editor to SafeBase Trust Centers on September 28. Writers can switch between Markdown and rich-text modes without losing content; both modes save to Markdown underneath. [Drata Product Updates](https://drata.com/updates/rich-text-editor-for-trust-centers)

This is a modest feature with a sound architectural principle:

```text
Multiple editing experiences
          ↓
One durable representation
```

A compliance specialist can work visually.

A technical writer can edit Markdown.

Automation can inspect or transform the Markdown.

Version-control systems can produce meaningful diffs.

The rendered trust center receives the same underlying content.

The limitation is equally instructive: the rich-text editor cannot create new tables yet, although it can edit existing ones, and it warns the user when switching modes around table content. [Drata Product Updates](https://drata.com/updates/rich-text-editor-for-trust-centers)

Round-trip editing is difficult because every editor needs to preserve structures it may not fully understand. If a visual editor silently discards unfamiliar Markdown, it corrupts the source.

A safe multi-editor system therefore needs:

- a canonical representation;
- lossless round-tripping for supported structures;
- explicit warnings for partially supported structures;
- tests ensuring one editor does not rewrite untouched content;
- visible diffs before consequential publication.

This is precisely the kind of mundane engineering that determines whether a knowledge system remains trustworthy after several years of use.

## What I would build this week: a Reviewable Documentation Change Pipeline

The best portfolio exercise this week is a small React and TypeScript application that models a documentation change as a governed state transition.

Use four objects:

```ts
interface DocumentRevision {
  id: string;
  documentId: string;
  body: string;
  createdAt: string;
}

interface Suggestion {
  id: string;
  documentId: string;
  baseRevisionId: string;
  proposedBody: string;
  proposedBy: "human" | "agent";
  status: "pending" | "accepted" | "rejected" | "conflicted";
}

interface ReviewComment {
  id: string;
  suggestionId: string;
  author: string;
  message: string;
  resolved: boolean;
}

interface VerificationCheck {
  suggestionId: string;
  type: "links" | "examples" | "accessibility" | "product-version";
  result: "pending" | "passed" | "failed";
  evidence?: string;
}
```

Then enforce a few important rules:

```text
A suggestion must name its base revision.

A stale base revision produces “conflicted.”

Failed checks prevent acceptance.

Open review comments remain visible.

An agent may propose but cannot approve its own change.

Acceptance creates a new immutable revision.
```

The UI only needs three panels:

```text
Current document

Proposed change and review discussion

Verification evidence
```

This project is small enough to finish but conceptually rich. It teaches:

- TypeScript unions and interfaces;
- state transitions;
- optimistic concurrency;
- derived React state;
- immutable records;
- validation logic;
- role-based permissions;
- review UX;
- the difference between proposal and authority.

It also gives you a much stronger portfolio story than “I built a Markdown editor.”

You built a system that answers:

> How can a human and an agent collaborate on documentation without confusing generated text with approved knowledge?

## The field is moving from generation toward controlled knowledge change

The last several months established that agents can retrieve documentation, generate drafts, inspect repositories, and invoke tools.

This week sharpened the next problem.

Once agents can participate in real work, the system must preserve:

```text
Base revision
Proposed change
Evidence
Discussion
Decision
New revision
```

Google Docs is exposing those review primitives through APIs and MCP. GitHub is allowing teams to encode multi-stage agent workflows and invoke review services programmatically. Computer use may make GUI procedures testable, while also rewarding accessible interface semantics. Next.js demonstrated that incorrect content delivery, draft leakage, and development-tool exposure can become security failures. Drata showed why evolving standards need explicit versions and why evidence cannot be casually migrated across them.

The durable career opportunity is therefore becoming clearer.

A documentation engineer does not merely help an AI produce better sentences.

They help design the machinery that answers:

- What source did the agent inspect?
- Which revision was current?
- Was the proposed change applied or merely suggested?
- What evidence supports it?
- Which checks ran?
- Who reviewed the disagreement?
- Which framework version governed the decision?
- Can the resulting knowledge be delivered without leaking, substitution, or stale-cache failures?

That is documentation as a controlled system of knowledge change.

And it is exactly where writing judgment and programming discipline become more valuable together.
