---
status: published
date: 2026-11-23
title: The documentation repository is becoming part of the product's control plane
summary: The central development worth examining this week is the changing relationship between documentation and software operations.
tags: ["API Design", "Docs as Code"]
description: How agent evaluations, risk-sensitive reviews, and event-driven workflows are changing the documentation repository’s role in product operations.
---

The central development worth examining this week is the changing relationship between documentation and software operations.

For years, docs-as-code meant adopting the tools of software development: Git, Markdown, pull requests, continuous integration, and automated publishing. Those practices made documentation easier to maintain, but the fundamental workflow remained reactive. Someone changed the product, someone noticed the documentation was affected, and someone opened a pull request.

Agentic workflows are beginning to alter that relationship. Software changes can trigger documentation investigations. Agents can inspect repositories and retrieve supporting knowledge. Automated checks can evaluate examples and links. Reviewers can approve proposed corrections before publication.

This creates a more ambitious system: documentation that participates in the product's change-management process.

It also creates a new failure mode. An automated system can be exceptionally good at producing updates while remaining poor at determining whether those updates are justified.

The question is no longer simply whether documentation can be generated. It is whether an organization can maintain a reliable relationship between product behaviour, authoritative knowledge, evidence, and publication.

That is the thread connecting this week's briefing.

## **1. The biggest release this week is an evaluation system for agents**

On November 17, GitHub introduced **Copilot Evals** in public preview. It lets developers create repeatable tests for skills, custom agents, and MCP tools, then compare results after changing prompts, models, or configurations. The evaluation can inspect both the outcome and the steps the agent took to produce it.

*Source: GitHub Changelog.*

This is particularly consequential for documentation engineering because the industry has spent considerable effort making agents capable of writing documentation while giving comparatively little attention to measuring whether their work is reliable.

Imagine an agent responsible for reviewing API tutorials. You give it a procedure containing an invalid command, a missing prerequisite, and a correct explanation of an authentication requirement. A useful review should identify the first two defects without incorrectly rewriting the third.

An evaluation can make those expectations explicit.

The test might supply a known document, a known API specification, and a set of expected findings. It can then check whether the agent identifies the defects, cites appropriate evidence, avoids unrelated changes, and uses its tools correctly.

That is a stronger measure of quality than asking whether the rewritten article sounds professional.

The distinction matters because language models can produce convincing explanations even when their underlying assumptions are wrong. A fluent correction is not necessarily a valid correction. By testing the agent against controlled examples, a team begins to establish what kinds of documentation work can safely be delegated.

A useful evaluation dataset might contain 20 carefully selected cases: broken code examples, outdated product limits, unsupported security claims, valid procedures that should remain unchanged, and contradictory source documents. Each case should define expected behaviour and permitted uncertainty.

The resulting evaluation can become part of the documentation team's CI process. When a skill changes, the team reruns the same cases and compares outcomes.

This is the emerging connection between technical writing and software testing: **editorial judgment can be partially expressed as testable expectations**.

Not every aspect of good writing can be reduced to a pass/fail check. But factual consistency, correct command syntax, source precedence, and the ability to recognize insufficient evidence are excellent starting points.

## **2. AI review is becoming risk-sensitive rather than uniform**

GitHub also expanded Copilot code review on November 17 with an Adaptive review mode, cross-repository context, and secret detection.

Adaptive review, currently in public preview, selects among Lite, Balanced, and Max review effort according to the perceived complexity and risk of the pull request. Cross-repository context, also in public preview for public repositories, can inspect related code and documentation outside the repository being reviewed. Secret detection combines deterministic patterns with AI-assisted detection of less recognizable credentials.

*Source: GitHub Changelog.*

The documentation implication is more interesting than simply asking an AI to proofread Markdown.

Different documentation changes deserve different levels of scrutiny.

Correcting a typo in a heading has a relatively small potential impact. Updating a command that deletes production resources has a much larger one. Changing a published security guarantee can affect contractual expectations, audit evidence, and customer decisions.

A mature documentation workflow should therefore evaluate changes according to their consequences.

For example:

| Documentation change     | Appropriate validation                              |
| ------------------------ | --------------------------------------------------- |
| Typographical correction | Markdown linting and ordinary review                |
| API example              | Schema validation, execution test, technical review |
| Authentication procedure | Permission and security review                      |
| Data deletion procedure  | Behavioural verification and explicit approval      |
| Compliance claim         | Authoritative evidence and control-owner approval   |

These are proposed documentation review policies, not GitHub's built-in classification rules.

The underlying principle is that review effort should follow the risk introduced by the change.

Cross-repository review is especially useful when a product's API specification, implementation, and documentation live separately. A change that looks harmless in one repository may invalidate an example in another.

However, greater access to related repositories does not automatically establish which source is authoritative. An old implementation example and a current API specification may disagree. The reviewer still needs rules for resolving that conflict.

For a documentation engineer, the practical opportunity is to design a change classification system that routes high-risk documentation updates through appropriate evidence checks.

## **3. Agent skills are becoming team-level infrastructure**

On November 18, GitHub made team customizations generally available for eligible Copilot Business and Enterprise organizations.

Team maintainers and organization owners can select approved agent plugins as defaults for direct team members. These defaults apply across supported Copilot clients, while organization and enterprise policies retain precedence. Team members may disable optional defaults where policy allows.

*Source: GitHub Changelog.*

This is a meaningful organizational development.

A documentation team may have a standard method for reviewing API examples, another for producing changelogs, and a third for checking security-sensitive procedures. Historically, those conventions might be distributed across a style guide, onboarding materials, review comments, and the habits of experienced writers.

Reusable skills allow some of that knowledge to become executable instructions.

But once skills become shared infrastructure, they acquire maintenance requirements of their own.

Who owns the skill? Which version is approved? What happens when the style guide changes? How do we determine whether a revision improves the skill? What prevents an outdated instruction from continuing to influence new documentation?

The combination of team-level customization and repeatable evaluations creates an answer.

A team can maintain its skills in a repository, evaluate changes against known cases, and distribute approved versions through supported organizational mechanisms.

This is essentially configuration management for editorial practice.

The important insight is that a skill is not merely a convenient prompt. It is a maintained operational artifact that influences how work gets performed.

That makes technical writers particularly well suited to developing these systems. They already understand how to define procedures, resolve ambiguity, establish terminology, and maintain instructions for an intended audience. Programming adds versioning, automated testing, and controlled distribution.

## **4. Knowledge systems are moving out of the documentation portal**

GitHub's November 18 connector expansion added public-preview integrations for services including Box, Buildkite, ClickUp, Mixpanel, Supabase, Webflow, and Wix. These connectors let agents interact with information and operations beyond their immediate code repositories, subject to applicable configuration and policies.

*Source: GitHub Changelog.*

The significance is that an agent's working knowledge increasingly spans multiple systems.

Consider a documentation investigation involving a newly released feature.

The product specification may live in an issue tracker. The database schema may live in Supabase. The implementation may be in GitHub. Build results may come from Buildkite. Customer behaviour may be reflected in product analytics. The final explanation may be published through a documentation site.

Each system provides a different view of reality.

An agent can potentially gather all of these views without requiring a human to copy information manually between applications.

That improves the mechanics of investigation. It also makes provenance more important.

A database schema can establish that a field exists. It does not necessarily establish that the field is supported for public API consumers. Product analytics can show that a workflow is used. They do not establish that the workflow is officially recommended. A support ticket can identify a recurring problem without proving that every customer experiences it.

The agent must understand what each source is competent to establish.

This is a useful way to think about knowledge architecture: sources have different evidentiary roles.

An API specification is evidence about a declared interface contract. A runtime test is evidence about observed behaviour in a particular environment. A product policy is evidence about intended support. A customer conversation is evidence about a reported experience.

The system becomes trustworthy when it preserves those distinctions instead of flattening everything into interchangeable retrieved text.

### **The frontend connection**

This also changes how React-based documentation interfaces should be designed.

A portal might display a proposed correction alongside its supporting evidence. Rather than presenting one undifferentiated confidence score, it could distinguish the sources of support:

```
type EvidenceKind =
  | "api-specification"
  | "runtime-test"
  | "product-policy"
  | "customer-report";

interface Evidence {
  id: string;
  kind: EvidenceKind;
  sourceUrl: string;
  observedAt: string;
  supportsClaim: boolean;
}
```

The React component is the final presentation layer. The meaningful engineering decision is the data model that prevents different kinds of evidence from being treated as equivalent.

For someone studying React and TypeScript, this is an excellent example of how frontend engineering intersects with information architecture.

## **5. Trust documentation is acquiring finer-grained authority**

On November 20, GitHub made new security advisory permissions generally available for organizations with supported custom repository roles.

Organizations can grant narrowly scoped capabilities for viewing, managing, accepting private vulnerability reports, and publishing security advisories without giving every participant repository administration privileges.

*Source: GitHub Changelog.*

This is directly relevant to B2B trust and compliance documentation.

A security advisory is a published statement about a potentially consequential technical condition. It may contain information about vulnerabilities, affected versions, remediation procedures, and disclosure timing.

Several people may legitimately need to participate in preparing it. A technical writer might help structure the explanation. A security engineer might verify affected versions. A product owner might confirm remediation status. An authorized publisher might approve the public release.

Those participants do not necessarily require identical permissions.

A system that grants everyone full administrative access simply because they contribute to an advisory creates unnecessary operational risk.

A more precise workflow separates contribution from publication authority.

This is also a useful model for trust centers. The person drafting a customer-facing compliance statement should not automatically be authorized to change the underlying evidence record or approve the statement on behalf of the organization.

The technical architecture should reflect the organization's decision rights.

That means access control is part of documentation design.

The same principle applies to ordinary product documentation when the consequences are sufficiently significant. A writer may propose a change to an authentication procedure, but a security owner may need to approve the technical claim before publication.

The practical takeaway is to model permissions around operations rather than job titles alone: who may view, propose, verify, approve, and publish.

## **6. Pull-request workflows are becoming event-driven**

On November 18, GitHub introduced preview support for Event Streams through GitHub CLI 2.105.0.

The `gh event listen` command can wait for events such as submitted reviews, changed pull-request states, merge conflicts, and completed checks. Instead of repeatedly polling GitHub for updates, an automation can subscribe to relevant events and respond when they occur. Access currently requires the Event Streams preview.

*Source: GitHub Changelog.*

This is a small technical release with an important architectural consequence.

Consider a documentation publishing workflow that waits for a reviewer to approve a pull request.

A polling implementation might check every minute:

```
Is the PR approved?
No.

Is the PR approved?
No.

Is the PR approved?
Yes.
```

An event-driven implementation waits for the approval event and then proceeds.

That difference becomes significant when an organization runs hundreds of automations. Polling creates unnecessary requests, execution time, and coordination complexity. Event-driven workflows are often more efficient and can make the relationship between a triggering action and its consequences easier to trace.

There are still important engineering concerns. Events can arrive more than once, processing can fail, and an automation may resume after the underlying state has changed.

A reliable publisher therefore needs idempotency and a final state check.

If an approval event is delivered twice, the system should not publish two copies of the same article. If the pull request changes after approval, the system should verify that the approved revision still matches the revision being published.

These are ordinary distributed-systems problems appearing inside documentation automation.

And they are precisely why a simple Markdown publishing workflow benefits from a small amount of deliberate engineering.

## **This week's practical build: an evidence-tested Markdown publisher**

The strongest project for this week is a miniature version of the publishing workflow we've been discussing: generate a dated Markdown article, validate it, and publish it through a repository-backed site.

The initial directory structure can remain very simple:

```
site/
├── briefs/
│   ├── 2026-11-09.md
│   ├── 2026-11-16.md
│   └── 2026-11-23.md
└── ...
```

Each article should have predictable frontmatter:

```
---
title: "The documentation repository is becoming part of the product's control plane"
date: 2026-11-23
slug: documentation-control-plane
tags:
  - documentation-engineering
  - docs-as-code
  - developer-experience
  - ai-agents
status: published
---
```

The publication workflow should validate the file before committing it. At minimum, it should confirm that the frontmatter is valid, the filename matches the publication date, required fields exist, and the output contains substantive article content.

The important rule is that the filename acts as an idempotency key.

If the November 23 task runs twice, the second run should detect that `2026-11-23.md` already exists. It should follow an explicit revision policy rather than silently create a duplicate.

A simple TypeScript decision function could be:

```
type PublicationAction =
  | "create"
  | "skip"
  | "review-existing";

function decidePublication(
  exists: boolean,
  contentChanged: boolean
): PublicationAction {
  if (!exists) return "create";
  if (!contentChanged) return "skip";
  return "review-existing";
}
```

This is a small function, but it encodes an important publishing principle: retries should be safe, and unexpected changes to already published content should be visible.

Once the file is committed, the site's existing build pipeline can deploy it automatically, provided the site is configured to read that directory.

That gives us the complete architecture:

```
Scheduled research
       ↓
Fact-checked Markdown
       ↓
Frontmatter validation
       ↓
Duplicate/revision check
       ↓
Commit to briefs/
       ↓
Existing site build
       ↓
Published article
```

For a documentation engineer, this is an excellent exercise because it connects writing, structured metadata, Git, CI/CD, TypeScript, and content lifecycle management without requiring a complicated application.

## **The larger pattern**

This week's releases suggest that the next stage of documentation engineering will be defined by evaluation and authority.

GitHub Copilot Evals makes agent behaviour more testable. Adaptive review introduces risk-sensitive scrutiny. Team-level customization makes reusable instructions part of organizational infrastructure. Cross-system connectors increase the amount of evidence agents can inspect. Granular security advisory permissions make publication authority more explicit. Event Streams provide another mechanism for connecting automated work to the events that govern its lifecycle.

These developments are complementary.

The more independently an agent can investigate and propose changes, the more important it becomes to test its behaviour, preserve its evidence, constrain its permissions, and make publication decisions reproducible.

That is a substantial expansion of the traditional technical-writing discipline.

The writer's concern with accurate claims, intended audiences, authoritative sources, and maintainable explanations remains central. Programming makes those concerns enforceable through schemas, tests, permissions, workflows, and state transitions.

The career opportunity lies in understanding both sides of that relationship.

**The concept worth studying this week is evaluation-driven automation:** establish what correct behaviour looks like, test it repeatedly, and allow automation to operate within those verified boundaries.

That is how a documentation system begins to maintain itself without surrendering its credibility. 🔬
