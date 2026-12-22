---
status: published
date: 2026-09-28
title: WebMCP turns a documentation site into a browser-local API
summary: This week, developer documentation crossed an important architectural boundary.
tags: ["AI Agents", "API Design", "Developer Portals"]
description: How WebMCP makes documentation a browser-local interface, and why tool descriptions, accessibility, and human and machine navigation need to align.
---

This week, developer documentation crossed an important architectural boundary.

Until recently, the emerging pattern looked like this:

```text
Human reads documentation
          or
Agent retrieves documentation
```

The newest pattern looks more like:

```text
Human reads documentation
          │
Agent retrieves structured knowledge
          │
Agent invokes documented capabilities
```

On September 21, Mintlify began automatically exposing documentation functions such as `search_docs`, `read_page`, and `get_site_overview` as typed WebMCP tools. Five days later, the Web Machine Learning Community Group published a new WebMCP draft. Meanwhile, ReadMe tightened the connection between human navigation and machine-facing indexes, GitHub announced an enterprise-wide default policy that can govern MCP access, and Drata continued turning trust documentation into an authenticated workflow rather than a collection of downloadable PDFs. [mintlify.com](https://www.mintlify.com/blog/mintlify-now-supports-webmcp)

Taken together, these changes suggest a sharper career thesis:

> **Documentation is becoming part of the executable interface of software.**

That does not mean prose is turning into code.

It means names, descriptions, categories, prerequisites, permissions, warnings, and procedural boundaries are increasingly consumed by systems that can act on them. Ambiguous documentation no longer merely produces a confused reader. It can produce a poorly selected tool call, an unnecessary permission prompt, a failed operation, or—at the dangerous end—a consequential action the user did not adequately understand.

The writer’s old question was:

> What does the user need to know?

The emerging question is:

> **What must a human or agent know before this capability can be selected and used safely?**

That is a much more technical form of communication design.

## WebMCP turns a documentation site into a browser-local API

WebMCP is a proposed browser standard for exposing structured tools to an AI agent operating inside the browser. A website registers tools with names, descriptions, input schemas, execution behaviour, and safety annotations. Instead of interpreting the visible interface, the agent can discover those tools and invoke them directly. [webmachinelearning.github.io](https://webmachinelearning.github.io/webmcp/)

Mintlify’s September 21 implementation makes the idea wonderfully concrete. Supported documentation sites automatically expose five tools:

- `search_docs`
- `read_page`
- `get_site_overview`
- `read_skill`
- `navigate_page`

Without WebMCP, an agent attempting to answer “How do I configure SSO?” might identify the search field, enter a query, inspect rendered search cards, choose one, open it, and extract the text.

With WebMCP, it can call:

```text
search_docs("How do I configure SSO?")
        ↓
read_page(result.url)
```

The agent moves from imitating a human’s mouse-and-keyboard behaviour to calling an explicit interface. [mintlify.com](https://www.mintlify.com/blog/mintlify-now-supports-webmcp)

This is different from a conventional MCP server in an important way. A remote MCP server is a separately deployed service with its own endpoint and authentication arrangements. WebMCP is associated with the website currently loaded in the browser. It can expose capabilities that make sense inside that page’s current application and authentication context.

Conceptually:

| Surface | Primary purpose | Typical context |
|---|---|---|
| Web page | Human interaction | Rendered interface |
| `llms.txt` or Markdown | Agent-readable knowledge | Retrieval |
| MCP server | External agent integration | Remote service |
| WebMCP | Browser-agent interaction | Current website/session |

That means frontend architecture now has another public surface.

A React application traditionally has at least two outputs:

```text
Application state
      ├── visible UI
      └── accessibility tree
```

WebMCP introduces a third:

```text
Application state
      ├── visible UI
      ├── accessibility tree
      └── agent tool registry
```

These surfaces must agree. If the page says an operation is read-only while the WebMCP tool actually changes state, the system has a contract defect. If the UI disables an action because the user lacks permission but the tool registration does not represent that restriction correctly, the agent interface may misstate the application’s capabilities.

This is the frontend lesson I would pay attention to this week. A React component can no longer be evaluated solely by what it renders. It may also register capabilities with an external consumer, and those registrations need lifecycle management.

A simplified pattern might eventually look like:

```tsx
useEffect(() => {
  const controller = new AbortController();

  document.modelContext.registerTool(
    {
      name: "search_docs",
      description: "Search the current product documentation.",
      inputSchema: {
        type: "object",
        properties: {
          query: { type: "string" }
        },
        required: ["query"]
      },
      execute: ({ query }) => searchDocumentation(query)
    },
    { signal: controller.signal }
  );

  return () => controller.abort();
}, [documentationIndex]);
```

The cleanup matters. If the component disappears or its underlying data changes, the tool contract should not remain registered in a stale state. The current specification even discusses rapid unregister-and-register scenarios where input schemas change while another document is attempting to execute a tool. [webmachinelearning.github.io](https://webmachinelearning.github.io/webmcp/)

That is ordinary frontend state-management logic applied to an agent-facing interface.

## Tool descriptions are becoming operational documentation

A WebMCP tool contains a name, a human-readable title, a description, an input schema, execution behaviour, and annotations. Those fields look like API documentation because they are API documentation.

The crucial difference is proximity to execution.

Consider two descriptions:

```text
Manage user access.
```

and:

```text
Revoke a user’s active API tokens. This immediately ends
token-based access but does not suspend the user account.
```

A human can ask questions after reading the first description.

An agent may have to decide whether this is the correct tool before it calls anything.

Good tool documentation therefore needs to establish:

- the operation’s purpose;
- the state it changes;
- prerequisites and authorization requirements;
- what it deliberately does not change;
- whether the operation is reversible;
- what success looks like;
- common failure conditions;
- what returned data can be trusted.

This week’s WebMCP draft includes annotations for read-only operations, untrusted content, and consequential actions. Chrome’s security guidance recommends `consequentialHint` for significant or difficult-to-reverse operations, `readOnlyHint` when a tool does not mutate state, and `untrustedContentHint` when results include user-generated or externally supplied material. It also recommends highly constrained description sizes—currently 500 characters per tool description and 150 characters per parameter description. [developer.chrome.com](https://developer.chrome.com/docs/ai/webmcp/secure-tools)

That creates a fascinating technical-writing problem.

A warning buried in a 1,500-word guide may be perfectly visible to a careful human reader. An agent choosing among 30 tools needs the operational distinction embedded in the tool contract itself.

This pushes documentation toward layered explanation:

```text
Tool name and description
    └── enough to select safely

Parameter descriptions
    └── enough to supply valid input

Tool result
    └── enough to interpret the outcome

Full documentation
    └── concepts, workflows, edge cases and recovery
```

The writer is no longer merely creating a page about the interface. The writer may help design the semantic surface through which the interface is discovered.

There is a caution here. The September 26 WebMCP document is a **Community Group draft**, not a settled web standard. Its declarative section still contains unfinished material and explicit TODOs. This is a technology worth studying and prototyping, rather than a foundation on which I would place an irreversible production architecture today. [webmachinelearning.github.io](https://webmachinelearning.github.io/webmcp/)

## Information architecture must remain consistent across human and machine surfaces

ReadMe shipped a small but revealing change on September 25: generated `llms.txt` files now preserve renamed navigation sections rather than reverting to generic labels such as Guides, API Reference, Recipes, and Changelog. The same update applies to translated versions. [docs.readme.com](https://docs.readme.com/main/changelog)

This is easy to dismiss as a labelling fix.

It is actually a correction to the system’s knowledge model.

Suppose a B2B platform has deliberately renamed its sections:

```text
Implementation
Security Administration
Integration Reference
Operational Playbooks
```

If the human site uses those categories while the agent index exports:

```text
Guides
API Reference
Recipes
```

then the organization effectively has two taxonomies.

The human sees the company’s intended model.

The agent receives the documentation platform’s default model.

That can distort retrieval because category names carry scope. “Operational Playbooks” signals a different kind of authority and audience than “Recipes.” “Security Administration” tells the consumer something that “Guides” does not.

The broader lesson is that machine-facing indexes should be projections of the same information architecture used by the human site—not a parallel structure maintained by another feature team.

A healthy architecture looks like:

```text
Canonical content model
        │
        ├── human navigation
        ├── search index
        ├── llms.txt
        ├── MCP retrieval
        ├── WebMCP tools
        └── translated navigation
```

Each delivery surface may format the information differently, but the category, authority, version, and ownership signals should originate from one model.

This is where databases and typed programming become useful to a technical writer. You start representing “section,” “audience,” “version,” and “status” as fields rather than decorative wording:

```ts
interface DocumentationPage {
  id: string;
  title: string;
  section: "implementation" | "security" | "reference" | "operations";
  audience: ("developer" | "administrator" | "auditor")[];
  status: "canonical" | "supplemental" | "deprecated";
  version: string;
  owner: string;
}
```

Now you can test that every delivery surface preserves the distinctions.

## Docs-as-code workflows are moving into editorial interfaces

ReadMe’s September 25 release also added branch rebasing and conflict resolution to its dashboard. Writers can update a documentation branch from its parent and resolve conflicts file by file, either manually or with AI assistance. [docs.readme.com](https://docs.readme.com/main/changelog)

This is another quiet sign of convergence.

Docs-as-code historically required writers to enter the developer’s environment:

```text
Git repository
      ↓
branch
      ↓
commit
      ↓
pull request
      ↓
merge conflict
```

Modern documentation platforms increasingly preserve that model while placing an editorial interface over it.

The benefit is broader participation. A subject-matter expert can resolve a documentation conflict without becoming fluent in terminal Git.

The risk is conceptual concealment. Rebasing is not merely clicking “bring me up to date.” It reconstructs a branch’s changes on top of a newer parent state. A conflict means two lines of development made incompatible claims about the same piece of content.

For technical documentation, conflict resolution is often semantic:

```text
Branch A:
The token expires after 24 hours.

Parent branch:
Tokens now expire after 12 hours.
```

An AI can combine the sentences mechanically.

It cannot determine the current product truth without evidence.

Learning Git therefore remains worthwhile even when platforms hide the commands. Git teaches you what the interface is doing to history, which helps you recognize when a conflict requires product investigation rather than prose editing.

## Enterprise AI policy is becoming living compliance documentation

GitHub announced a consequential governance change on September 24.

Copilot Business and Enterprise administrators now have a global default for eligible generally available features. They can choose:

- enabled;
- disabled;
- let individual organizations decide.

The policy covers eligible Copilot features as well as Copilot Code Review and the “MCP servers in Copilot” policy. It becomes effective on **October 22, 2026**. Explicit enablement or disablement decisions are preserved, while eligible settings left unconfigured inherit the chosen default. GitHub’s documentation says the default policy itself is enabled unless the administrator changes it. [GitHub Changelog](https://github.blog/changelog/2026-09-24-default-enablement-of-copilot-features-for-copilot-business-and-enterprise/)

The important lesson is that **unconfigured is now a state with operational consequences**.

Enterprise policy documentation has often treated configuration as a static table:

| Capability | Status |
|---|---|
| MCP | Allowed |
| Code review | Allowed |
| Preview models | Blocked |

That is no longer enough.

A useful policy record needs temporal and inheritance information:

```ts
interface FeaturePolicy {
  capability: string;
  explicitState: "enabled" | "disabled" | "unconfigured";
  inheritedDefault: "enabled" | "disabled" | "organization-choice";
  effectiveState: "enabled" | "disabled" | "delegated";
  effectiveDate: string;
  owner: string;
  rationale: string;
  lastReviewed: string;
}
```

This is the difference between documented intent and computable policy.

If an enterprise says “MCP access must be individually approved” while its GitHub setting leaves MCP unconfigured under an enabled global default, the policy document and operational configuration disagree. On October 22, that disagreement may become visible through system behaviour.

The documentation engineer’s role here is not necessarily to administer GitHub. It is to design a policy system capable of distinguishing:

```text
Explicitly enabled
Explicitly disabled
Inherited enabled
Inherited disabled
Delegated
Unconfigured but scheduled to change
```

That is knowledge modelling with direct governance consequences.

## Trust centers are becoming inbound workflow systems

Drata’s SafeBase releases this week show the same transition from publication to operation.

On September 24, SafeBase added self-service SAML configuration. Administrators can upload identity-provider metadata, map a domain, verify the connection, enable SSO, and later rotate certificates without opening a support ticket. [Drata Product Updates](https://drata.com/updates/safebase-self-service-saml-sso)

On September 25, its Salesforce integration added portal-link submissions. A sales representative can submit a customer questionnaire by pasting the customer portal’s URL rather than downloading and re-uploading files. The submission can also carry a due date into SafeBase. [Drata Product Updates](https://drata.com/updates/safebase-for-salesforce-v128-portal-link-submissions-due-dates)

This tells us that a trust center is no longer adequately described as:

```text
A website containing security documents
```

A mature trust system now has at least four flows:

```text
Outbound assurance
Publish policies, certifications and claims

Controlled disclosure
Authenticate requesters and govern sensitive evidence

Inbound due diligence
Receive questionnaires and customer requirements

Response workflow
Assign ownership, track deadlines and return answers
```

The portal-link feature is particularly revealing because it acknowledges a messy enterprise reality: the authoritative request may live inside somebody else’s system.

The trust platform does not own the source interface.

It owns the workflow around the request.

That means the important documentation object is no longer merely the questionnaire answer. It is the answer plus context:

```ts
interface TrustRequest {
  sourceType: "file" | "customer-portal";
  sourceLocation: string;
  customer: string;
  receivedAt: string;
  dueAt?: string;
  owner?: string;
  status: "received" | "triaged" | "in-review" | "submitted";
}
```

This is why trust documentation increasingly resembles case management. Every claim has provenance. Every request has state. Every evidence package has access rules. Every deadline needs an owner.

A technical writer with knowledge-management experience is unusually well positioned for this work because the hard problem is deciding which relationships must survive the journey between systems.

## Accessibility is moving into both delivery and CI

Mintlify also shipped documentation narration this week, allowing readers to listen while the interface highlights the current sentence and preserves their position. Its September 25 changelog added selective flags to the `mint a11y` command so teams can run or exclude specific contrast and alt-text checks in CI. [Mintlify](https://www.mintlify.com/blog)

These features operate at different layers.

Narration is a delivery mode.

Accessibility linting is a quality-control mechanism.

Neither replaces the other.

Narration can support readers with visual, attentional, fatigue, language-processing, or situational needs. It does not prove that keyboard navigation works, heading structure is coherent, controls are labelled correctly, or code examples are understandable.

Likewise, an automated accessibility command can detect certain mechanical failures. It cannot determine whether an architectural diagram has a meaningful textual equivalent or whether a warning’s wording adequately communicates the risk.

The useful engineering model is:

```text
Source checks
    ├── alt text present
    ├── heading order
    └── known contrast rules

Rendered checks
    ├── semantic DOM
    ├── keyboard behaviour
    └── accessible names

Human evaluation
    ├── comprehension
    ├── task completion
    └── assistive-technology experience
```

The interesting programming lesson is that accessibility work benefits from the same layered verification model as documentation correctness. Some claims can be linted. Some can be tested in a browser. Some require judgment.

## What I would build this week: a tiny agent-facing documentation interface

I would build a deliberately small **Documentation Tool Contract Lab**.

Create three fictional pages:

```text
Configure SSO
Revoke an API token
Download an audit report
```

Represent them as typed objects:

```ts
interface DocRecord {
  id: string;
  title: string;
  section: string;
  status: "canonical" | "deprecated";
  audience: string[];
  markdown: string;
}
```

Then implement two ordinary TypeScript functions:

```ts
searchDocs(query)
readPage(id)
```

Expose—or simulate exposing—them as WebMCP tools. Give each tool:

- a precise name;
- a short description;
- a JSON input schema;
- a read-only or consequential annotation;
- structured success and failure results.

Finally, write tests that ask:

```text
Does search return only canonical pages?

Does readPage reject unknown IDs clearly?

Does every tool declare whether it mutates state?

Do tool descriptions remain within the recommended budget?

Does the visible navigation use the same section names
as the machine-facing index?
```

The interface itself can be a tiny React screen showing:

```text
Registered tools
Tool schemas
Safety annotations
Last test result
Human navigation vs agent taxonomy
```

This one project would exercise TypeScript interfaces, arrays, search logic, JSON Schema, React state, effect cleanup, accessibility, automated tests, and documentation judgment.

More importantly, it teaches the central architectural lesson from this week:

> A documentation system now has to explain its product through several interfaces without allowing those interfaces to disagree.

## The career signal this week

The previous phase of documentation engineering focused on treating documentation like software:

```text
version it
review it
test it
deploy it
```

The next phase is treating documentation as part of the software’s semantic interface:

```text
describe capabilities
expose structured knowledge
govern access
signal consequences
observe use
preserve provenance
```

WebMCP makes documentation callable. ReadMe’s changes reinforce parity between human navigation and machine discovery. GitHub’s new defaults show that agent access is an enterprise policy surface whose unconfigured state can change over time. SafeBase demonstrates that trust content is becoming an authenticated, deadline-bearing workflow. Accessibility tooling is dividing verification among source checks, browser behaviour, and human experience.

These are not separate trends.

They are different consequences of the same transition:

```text
CONTENT
   ↓
STRUCTURED KNOWLEDGE
   ↓
DISCOVERABLE CAPABILITY
   ↓
ACTION
   ↓
GOVERNANCE
```

The technical writer studying programming should therefore learn to ask questions that belong to both disciplines:

> What is the canonical source?

> What type of object is this?

> Which state transitions are valid?

> Who is authorized to invoke it?

> Is it read-only or consequential?

> What context must accompany the result?

> How will we detect disagreement between the interface and reality?

That is the professional opportunity forming underneath this week’s releases.

The writer is no longer standing outside the system, explaining what it does after the fact.

The writer is increasingly helping define the structured layer through which humans and agents understand what the system is capable of doing—and what it should be permitted to do.
