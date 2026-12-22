---
status: published
date: 2026-08-17
title: Backstage just showed us what an agent-enabled developer portal actually requires
summary: For several months, developer documentation has been moving toward machine-readable delivery, AI retrieval, docs-as-code automation, developer portals, and compliance evidence. Those once looked like parallel trends…
tags: ["AI Agents", "Developer Portals"]
description: What Backstage reveals about agent-enabled developer portals, including typed documentation, API behaviour checks, provenance, and evidence.
---

This week, the most important signal is convergence.

For several months, developer documentation has been moving toward machine-readable delivery, AI retrieval, docs-as-code automation, developer portals, and compliance evidence. Those once looked like parallel trends. They increasingly look like parts of the same architecture: **organizations are beginning to build governed knowledge systems in which documentation, configuration, product behavior, AI agents, and evidence can be checked against one another.**

The interesting career consequence is that “documentation engineer” is starting to describe something more specific than “technical writer who can code.” It describes someone who can engineer the mechanisms by which product knowledge remains **authoritative, retrievable, testable, permission-aware, and explainable**.

That is where I would concentrate your programming education.

## 1. Backstage just showed us what an agent-enabled developer portal actually requires

Backstage 1.53 contains a seemingly technical change that is much more consequential than it first appears: its MCP actions backend has removed the old Server-Sent Events transport and now requires MCP clients to use Streamable HTTP. At the same time, Backstage has been formalizing how actions exposed to AI clients describe whether they are read-only, destructive, or idempotent. The defaults are deliberately conservative: if the portal does not explicitly specify those properties, clients should assume an action may be destructive and non-idempotent. [Backstage](https://backstage.io/docs/next/releases/v1.53.0/)

That gives us a much clearer picture of where developer portals are heading.

A traditional developer portal primarily exposes **information**:

```text
Service
Owner
Repository
Documentation
API
Runbook
Deployment
```

An agent-enabled portal exposes **capabilities**:

```text
Find this service.

Create a service.

Retrieve its documentation.

Open a deployment.

Modify metadata.

Run a scaffolding template.

Query the catalog.

Perform an operational action.
```

The moment the portal crosses that boundary, documentation becomes part of the safety architecture.

Suppose an MCP tool is called:

```text
catalog.updateEntity
```

Its documentation cannot merely say:

> Updates an entity in the catalog.

The agent needs operational semantics. Does it change persistent state? Can it safely retry the request? Does it require confirmation? Which entity types may be affected?

Backstage is now encouraging action authors to describe precisely these characteristics so clients can make sensible decisions before invoking a tool. [Backstage](https://backstage.io/docs/ai/mcp-actions/)

Conceptually, an action contract begins to look like:

```yaml
name: catalog.updateEntity

readOnly: false
destructive: true
idempotent: false

requiresConfirmation: true

permissions:
  - catalog.entity.update
```

This is enormously interesting from a technical-writing perspective because the familiar documentation concept of **task classification** has become executable metadata.

Writers have always distinguished between:

> View a user.

> Create a user.

> Delete a user.

Humans infer the increasing consequences of those verbs.

Software agents cannot safely rely on that inference.

The semantics must become explicit.

### The deeper lesson

For decades, technical writers have worked on the layer where software behavior becomes understandable language.

Agent systems now require the inverse operation:

> understandable language → explicit machine semantics

That makes technical-writing judgment surprisingly useful in API and tool design.

Consider the subtle distinction between:

```text
readOnly
```

and:

```text
idempotent
```

A request can modify data while still being idempotent.

Setting:

```text
status = "archived"
```

twice produces the same result as setting it once.

But:

```text
incrementDownloadCount()
```

does not.

That distinction matters if an agent encounters a network error and considers retrying an operation.

Suddenly, concepts you encounter in programming courses such as HTTP methods, side effects, state mutation, authorization, and error handling become part of documentation design.

This is precisely the sort of territory where a documentation engineer becomes more valuable than either a conventional writer or a conventional frontend developer operating alone.

---

# 2. Backstage's other significant change points toward **typed documentation infrastructure**

Backstage 1.53 also tightened configuration validation. TypeScript configuration schemas can now resolve imported types rather than silently treating them as unconstrained values. Backstage additionally added linting to catch imports in configuration declaration files that could break schema loading downstream. [Backstage](https://backstage.io/docs/next/releases/v1.53.0/)

This sounds like plumbing.

It is actually an excellent example of a principle that documentation systems should increasingly steal from software engineering:

> **Make invalid knowledge difficult to represent.**

Traditional documentation often depends on prose discipline.

Imagine every page has front matter:

```yaml
product: Payments
version: four-point-two
status: sorta-current
owner: maybe-integrations
```

A human can read it.

A machine can ingest it.

Everything seems fine.

Until six months later you want to filter all documentation where:

```text
version >= 4.0
```

Now your architecture discovers that “four-point-two” is not data. It is an anecdote wearing YAML.

The better approach is schema validation.

```ts
type DocumentationRecord = {
  product: string;
  version: string;
  status:
    | "draft"
    | "published"
    | "deprecated";

  owner: string;

  lastVerified: string;
};
```

Now your docs build can reject:

```yaml
status: sorta-current
```

before it ever reaches production.

That changes docs-as-code rather profoundly.

Early docs-as-code focused on the **workflow**:

```text
Markdown
+
Git
+
Pull requests
+
CI
```

The next layer is about the **integrity of the information itself**:

```text
Markdown
+
Structured metadata
+
Schemas
+
Validation
+
Derived behavior
+
Git
+
CI
```

That is a more sophisticated system.

And this is where TypeScript becomes unexpectedly relevant to technical writers.

You do not need TypeScript because curly braces are fashionable.

You need it because a documentation platform increasingly contains concepts such as:

```ts
Document
ProductVersion
Owner
Audience
ComplianceControl
APIEndpoint
AgentPermission
LifecycleStatus
```

Those are domain objects.

Schemas let you state what those objects are allowed to contain.

Once you do that, the system can catch some information-architecture problems mechanically rather than relying on someone remembering a paragraph in the style guide.

### This is worth remembering

A style guide says:

> Every published document must have an owner.

A schema says:

```ts
owner: string;
```

A validator says:

```text
BUILD FAILED

docs/authentication/api-keys.md
Missing required property: owner
```

That progression is documentation engineering in miniature.

The policy moved from prose → structure → enforcement.

---

# 3. API documentation is moving from **specification correctness to observed-behavior correctness**

One of the more consequential docs-as-code developments worth keeping in view is Redocly's new proxy-and-drift workflow. Its tooling can record actual HTTP traffic and compare what the running API does against what the OpenAPI description says it does. The tooling then identifies discrepancies between observed behavior and the declared API contract. [Redocly](https://redocly.com/blog)

This closes a hole that API documentation systems have struggled with for years.

OpenAPI gave organizations a powerful source of structured truth:

```text
openapi.yaml
     ↓
API reference
     ↓
SDK generation
     ↓
Mocking
     ↓
Validation
```

But calling the specification the “source of truth” does not guarantee that it is actually true.

Imagine the specification says:

```yaml
responses:
  '200':
    description: Success
```

while production sometimes returns:

```http
202 Accepted
```

The generated documentation can be absolutely perfect.

The YAML can validate.

The website can build.

Every automated link test can pass.

And the documentation is still wrong.

Drift detection introduces another evidence layer:

```text
Declared behavior
       ↓
OpenAPI specification
       ↓
Observed runtime traffic
       ↓
Comparison
       ↓
Drift report
```

This is an enormous conceptual improvement.

Documentation systems are beginning to distinguish:

**Declared truth**

from

**observed truth**.

You encountered the same distinction in last week's trust discussion, where a policy might claim something while telemetry tells you whether the product actually behaved that way.

The same architecture appears here.

### Why this matters to technical writers

Imagine writing:

> The endpoint returns `400 Bad Request` when the email address is malformed.

Under the old model, you might establish that through:

- a developer interview,
- an API specification,
- a ticket,
- or testing the endpoint manually.

Under an increasingly mature docs-as-code model, that claim can potentially be validated continuously.

```text
Documentation claim
        │
        ▼
OpenAPI definition
        │
        ▼
API implementation
        │
        ▼
Observed behavior
```

When those disagree, the system should raise a question.

Crucially, it should **not automatically assume which artifact is wrong**.

Maybe the documentation is stale.

Maybe the OpenAPI spec is stale.

Maybe production has a bug.

That is why drift detection is better thought of as an investigative signal than an automatic documentation generator.

Many inexperienced automation projects make precisely this mistake. They decide that whichever data source is easiest to extract must therefore be canonical.

It is not.

A contradiction is information.

Good systems surface it.

Bad systems silently choose a winner.

---

# 4. AI documentation workflows are becoming read/write systems, which makes provenance much more important

GitBook now exposes two distinct MCP pathways that illustrate another significant evolution in documentation tooling.

Published GitBook documentation can expose a read-only MCP interface so agents can search the current published corpus. A separate authenticated MCP service can allow an AI tool to create pages, restructure documentation, or open change requests. GitBook explicitly presents this as a workflow in which agents can read the existing corpus for context and then propose documentation updates back into the system. [GitBook](https://www.gitbook.com/blog/create-documentation-with-ai-and-mcp)

That separation is architecturally healthy:

```text
Published knowledge
      │
      │ read
      ▼
     Agent
      │
      │ propose change
      ▼
Draft / Change Request
      │
      │ review
      ▼
Published knowledge
```

Notice the missing arrow.

The agent should generally **not** do this:

```text
Published docs
      ↓
Agent reads them
      ↓
Agent modifies them
      ↓
Immediately published
```

That creates a dangerous self-referential knowledge loop.

Suppose the existing documentation mistakenly says an API token lasts 30 days.

The AI retrieves:

```text
Token lifetime = 30 days
```

It then writes a tutorial.

The tutorial says:

```text
Tokens expire after 30 days.
```

Later another agent retrieves both.

It observes two sources agreeing.

Confidence increases.

But there has still been only one underlying fact.

You have accidentally manufactured corroboration.

### This is the provenance problem

Modern documentation systems increasingly need to distinguish:

```text
SOURCE FACT
    ↓
Canonical interpretation
    ↓
Derived documentation
    ↓
AI answer
```

Those levels should not receive equal epistemic weight.

A useful architecture might represent claims like:

```json
{
  "claim": "API tokens expire after 90 days",

  "source": {
    "type": "configuration",
    "path": "auth/token-policy.ts"
  },

  "derivedArtifacts": [
    "docs/auth/tokens.md",
    "docs/security/token-faq.md"
  ]
}
```

Now two documentation pages repeating the claim do not count as two sources.

They share one provenance chain.

This is an area where knowledge management is going to become much more technically sophisticated.

A conventional search engine mostly asks:

> Which documents are relevant?

An agentic knowledge system increasingly needs to ask:

> Which claims are authoritative?

> Which documents merely repeat those claims?

> When were they verified?

> Which source generated them?

That is a much richer data problem.

---

# 5. `AGENTS.md`, skills, and giant instruction files are settling into a clearer architecture

One of the most useful pieces of evidence for technical writers comes from OpenAI's published description of its own agent-first engineering practices.

The team reports that a large monolithic `AGENTS.md` became ineffective: it consumed context, accumulated stale guidance, and made rules difficult to verify mechanically. Their alternative is a short `AGENTS.md` that serves primarily as a map into a structured repository knowledge base containing architecture documents, product specifications, execution plans, generated references, reliability guidance, security material, and other domain knowledge. That repository documentation is then linted and checked for freshness, while automated “doc gardening” can identify potentially stale material. [OpenAI](https://openai.com/index/harness-engineering/)

This is important because the industry has spent the last year enthusiastically discovering instruction files.

We are now beginning to discover their information architecture.

The immature approach is:

```text
AGENTS.md

EVERYTHING THE AGENT MIGHT EVER NEED
```

The better pattern is progressive disclosure:

```text
AGENTS.md
   │
   ├── architecture/
   │
   ├── product-specs/
   │
   ├── security/
   │
   ├── conventions/
   │
   ├── plans/
   │
   └── references/
```

That should look remarkably familiar to a technical writer.

It is essentially a documentation landing page designed for a machine reader.

The entry point tells the reader:

> Here's what exists.

> Here's what is authoritative.

> Here's where to look depending on your problem.

Technical writers have been designing exactly that navigation problem for humans for decades.

### Progressive disclosure turns out to work for machines too

This is not accidental.

Context windows may be very large, but relevant context remains scarce.

Dumping 300 pages of documentation into an agent is analogous to giving a new employee a SharePoint dump and announcing that onboarding is complete.

The problem was never merely access.

It was navigation.

Agents need information architecture.

That creates a particularly interesting specialization for writers who understand programming:

**agent information architecture**.

You might design:

```text
AGENTS.md
    → orientation

ARCHITECTURE.md
    → system topology

API.md
    → contracts

SECURITY.md
    → constraints

docs/product/
    → product behavior

docs/plans/
    → current intent

docs/generated/
    → machine-derived facts
```

Now you have explicitly encoded where different kinds of truth live.

That is much more useful than writing longer prompts.

---

# 6. The developer portal is becoming a personalized knowledge workspace

Another Backstage 1.53 change is worth more attention than its release-note size suggests. New Backstage applications now include database-backed user settings rather than relying exclusively on browser-local storage, allowing settings to persist across devices and sessions. [Backstage](https://backstage.io/docs/next/releases/v1.53.0/)

Why does that matter to documentation?

Because sophisticated developer portals increasingly want to remember **context**, not just display pages.

A user might have:

```text
Preferred programming language
JavaScript

Active product version
4.2

Role
Application Developer

Environment
Sandbox

Organization
Acme Canada
```

Those preferences could influence documentation presentation.

Instead of every guide saying:

> Select your language: JavaScript / Python / Java / Go.

the portal can remember:

```text
Amy prefers JavaScript.
```

and consistently lead with JavaScript examples.

Likewise:

```text
Product version = 4.2
```

could influence:

- search,
- examples,
- changelogs,
- warnings,
- API definitions,
- navigation,
- AI retrieval.

The result is no longer merely a documentation website.

It becomes a **stateful knowledge application**.

This creates a fascinating frontend architecture problem.

The naive implementation is:

```jsx
const [version, setVersion] = useState("4.2");
```

everywhere.

The mature implementation has a central context:

```text
User context
     ↓
Product context
     ↓
Knowledge query
     ↓
Document selection
     ↓
Presentation
```

This is where the React you're learning connects directly to documentation engineering.

React is not especially important because documentation needs flashy interactive components.

It is important because modern documentation increasingly needs **context-dependent views of shared knowledge**.

State management becomes information architecture.

---

# 7. React itself is quiet right now, which makes this a good week to learn architecture instead of chasing APIs

There has been no major new React core announcement since the React Foundation launch in February 2026; the official React blog still identifies React 19.2 and the React Compiler work from 2025 among its latest major technical releases. [React](https://react.dev/blog)

That gives us a useful excuse not to chase framework novelty.

For documentation engineering, four React concepts matter far more than knowing the newest hook.

### Props represent supplied truth

```jsx
<ComplianceStatus status={control.status} />
```

The component receives knowledge.

It does not invent it.

### Derived values represent interpretation

```js
const stale =
  daysSince(lastVerified) > freshnessLimit;
```

You do not store:

```js
stale: true
```

unless `stale` is genuinely an authoritative external state.

You derive it from facts.

### Components represent semantic views

Instead of:

```jsx
<Card />
```

think:

```jsx
<SourceOfTruth />
<VersionWarning />
<ControlEvidence />
<OwnerStatus />
```

Now your component system reflects the domain.

### State represents user or system context

```text
selectedVersion
selectedAudience
permissions
environment
```

Those are precisely the things that alter which documentation should be shown.

This is why I keep steering the technical-writer version of React away from generic UI exercises.

You do need buttons.

But the interesting problem is deciding **what the button means to the knowledge model**.

---

# 8. Trust documentation has crossed from policy season into evidence season

The EU AI Act's Article 50 transparency requirements have now been applicable since **August 2, 2026**. The European Commission's implementation guidance identifies four major transparency situations: informing people when they are directly interacting with AI, enabling detection of generated or manipulated content through machine-readable marking, disclosures around emotion recognition or biometric categorization, and disclosure of certain deepfakes or AI-generated public-interest material. [Digital Strategy EU](https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems)

The Commission also makes an important governance distinction: organizations that do not rely on the voluntary Code of Practice remain responsible for demonstrating compliance through other adequate measures, potentially including gap analysis and more detailed evidence supplied to authorities. [Digital Strategy EU](https://digital-strategy.ec.europa.eu/en/faqs/signing-code-practice-transparency-ai-generated-content)

That distinction reinforces the trend we have been following.

Trust documentation is turning from:

```text
"We comply."
```

into:

```text
Here is the obligation.

Here is the control.

Here is the implementation.

Here is the test.

Here is the evidence.

Here is the public explanation.
```

Those are radically different documentation systems.

The first produces prose.

The second produces **traceability**.

Consider a chatbot disclosure:

```text
Requirement
    ↓
User must know they are interacting with AI

Implementation
    ↓
AiDisclosure component

Verification
    ↓
Playwright test confirms disclosure is visible

Evidence
    ↓
CI run + deployment version

Documentation
    ↓
Trust Center explanation
```

That is an end-to-end chain.

And notice how many programming subjects appear inside it:

- React components
- automated tests
- CI
- data models
- versioning
- APIs
- Git
- state

Trust documentation is therefore becoming one of the strongest places for a technically capable writer to specialize.

---

# The project I would add to your portfolio now

We've spent several weeks building pieces of a hypothetical documentation-control system.

This week I would combine them into one architectural concept:

## **Knowledge Graph Lite**

Do not actually build a graph database.

Use JavaScript objects.

You need three types:

```js
documents
claims
sources
```

A document:

```js
{
  id: "DOC-001",
  title: "API Token Security",
  owner: "identity-team",
  claimIds: ["CLAIM-01"]
}
```

A claim:

```js
{
  id: "CLAIM-01",
  statement: "API tokens expire after 90 days.",
  sourceId: "SOURCE-01",
  lastVerified: "2026-08-12"
}
```

And the source:

```js
{
  id: "SOURCE-01",
  type: "configuration",
  path: "src/auth/token-policy.ts"
}
```

Now your React app can resolve:

```text
Document
    ↓ contains
Claim
    ↓ supported by
Source
```

Then deliberately break something.

Delete the source.

Your UI should produce:

```text
⚠ Unsupported claim

"API tokens expire after 90 days."

Referenced source SOURCE-01 cannot be resolved.
```

Then make the verification date old.

```text
⚠ Verification expired
```

Then attach two documents to the same claim.

Now changing the claim does not require updating the underlying fact independently in two pages.

You have just discovered why content reuse at the **claim level** is more powerful than ordinary snippet reuse.

The traditional reusable-content system says:

> Reuse this paragraph.

Your model says:

> Reuse this fact.

Those are not the same thing.

The second is dramatically more interesting.

---

# The career model is getting clearer

We can now sharpen the definition we've been developing over these briefings.

A technical writer primarily engineers **understanding**.

A documentation engineer additionally engineers the **system that preserves the integrity of that understanding**.

That system increasingly contains:

```text
             PRODUCT REALITY
                    │
        ┌───────────┴───────────┐
        │                       │
     Source                  Runtime
      code                  evidence
        │                       │
        └───────────┬───────────┘
                    │
                  Claims
                    │
              ┌─────┴─────┐
              │           │
            Human       Machine
             docs        context
              │           │
             User        Agent
```

The intellectually interesting object in the middle is the **claim**.

“Tokens expire after 90 days.”

“Deleting a workspace is irreversible.”

“This API requires administrator permission.”

“Customer data remains in Canada.”

“This agent cannot perform writes without approval.”

Every documentation system ultimately exists to communicate claims about a system.

The emerging engineering discipline is about attaching those claims to **sources, versions, owners, permissions, tests, evidence, and delivery mechanisms**.

That is the direction I'd put a big fluorescent circle around this week. 🔬

Learn React, TypeScript, APIs, Git, testing, and schemas not because you want to escape writing and become a junior frontend developer. Learn them because they let you build a new class of technical communication system where truth has structure and drift can be detected instead of merely regretted.

That is a much more formidable professional identity.
