---
status: published
date: 2026-09-28
title: The help page grew a set of buttons you can’t see
summary: A company that publishes software manuals has started leaving tools in the browser for a rather unusual visitor.
tags: ["AI Agents", "API Design", "Developer Portals"]
description: A company that publishes software manuals has started leaving tools in the browser for a rather unusual visitor.
---

Pick a job you’ve done often enough on a website that you could probably do it on somebody else’s computer over the phone.

Top right. Little cog. Down a bit. The other cog.

We’ve spent an extraordinary amount of computing power teaching machines how to follow directions like that. Last Monday a company called Mintlify quietly gave some of them a shortcut.

```text
Human reads documentation
          or
Agent retrieves documentation
```

```text
Human reads documentation
          │
Agent retrieves structured knowledge
          │
Agent invokes documented capabilities
```

## Please ring for service

[Mintlify](https://www.mintlify.com/blog/mintlify-now-supports-webmcp) hosts instruction manuals for developers. On September 21 it started making five tools available to AI assistants visiting supported sites. An assistant can ask for an overview, search the manual and fetch a page. Here’s how short a trip to the sign-in instructions could get.

```text
search_docs("How do I configure SSO?")
        ↓
read_page(result.url)
```

The intriguing bit is where the tools live. [WebMCP](https://webmachinelearning.github.io/webmcp/) is a proposal to let a website introduce its services to an assistant working inside the [browser](#margin-note-window). Open the page and the tools can come along for the ride. There’s a family resemblance to the Model Context Protocol that assistants use to talk to other services. Here’s how I’d pick a desk to visit.

| Surface | Primary purpose | Typical context |
|---|---|---|
| Web page | Human interaction | Rendered interface |
| `llms.txt` or Markdown | Agent-readable knowledge | Retrieval |
| MCP server | External agent integration | Remote service |
| WebMCP | Browser-agent interaction | Current website/session |

Imagine our website has a menu for picking the edition of the software we’re using. Here’s one way to wire up the choices.

```text
Application state
      ├── visible UI
      └── accessibility tree
```

And here’s how I’d get the assistant a seat at the same table.

```text
Application state
      ├── visible UI
      ├── accessibility tree
      └── agent tool registry
```

[This sketch](https://www.mintlify.com/blog/mintlify-now-supports-webmcp) uses React, a library that puts pieces of the page together and takes them down again. I’m particularly interested in the part at the end where we clean up after ourselves.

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

If I spend ten minutes reading the instructions for version three and then switch to version four, I’d like the old search tool to pack up and leave with its page. [The people working on the proposal](https://webmachinelearning.github.io/webmcp/) have been giving some thought to what happens when the new occupant moves in very quickly.

Here’s a job description for a tool I’d be hesitant to employ.

```text
Manage user access.
```

I have a much better idea of what to expect from this one.

```text
Revoke a user’s active API tokens. This immediately ends
token-based access but does not suspend the user account.
```

[Chrome’s team](https://developer.chrome.com/docs/ai/webmcp/secure-tools) has advice on labelling operations that can change things and those that carry serious consequences. I’d put a particularly large label on the second tool. And I’d check the visitor’s permissions inside the service.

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

The [September 26 draft](https://webmachinelearning.github.io/webmcp/) still has unfinished business. I’d take a spare copy of the directions to that second cog.

## A stranger in the lift

[ReadMe](https://docs.readme.com/main/changelog) publishes developer guides. On September 25 it fixed something that must have made for some interesting conversations between people sharing a screen with an assistant. Say the writers have gone to considerable trouble to put signs like these in the hallway.

```text
Implementation
Security Administration
Integration Reference
Operational Playbooks
```

Here’s what the assistant could find in its copy of the directory.

```text
Guides
API Reference
Recipes
```

The file called [llms.txt](#margin-note-llms) now keeps the names the writers picked. Here’s where I’d tuck the labels away.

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

The [same dashboard](https://docs.readme.com/main/changelog) now lets a writer bring a draft up to date with the edition the team is editing together. Git calls the operation a [rebase](#margin-note-rebase).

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

I’d like a human in the lift when these two passengers meet.

```text
Branch A:
The token expires after 24 hours.

Parent branch:
Tokens now expire after 12 hours.
```

## The box nobody ticked

On September 24, [GitHub](https://github.blog/changelog/2026-09-24-default-enablement-of-copilot-features-for-copilot-business-and-enterprise/) announced a change that gives a blank setting a date to remember. On October 22, eligible features of its coding assistant Copilot can inherit a global default where the organization has left a choice open. That includes code review and the setting for MCP servers. An explicit yes or no stays put.

Here’s the old inventory I’d be going through this week.

| Capability | Status |
|---|---|
| MCP | Allowed |
| Code review | Allowed |
| Preview models | Blocked |

And the extra information I’d pencil in beside each answer.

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

```text
Explicitly enabled
Explicitly disabled
Inherited enabled
Inherited disabled
Delegated
Unconfigured but scheduled to change
```

There’s a rather lovely contrast over at SafeBase, where companies answer questions about their security arrangements. An administrator can now [set up single sign-on](https://drata.com/updates/safebase-self-service-saml-sso) by supplying the information from the company login service, proving the connection works and switching it on. Even replacing the certificate later on is part of the deal.

A day later SafeBase gave salespeople [a place to paste a customer’s portal address](https://drata.com/updates/safebase-for-salesforce-v128-portal-link-submissions-due-dates) straight into Salesforce. Now a questionnaire can arrive with a deadline and somewhere to deliver the answer. Think of what used to be on this desk.

```text
A website containing security documents
```

Here’s the incoming mail.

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

## A test with the lights out

[Mintlify](https://www.mintlify.com/blog) also gave readers a way to listen while the page follows along and remembers their place. Its accessibility checker can run selected checks during a site build. I’d try these before taking a pair of headphones to the finished article.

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

For a small browser experiment I’d put three pages behind our new directory.

```text
Configure SSO
Revoke an API token
Download an audit report
```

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

```ts
searchDocs(query)
readPage(id)
```

Here are the questions I’d ask from a customer account.

```text
Does search return only canonical pages?

Does readPage reject unknown IDs clearly?

Does every tool declare whether it mutates state?

Do tool descriptions remain within the recommended budget?

Does the visible navigation use the same section names
as the machine-facing index?
```

And here’s what I’d watch as I changed editions with the search window open.

```text
Registered tools
Tool schemas
Safety annotations
Last test result
Human navigation vs agent taxonomy
```

There’s a fair bit of work tucked away behind our two sets of directions now.

```text
version it
review it
test it
deploy it
```

```text
describe capabilities
expose structured knowledge
govern access
signal consequences
observe use
preserve provenance
```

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

For the final trial, move the cog to the bottom left.

I’d love to see who gets there first.
