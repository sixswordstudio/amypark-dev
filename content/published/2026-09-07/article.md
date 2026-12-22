---
status: published
date: 2026-09-07
title: The most important documentation feature this week is a feature that prevents information from being read
summary: There is a point where an information system stops being a library and starts behaving like infrastructure.
tags: ["Governance", "Retrieval", "Security"]
description: Why permission-aware retrieval matters in AI documentation, with authorization boundaries, model changes, and reconciliation across knowledge systems.
---

There is a point where an information system stops being a library and starts behaving like infrastructure.

Developer documentation is crossing that line.

For years, docs-as-code was mostly concerned with the mechanics of publishing: Markdown instead of Word, Git instead of shared drives, pull requests instead of email review, CI instead of somebody remembering to upload the new PDF. Those improvements mattered enormously, but the underlying object remained recognizably a document.

The systems appearing around AI agents are forcing us to think at a different level. Documentation is becoming entangled with authorization, model selection, enterprise policy, automated review, runtime tools, retrieval boundaries, and the actions an agent is permitted to perform after reading something.

This week provides unusually good evidence of that change.

GitHub extended content-exclusion policies into its Copilot desktop app and CLI, made enterprise model defaults configurable by team, allowed Copilot code review to actually approve pull requests when administrators permit it, and continued rapidly replacing and introducing models inside the same development environment. [The GitHub Blog](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/)

None of these releases is ostensibly about documentation.

All of them are about **knowledge governance**.

And that distinction is increasingly difficult to maintain.

## The most important documentation feature this week is a feature that prevents information from being read

GitHub's September 2 release is deceptively important.

Content exclusions configured at the enterprise, organization, or repository level are now respected by both the Copilot app and Copilot CLI. Files that administrators exclude are prevented from entering Copilot's context during those agentic workflows. [The GitHub Blog](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/)

At first this looks like a security setting.

From the perspective of knowledge architecture, though, it introduces a powerful principle:

> Not everything an agent can technically retrieve belongs in its knowledge environment.

That sounds obvious until you examine how most early AI knowledge systems have been constructed.

The dominant pattern has frequently been:

```text
Company knowledge
      ↓
Index everything
      ↓
Retrieve relevant chunks
      ↓
Give them to the model
```

Then we try to control the model at the end.

```text
"Do not reveal confidential information."
```

That is backwards.

The stronger architecture controls the corpus **before retrieval**:

```text
Identity
   ↓
Policy
   ↓
Permitted corpus
   ↓
Retrieval
   ↓
Model
   ↓
Answer or action
```

This matters enormously for B2B documentation.

Imagine one documentation estate containing customer-visible API documentation, enterprise-customer implementation guides, private beta specifications, internal architecture material, support runbooks, security response procedures, pricing logic, and engineering notes.

Semantic search does not understand organizational authority merely because it understands semantic similarity.

A question about authentication could easily match all of them.

The documentation architecture therefore needs something analogous to authorization.

Not just:

```yaml
visibility: internal
```

but increasingly something richer:

```yaml
audience:
  - identity-engineering

retrieval:
  customerAssistant: false
  employeeAssistant: true
  codingAgent: true

agentUse:
  summarize: true
  modifyFromInstructions: false
```

That is where documentation metadata stops being decorative front matter.

It begins controlling behavior.

And that is a profound change in what “structured documentation” actually means.

## We are moving from access control to epistemic control

There is an even deeper concept underneath content exclusion.

Security engineers think extensively about **what an actor may access**.

Knowledge engineers increasingly need to think about **what an actor may treat as authoritative**.

Those problems overlap, but they are not the same.

Suppose a coding agent is allowed to read both:

```text
docs/current/api-authentication.md
```

and:

```text
docs/archive/api-authentication-v2.md
```

There may be no confidentiality problem whatsoever.

But there is still an epistemic problem.

The agent can legitimately retrieve the wrong truth.

This is why merely attaching more documents to an AI assistant does not necessarily improve it. Past a certain point, additional information can reduce reliability because the system has more plausible but incompatible assertions to choose among.

A mature knowledge system therefore needs more than access metadata.

It needs authority metadata:

```yaml
status: canonical
productVersion: 6.2
supersedes:
  - DOC-AUTH-V5
owner: identity-platform
lastVerified: 2026-08-28
sourceOfTruth:
  - api/openapi.yaml
  - src/auth/policy.ts
```

Now retrieval can reason about more than textual similarity.

An old document might still be useful for migration questions while being prohibited as evidence about present-day behavior.

That distinction is extraordinarily important for AI systems because language models are very good at synthesizing compatible-looking text and very bad at intuiting which paragraph your organization considers legally, operationally, or technically authoritative unless you encode that distinction.

This is what I would call **epistemic access control**.

Not:

> May the agent see this?

but:

> Under what circumstances may the agent believe this?

That is an information-architecture problem wearing a security badge.

## Model churn is becoming a documentation-governance problem

This week GitHub added several new models to Copilot while simultaneously announcing another round of model deprecations. Claude Fable 5.1 arrived September 1, Gemini 3.8 Flash on September 3, and GPT-6 Astra on September 4. Meanwhile, GitHub announced that Gemini 3.5 Flash, Gemini 3.6 Flash, Kimi K2.7 Code, and Claude Opus 4.7 will be removed on October 2. [The GitHub Blog](https://github.blog/changelog/2026-09-01-claude-fable-5-1-generally-available-in-github-copilot/)

This pace matters to documentation teams for reasons that have almost nothing to do with model benchmarks.

Imagine an internal procedure that says:

> Use Model A for security-sensitive code review because it operates under our approved retention configuration.

That sentence is now configuration-dependent, vendor-dependent, and time-dependent.

The tool name alone is insufficient.

One of GitHub's new models this week demonstrates the problem nicely. Claude Fable 5.1 has different default data-retention characteristics from most other Claude models available through Copilot. GitHub says the model requires retention by default for Anthropic's safety classifiers, while certain approved enterprise customers can temporarily access a zero-data-retention configuration. Administrators must explicitly enable the model. [The GitHub Blog](https://github.blog/changelog/2026-09-01-claude-fable-5-1-generally-available-in-github-copilot/)

So:

```text
"GitHub Copilot is approved."
```

is not really a governance statement anymore.

Neither is:

```text
"Claude is approved."
```

The meaningful object is closer to:

```yaml
provider: Anthropic
model: Claude Fable 5.1

allowedTeams:
  - application-engineering

dataPolicy:
  retention: prohibited-unless-exempt
  trainingUse: false

approvedUse:
  sourceCodeAnalysis: true
  customerData: false

effectiveDate: 2026-09-01
owner: AI-governance
```

This is exactly the kind of complexity that B2B trust documentation will have to absorb.

A customer may quite reasonably ask:

> Which models process our information?

The old documentation strategy produces a paragraph.

The better system produces an answer from governed data.

That answer can then appear in a trust center, procurement response, AI usage policy, internal developer portal, and audit evidence without five teams independently maintaining five versions of the fact.

That is docs-as-code growing up.

## Enterprise model defaults reveal something important about documentation personalization

GitHub also made enterprise-managed model defaults much more flexible this week. Organizations can establish a default Copilot model and override it for particular teams through managed settings. [The GitHub Blog](https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/)

The AI part is interesting.

The architecture is more interesting.

There is no longer necessarily one application state:

```text
Copilot model = X
```

Instead:

```text
Enterprise default
        ↓
Team override
        ↓
User context
        ↓
Actual model
```

This is essentially inheritance.

And modern B2B documentation has exactly the same problem.

A customer might operate under:

```text
Global product defaults
        ↓
Plan configuration
        ↓
Organization settings
        ↓
Role permissions
        ↓
Individual preferences
```

Yet our documentation often pretends that one static procedure can describe every resulting experience.

It cannot.

This is where React and frontend architecture become very relevant to technical writers.

The naive documentation page says:

> Click **Settings → AI → Models**.

The better documentation system knows:

```js
{
  plan: "enterprise",
  role: "administrator",
  aiFeaturesEnabled: true,
  managedSettings: true
}
```

and derives the relevant experience.

That does not necessarily mean dynamically rewriting every paragraph. Dynamic documentation can become an inscrutable little labyrinth very quickly.

It means the **knowledge system understands the states that produce different instructions**.

The presentation may then decide whether to show:

```text
Enterprise administrators
```

or:

```text
Team administrators
```

or both.

That is a subtle distinction.

Personalization should emerge from a common model of product reality. It should not create multiple independently maintained universes of prose.

## Copilot approving pull requests quietly changes the meaning of documentation review

On September 1, GitHub introduced a preview in which Copilot code review can determine that a pull request is ready for approval and, when administrators explicitly permit it, submit the approval itself. The feature is off by default and controllable at enterprise, organization, and repository levels. [The GitHub Blog](https://github.blog/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/)

This is worth paying very close attention to if you work in docs-as-code.

For years, the pull request served as the human checkpoint that made docs-as-code feel trustworthy:

```text
Writer
   ↓
Pull request
   ↓
Reviewer
   ↓
Merge
```

Once agents can author documentation, review documentation, address review feedback, and potentially approve changes, the existence of a pull request no longer implies meaningful human review.

You can now imagine:

```text
Agent
   ↓
changes documentation

Agent
   ↓
reviews change

Agent
   ↓
addresses findings

Agent
   ↓
approves PR

Automation
   ↓
publishes
```

Every stage contains a control.

And yet the whole pipeline could still faithfully propagate the same incorrect assumption.

That leads to an important principle for AI-era docs-as-code:

> **Workflow separation is not the same thing as evidence independence.**

Two agents checking one another do not create independent verification if both rely on the same source.

Suppose `product-spec.md` incorrectly says:

```text
Maximum workspace members: 500
```

Agent A writes the customer documentation.

Agent B reviews it against `product-spec.md`.

Agent C runs a terminology and style check.

Everything passes.

Production actually allows 250.

The pipeline is beautifully engineered and completely wrong.

The right architecture therefore cares about evidence diversity.

For consequential claims, you might have:

```text
Specification
      │
      ├──────────┐
      ↓          ↓
Documentation  Runtime test
      │          │
      └────┬─────┘
           ↓
       Verification
```

Now a contradiction becomes visible.

That is enormously more valuable than three green AI review badges.

## The next level of docs-as-code is reconciliation

This leads to what I think is the most useful conceptual shift this week.

We have spent years teaching documentation systems to **validate** things.

Does the Markdown parse?

Does front matter match the schema?

Does the link resolve?

Does the example compile?

Those checks are good.

But sophisticated documentation systems increasingly need to **reconcile** things.

Does the documentation agree with the specification?

Does the OpenAPI schema agree with observed responses?

Does the trust-center claim agree with the administrative configuration?

Does the user guide agree with the current UI?

Does the documented permission agree with the authorization policy?

Does the AI-facing skill agree with the canonical procedure?

That architecture looks less like publishing:

```text
Docs
 ↓
Website
```

and more like continuous comparison:

```text
                Product spec
                     │
                     ↓
Code ───────────→ CLAIM ←────────── Configuration
                     ↑
                     │
Runtime ─────────────┼──────────── Documentation
                     │
                     ↑
                  Evidence
```

The claim becomes the interesting object.

Consider:

> Administrators can revoke any API token.

That assertion might appear in a guide, API reference, support article, AI answer, and security documentation.

Maintaining five identical paragraphs is crude reuse.

Maintaining the **claim** and understanding which artifacts express it is much more powerful.

Now when product behavior changes, the system can ask:

> Which documents depend on this fact?

That is not conventional content reuse.

It is dependency management for knowledge.

And this is where documentation engineering begins to resemble software engineering in a genuinely meaningful way.

Not because both happen to use Git.

Because both are concerned with maintaining **dependency relationships under change**.

## Redocly's latest boring fixes contain an important lesson about AI knowledge systems

Redocly's September 4 update fixed AI assistant responses that could take several minutes and eventually time out on large documentation projects. It also fixed synchronization problems affecting remote content preview branches when GitHub could not calculate comparisons over very large commit ranges. [Redocly](https://redocly.com/docs/realm/changelog)

These are not glamorous releases.

They may be more educational than glamorous releases.

AI documentation products are beginning to encounter the same scaling realities as every other production software system.

A demo can ingest:

```text
50 pages
```

and feel magical.

A real enterprise knowledge estate might contain:

```text
18 products
7 API versions
14,000 pages
hundreds of repositories
private customer documentation
release branches
generated references
translations
security content
archived material
```

Suddenly the problem is no longer “Can an LLM answer questions from Markdown?”

It becomes:

- Which content should enter the retrieval corpus?
- How quickly can it synchronize?
- What happens when synchronization partially fails?
- How is stale material detected?
- Does a failed webhook invalidate search freshness?
- Can large repositories be indexed incrementally?
- How do permissions propagate?
- What happens during branch previews?

This is why I am increasingly skeptical of “AI documentation assistant” as a standalone category.

The difficult engineering is rapidly moving underneath the assistant.

The chat box is the lampshade.

The electricity is the knowledge infrastructure behind it.

## React remains quiet, which means the React lesson is still architectural

React's official blog has no major new technical framework announcement this week. Its latest major organizational announcement remains the React Foundation launch in February. [React](https://react.dev/blog)

For someone studying programming with documentation engineering in mind, this is useful permission not to participate in framework-panic.

The most valuable React ideas for documentation remain very ordinary:

```text
props
state
derived state
composition
conditional rendering
data flow
```

But they become surprisingly sophisticated when applied to knowledge.

Suppose you have:

```js
const document = {
  status: "published",
  version: "5.2",
  lastVerified: "2026-04-01",
  owner: "payments"
};
```

Do not store:

```js
document.isStale = true;
```

unless another system truly owns that value.

Instead:

```js
const isStale =
  daysSince(document.lastVerified) >
  freshnessPolicy.maxAge;
```

Why?

Because “stale” is not an intrinsic property of the document.

It is a relationship between:

```text
verification date
+
current time
+
organizational freshness policy
```

That is derived state.

And once you understand that concept in React, you start seeing the same mistake everywhere in documentation.

“Current.”

“Supported.”

“Compliant.”

“Available.”

“Recommended.”

“Approved.”

Those words often look like static prose while secretly representing calculations.

A trustworthy documentation system should know what facts produce them.

## Trust documentation is going to become one of the best places to practice this architecture

The EU AI Act's Article 50 transparency requirements have now been applicable since August 2, including requirements around informing users of certain direct AI interactions and machine-readable marking of some AI-generated or manipulated content. [React](https://react.dev/blog)

The important technical-writing consequence remains easy to underestimate.

A public claim such as:

> AI-generated assets contain provenance information.

should increasingly have machinery underneath it.

Not simply:

```text
Legal reviewed paragraph.
```

but:

```text
Requirement
    ↓
Product capability
    ↓
Implementation
    ↓
Test
    ↓
Evidence
    ↓
Public claim
```

Now imagine the product team changes its export pipeline and accidentally strips the provenance marker.

In the old world, the trust page remains unchanged until someone happens to discover the discrepancy.

In the better world, an automated test fails.

The compliance control enters an unresolved state.

The trust-content owner receives a signal.

Perhaps publication of the affected claim is automatically flagged for review.

That is what it means for trust documentation to become operational.

The writer has not become a lawyer.

The writer has not become a security engineer.

The writer has helped build the system that prevents a customer-facing sentence from drifting away from reality.

That is very much the writer's problem.

We just finally have machinery capable of addressing it.

## What I would build this week: stop building pages and build a contradiction detector

The portfolio project I would choose now is small but much more revealing than another documentation website.

Create three sources describing the same product capability.

```js
const specification = {
  tokenExpiryDays: 90
};

const runtimeConfig = {
  tokenExpiryDays: 60
};

const documentation = {
  tokenExpiryDays: 90
};
```

Then build a React interface that does not try to decide which one is “correct.”

It reports:

```text
TOKEN EXPIRY

Specification       90 days
Documentation       90 days
Runtime              60 days

⚠ CONTRADICTION DETECTED

Specification and documentation agree.
Runtime configuration differs.
Human investigation required.
```

That last line matters.

Do not make your program automatically change the documentation to 60.

You do not know whether:

```text
the documentation is stale
```

or:

```text
production is misconfigured.
```

A surprisingly large number of automation systems destroy useful information by prematurely resolving contradictions.

A good knowledge system preserves the contradiction until someone with appropriate authority determines what it means.

Then extend the project.

Add provenance:

```js
{
  value: 60,
  source: "config/auth.yaml",
  observedAt: "2026-09-06",
  owner: "identity-platform"
}
```

Add document ownership.

Add freshness.

Add severity.

Add a human resolution record:

```js
{
  contradictionId: "CONFLICT-004",
  resolution: "runtime defect",
  canonicalValue: 90,
  resolvedBy: "identity-platform",
  resolvedAt: "2026-09-07"
}
```

Now your little React exercise contains state, objects, array operations, conditional rendering, data modeling, provenance, governance, human-in-the-loop decision making, and documentation architecture.

And it teaches the principle underneath almost everything happening in this field:

> **Automation should surface uncertainty before it erases uncertainty.**

That is a far more serious engineering instinct than knowing how to make a card component.

## I think “documentation engineer” is becoming easier to define

At the beginning of this series, the term could sound suspiciously like career-title inflation.

Technical Writer, but now with ✨ engineering ✨.

I think the distinction is becoming clearer.

The technical writer is responsible for helping people form an accurate understanding of a system.

The documentation engineer is additionally responsible for some of the machinery that keeps that understanding accurate as the system changes.

That machinery now includes:

```text
schemas
retrieval
permissions
provenance
testing
source hierarchy
automation
frontend state
AI instructions
agent capabilities
runtime evidence
compliance traceability
```

The page is still important.

The prose is still important.

The writer's judgment may actually become **more** important, because someone has to decide which distinctions deserve to exist in the data model.

Programming does not replace that expertise.

It lets the writer encode it.

And this week's releases sharpen the career thesis considerably. Content exclusions show that knowledge needs boundaries. Team-specific model policies show that context needs explicit state. AI pull-request approval shows that workflow controls are not evidence. Rapid model churn shows that documentation needs temporal validity. Enterprise AI assistants running across enormous repositories show that retrieval itself has operational failure modes.

The interesting professional question is therefore no longer:

> How do we write documentation for AI?

It is:

> **How do we engineer a knowledge system in which humans and agents can tell what is authoritative, what they are permitted to know or do, what evidence supports a claim, and when the system itself is uncertain?**

That is a real engineering problem.

And it is built almost entirely out of problems technical writers have been quietly wrestling with for decades. We just finally have enough moving parts that everyone else can see them too. 🔬

[The GitHub Blog](https://github.blog/changelog/2026-09-04-github-copilot-weekly-releases-august-31/)

[GitHub Copilot weekly releases — August 31 - GitHub Changelog](https://github.blog/changelog/2026-09-04-github-copilot-weekly-releases-august-31/)

[Sep 3, 2026](https://github.blog/changelog/2026-09-04-github-copilot-weekly-releases-august-31/)

[Content exclusions generally available in Copilot app and CLI - GitHub Changelog](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/)

[The GitHub Blog](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/)

[Content exclusions generally available in Copilot app and CLI - GitHub Changelog](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/)

[Sep 1, 2026](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/)

[Copilot code review can now approve pull requests](https://github.blog/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/)

[The GitHub Blog](https://github.blog/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/)

[Copilot code review can now approve pull requests](https://github.blog/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/)

[Enterprise-managed settings support any default model](https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/)

[The GitHub Blog](https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/)

[Enterprise-managed settings support any default model](https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/)

[Upcoming deprecation of selected GitHub Copilot models](https://github.blog/changelog/2026-09-03-upcoming-deprecation-of-selected-github-copilot-models/)

[The GitHub Blog](https://github.blog/changelog/2026-09-03-upcoming-deprecation-of-selected-github-copilot-models/)

[Upcoming deprecation of selected GitHub Copilot models](https://github.blog/changelog/2026-09-03-upcoming-deprecation-of-selected-github-copilot-models/)
