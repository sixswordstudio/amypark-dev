---
status: published
date: 2026-08-31
title: Documentation Engineering Is Becoming Governance Engineering
summary: Weekly notes on developer documentation, AI agents, knowledge systems, and why technical writers should be paying attention to the machinery underneath the page.
tags: ["Governance"]
description: Why documentation engineering is becoming governance engineering, with permissions-aware retrieval, policy, and independent evidence in docs review.
---

*Weekly notes on developer documentation, AI agents, knowledge systems, and why technical writers should be paying attention to the machinery underneath the page.*

**August 31, 2026**

There is a point in the evolution of a technology where the interesting question stops being whether people will adopt it and becomes how they are going to keep it under control.

I think developer-facing AI has crossed that point.

The most interesting releases this week were not about models becoming marginally cleverer. GitHub spent the week shipping controls for how models, plugins, MCP servers, skills, agents, reviews, and enterprise policies fit together. The Copilot app now has a general-availability Customize area that treats MCP servers, plugins, skills, and other agent extensions as a coherent ecosystem. Enterprise administrators can automatically update approved plugin marketplaces while still constraining them through allowlists. GitHub also began rolling out a global model policy that lets organizations decide what happens when new models become available rather than forcing administrators to configure each one independently.

Taken individually, these are product-management details.

Taken together, they tell us something much more interesting.

We are beginning to build **governed knowledge environments for software agents**.

And the deeper I look at that problem, the more it resembles an evolution of technical documentation.

## The documentation problem has quietly become a permissions problem

Traditional developer documentation has a pleasantly simple mental model.

There is some knowledge.

A developer needs the knowledge.

We publish it somewhere sensible.

The developer finds it.

Obviously reality has never been quite that clean, but the basic information flow is one-directional:

```text
Product knowledge
      ↓
Documentation
      ↓
Developer
```

Agents scramble this architecture because they do not merely read information. They can use information to select tools, modify repositories, invoke services, create pull requests, and increasingly perform work across several applications.

So the flow becomes:

```text
Product knowledge
      ↓
Documentation
      ↓
Agent
      ↓
Tool
      ↓
Action
      ↓
Product state
```

That extra half of the diagram changes everything.

Once documentation can influence an actor capable of changing the system being documented, access to knowledge becomes operationally significant.

Consider an internal page called:

> Rotate production signing keys.

For a human engineer, ordinary access control may be sufficient. The company decides which employees may view the page.

But an agent-aware system has several additional questions to answer.

Can the agent retrieve this page?

Can it summarize it?

Can it use the instructions when planning an operation?

Can it invoke the tools mentioned in the procedure?

Can it execute those operations automatically?

Does a human need to approve the final action?

Those are not the same permission.

We are therefore moving toward something richer than document access control. We need **knowledge-use authorization**.

A future documentation record might reasonably contain something like:

```json
{
  "title": "Rotate production signing keys",

  "audience": [
    "security-engineering"
  ],

  "agentPolicy": {
    "retrieve": true,
    "summarize": true,
    "plan": true,
    "execute": false
  }
}
```

That looks exotic if you think of documentation as a collection of web pages.

It looks completely ordinary if you think of documentation as one interface to an organizational knowledge system.

The programming concept underneath this is authorization.

Authentication asks:

> Who are you?

Authorization asks:

> What are you allowed to do?

Agentic documentation introduces another layer:

> What are you allowed to do **with what you know?**

That is a wonderful example of why learning software concepts can make someone a much stronger technical writer without requiring them to stop being a writer.

The concepts do not sit beside documentation. They increasingly describe documentation itself.

## The most interesting new file in the repository may not contain code

GitHub’s Copilot releases this week also make another pattern increasingly obvious: agent configuration is becoming part of the repository architecture.

The Copilot app’s new Customize area treats MCP servers, plugins, skills, and other extensions as things developers can discover and attach to their workflows. Copilot CLI now has dedicated experiences for managing plugins, MCP servers, and skills, while organizations can share custom agents and impose consistent enterprise controls over agent capabilities.

This means repositories are slowly accumulating a second architectural layer.

There is the software:

```text
src/
tests/
api/
components/
```

And then there is the machine-readable knowledge surrounding the software:

```text
AGENTS.md
skills/
instructions/
schemas/
docs/
policies/
```

The second layer teaches automated systems how the first layer is supposed to be understood and changed.

That makes these files much more consequential than the current “AI prompt file” framing suggests.

An `AGENTS.md` file is effectively a small operations manual for a machine collaborator.

A skill is procedural documentation with an executable audience.

An MCP tool description is API documentation whose reader may decide whether to call the operation.

A plugin manifest describes both capability and trust boundary.

These artifacts are becoming **software-facing documentation**.

And that introduces the same old documentation problems we have been dealing with forever, now with substantially more exciting failure modes.

What happens when the instructions are stale?

What happens when three instruction files disagree?

What happens when a skill references a command that changed six months ago?

What happens when an agent sees an old architectural decision and assumes it is current?

The obvious temptation is to solve this by writing more instructions.

That is probably the wrong direction.

The better architecture is the same one we use in good knowledge bases: establish canonical sources, minimize duplicated truth, structure the information, and derive specialized views from authoritative material.

If the organization has a security policy saying production database migrations require human approval, that requirement should not be independently rewritten into five different agent files.

The architecture should resemble:

```text
Canonical policy
      ↓
Agent rule
      ↓
Tool restriction
      ↓
Human-facing explanation
```

not:

```text
policy.md

AGENTS.md

copilot-instructions.md

database-skill.md

runbook.md

...and everyone hopes they continue agreeing.
```

A distressing percentage of knowledge-management disasters begin with “we copied the important part here for convenience.”

AI will make that habit much more expensive.

## AI reviewing AI is useful, but it does not create independent evidence

GitHub also expanded Copilot code review this week so that it can perform full reviews of pull requests opened by Copilot cloud agent. The previous size limits on very large pull requests were also removed, and developers can now classify a Copilot review comment as “Addressed,” “Won’t fix,” or “Incorrect” when resolving it.

There is a quietly important documentation-engineering lesson in that feature.

We are entering a world where an agent can produce an artifact and another agent can review the artifact.

For docs-as-code workflows, that means something like this is becoming entirely plausible:

```text
Product change
     ↓
Documentation agent
     ↓
Docs pull request
     ↓
Review agent
     ↓
Human approval
```

This can be extraordinarily useful.

A review agent can catch broken links, terminology violations, undocumented parameters, missing migration information, code-example problems, inconsistent naming, or contradictions with neighboring documentation.

But it is important not to confuse **automated review** with **independent evidence**.

Suppose an AI author reads an incorrect specification that says:

> API tokens expire after 30 days.

The documentation agent writes:

> API tokens expire after 30 days.

Then an AI reviewer reads the same specification.

It responds:

> Correct.

We now have two AI systems agreeing.

We do not have two sources.

We have one incorrect source echoed through two transformations.

This distinction is going to matter enormously in AI-assisted documentation systems.

Agreement is not provenance.

A mature knowledge system should be able to tell us something closer to:

```text
CLAIM

API tokens expire after 30 days.

AUTHOR
Documentation agent

REVIEW
Review agent: passed

UNDERLYING SOURCE
config/token-policy.yaml

RUNTIME VERIFICATION
Failed

Observed value: 90 days
```

Now we know something.

The disagreement is more valuable than a second green checkmark.

This is why I think one of the most important emerging ideas in documentation engineering is **claim provenance**.

Instead of thinking only about documents, think about assertions.

> Tokens expire after 90 days.

> Workspace deletion is irreversible.

> This API requires administrator permission.

> Customer data remains in Canada.

> This agent cannot write to production.

Every technical document is ultimately a collection of claims about a system.

A sophisticated documentation platform should increasingly know where important claims came from, who owns them, when they were verified, and what evidence supports them.

That is far more interesting than merely knowing when the Markdown file was last modified.

## Docs-as-code is graduating from publishing automation to knowledge validation

This is also why I think the term *docs-as-code* is due for an upgrade.

Its first big contribution was workflow.

Put documentation in Git.

Review it with pull requests.

Build it automatically.

Deploy it through CI/CD.

That was a meaningful improvement over documents floating through Word files, email chains, and heroic acts of memory.

But the important part of “as code” was never Markdown.

It was the possibility of subjecting documentation to **mechanical rules**.

A basic docs-as-code pipeline says:

```text
Markdown
   ↓
Build
   ↓
Website
```

A more mature system says:

```text
Source knowledge
      ↓
Structured metadata
      ↓
Schema validation
      ↓
Content
      ↓
Automated tests
      ↓
Review
      ↓
Publication
      ↓
Retrieval evaluation
```

The distinction is enormous.

Suppose every published document requires:

```yaml
owner:
product:
version:
lastVerified:
status:
```

Those fields should not merely be encouraged by the style guide.

They can be required by the build.

A page with:

```yaml
status: sorta-current
```

should fail.

A document without an owner should fail.

A page marked `published` while pointing to a deprecated API version should at least raise a warning.

The knowledge model begins to enforce the content architecture.

This is where TypeScript, JSON Schema, YAML, GitHub Actions, and frontend programming become extremely useful to technical writers.

They let us move a rule through several levels of maturity.

First:

> Every page should identify an owner.

Then:

```ts
owner: string;
```

Then:

```text
BUILD ERROR

docs/auth/tokens.md

Missing required field: owner
```

The first is advice.

The second is structure.

The third is enforcement.

That progression is the beating heart of documentation engineering.

## AI customization marketplaces create a supply-chain problem for knowledge

One of the more fascinating GitHub releases this week is easy to overlook.

Enterprise-managed Copilot settings can now automatically update plugins from approved marketplaces. Administrators can enable `autoUpdate` while still restricting which marketplaces are permitted through an allowlist.

This is basically package management arriving for agent capabilities.

And package management brings package-management problems.

If a company installs a documentation skill from an approved marketplace, that skill may contain instructions about:

- which documentation sources to query,
- how to structure changes,
- which commands to run,
- which MCP tools to invoke,
- what counts as valid output.

If the skill automatically updates, the agent’s behavior can change even though the product repository itself did not.

That means an organization now has at least two change streams affecting software work:

```text
Repository changes

and

Agent capability changes
```

That second stream needs governance.

What changed in the skill?

Which version is installed?

Who approved the marketplace?

Did permissions expand?

Did the documentation assumptions change?

Could the new version start invoking a tool the previous version never used?

This resembles dependency management because, conceptually, it is dependency management.

We are creating a **knowledge supply chain**.

That phrase may sound grandiose until someone discovers that an automatically updated agent plugin started using a newly exposed tool against 400 repositories.

Then everyone will suddenly become extremely interested in the phrase.

Technical writers have an important role here because many of these dependencies are not traditional executable libraries. They are instructions, procedures, schemas, examples, and semantic descriptions.

Someone has to understand what changed in meaning.

A version diff that says:

```diff
- May query production logs.
+ May query and modify production logging configuration.
```

is not just wording.

It describes a permission boundary.

The ability to detect that difference is technical communication doing security work.

## Model choice itself is becoming part of documented enterprise policy

GitHub also began enforcing its global model policy this week. Organizations can determine the default availability of newly released Copilot models, while explicitly configured models preserve their existing settings. GitHub also distinguishes models that should not be automatically enabled, including open-weight models and models outside its covered data-retention arrangements.

This is another case where something that looks like an admin setting becomes a documentation problem almost immediately.

Imagine an internal engineering handbook that says:

> Developers may use GitHub Copilot.

That sentence is becoming close to meaningless.

Which models?

For which repositories?

Under which retention terms?

With which MCP servers?

With which permission modes?

May agents modify code?

May they create pull requests?

May they access customer data?

May they invoke third-party plugins?

The noun “Copilot” has quietly turned into an entire policy surface.

Good enterprise documentation will have to stop documenting AI tools as products and start documenting them as **capability matrices**.

Not because tables are exciting, but because permissions are multidimensional.

More importantly, those matrices should ideally come from configuration.

If the admin console says Model X is disabled and the employee handbook says it is approved, which one is true?

Operationally, configuration wins.

The documentation should therefore know enough about its source systems to detect that contradiction.

We keep arriving at the same architectural principle from different directions:

**A trustworthy documentation system should not merely state reality. It should maintain a relationship with the systems that determine reality.**

## React is not the interesting thing here. State is.

There were no major new React core announcements this week. The official React blog remains quiet on the framework-release front, which is perfectly fine because the most useful React lesson for documentation engineers has nothing to do with chasing new APIs.

The useful idea is state.

Modern documentation increasingly depends on things that vary:

```text
product version
user role
region
permission
lifecycle
environment
model availability
compliance status
verification age
```

These are all forms of state.

Once they become explicit state, documentation interfaces can derive behavior from them.

Suppose a trust center has a SOC 2 artifact.

Do not write:

```jsx
<p>Our current SOC 2 report is available.</p>
```

“Current” is doing suspiciously heavy labor in that sentence.

Instead, the system could store:

```js
{
  type: "SOC 2 Type II",
  reportDate: "2026-06-30",
  access: "request",
  owner: "security"
}
```

Then the interface decides whether that artifact satisfies the organization’s freshness policy.

The React component receives facts:

```jsx
<ArtifactStatus artifact={report} />
```

and derives presentation.

The same pattern works for documentation.

```jsx
<DocumentStatus document={doc} />
```

might determine whether the document is current, stale, deprecated, unsupported, or awaiting verification.

This is why React is so useful in this field.

Not because documentation needs more moving boxes.

Because React teaches a disciplined relationship between:

```text
source data
     ↓
state
     ↓
derived state
     ↓
presentation
```

A sophisticated documentation system uses exactly the same architecture:

```text
source knowledge
     ↓
metadata
     ↓
derived knowledge state
     ↓
reader experience
```

That is the programming connection I would pay attention to.

## Trust documentation is becoming evidence software

The EU AI Act’s Article 50 transparency rules have now been applicable since August 2. The Commission’s guidance requires certain AI systems to explicitly inform users when they are interacting with AI and requires providers of relevant generative systems to implement machine-readable marking for generated or manipulated content. The guidance also makes clear that these transparency mechanisms belong in product design and technical implementation, not merely in post-launch communications.

The consequence for B2B documentation is enormous.

A trust page saying:

> AI-generated content is appropriately identified.

is no longer a satisfying endpoint.

The company increasingly needs something closer to:

```text
Obligation
    ↓
Product requirement
    ↓
Implementation
    ↓
Automated test
    ↓
Evidence
    ↓
Customer-facing explanation
```

Consider an AI disclosure component.

Legal may determine that a disclosure is required.

Product decides where it appears.

Engineering builds:

```jsx
<AiInteractionDisclosure />
```

QA writes a Playwright test confirming that the disclosure appears before the first AI-generated response.

CI records the test result.

The trust center explains the mechanism.

Now the public statement has a provenance chain.

That is dramatically stronger than a paragraph reviewed once a year.

And this is where technical writers can occupy a particularly valuable position.

Someone has to translate among regulation, product behavior, engineering implementation, evidence, and customer understanding.

Legal specialists typically do not want to inspect React components.

Frontend developers typically do not want to interpret regulatory prose.

Security teams care about evidence but may not own user explanation.

Technical writers already specialize in crossing boundaries.

Programming simply gives them access to more of the map.

## The thing I would build now

The portfolio project I keep circling back to has become clearer.

I would build a small **Knowledge Policy Explorer**.

Not another documentation website.

A documentation system that knows something about its own reliability.

Create documents such as:

```js
{
  id: "DOC-001",
  title: "API Token Security",
  owner: "identity-team",
  version: "4.2",
  status: "published",
  lastVerified: "2026-08-18",
  claims: ["CLAIM-001"]
}
```

Create claims:

```js
{
  id: "CLAIM-001",
  statement: "API tokens expire after 90 days.",
  source: "SOURCE-001",
  verifiedAt: "2026-08-18"
}
```

Create sources:

```js
{
  id: "SOURCE-001",
  type: "configuration",
  path: "src/auth/token-policy.ts"
}
```

Then create agent policy:

```js
{
  document: "DOC-001",
  retrieve: true,
  summarize: true,
  modify: false
}
```

Your React application should resolve these relationships and tell the user something meaningful.

Not merely:

> API Token Security

but:

```text
API TOKEN SECURITY

Published
Owner: identity-team

Knowledge health:
✓ All claims have sources
✓ Verification current
✓ Product version supported

Agent access:
✓ Retrieve
✓ Summarize
✕ Modify
```

Then break it.

Delete the source.

The system should say:

> Unsupported claim.

Move the verification date a year backward.

The system should say:

> Verification stale.

Change the document version to one the product no longer supports.

The system should say:

> Deprecated version.

Remove the owner.

The system should say:

> Governance failure.

Now you are using React, objects, arrays, conditional logic, TypeScript types, metadata, and information architecture to answer a genuine documentation-engineering question:

> **Under what conditions should this piece of knowledge be trusted?**

That is a much more interesting portfolio problem than another weather app.

## I think the profession is beginning to reveal its actual shape

For years, technical writing has been described primarily through its outputs.

Manual.

Help center.

API reference.

Knowledge base.

Tutorial.

Release notes.

Those are artifacts.

But the underlying function of technical writing is much more durable: creating reliable interfaces between complicated systems and the people who need to understand them.

AI does not eliminate that function.

It creates another reader.

And unlike the human reader, this one may take what it learns and immediately change the system.

That forces documentation to become more rigorous.

Knowledge needs provenance.

Instructions need scope.

Claims need evidence.

Agent capabilities need permissions.

Content needs schemas.

Retrieval needs evaluation.

Changes need review.

Compliance statements need traceability.

The page remains important, but the page is becoming the visible surface of something larger.

Underneath it is a knowledge system.

And increasingly, someone has to engineer that system.

That is the version of **Documentation Engineer** that I think is worth taking seriously.

Not “technical writer plus React.”

Not “writer who knows Git.”

Not “person who makes the docs site.”

A documentation engineer builds the machinery through which an organization can say, with increasing confidence:

> This is what our software does.

> This is where that knowledge came from.

> This is who owns it.

> This is when we last verified it.

> This is who or what may act upon it.

> And if reality changes, we have a fighting chance of noticing.

That last sentence is the entire game.
