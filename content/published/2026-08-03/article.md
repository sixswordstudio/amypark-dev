---
status: published
date: 2026-08-03
title: The computer would like your signature
summary: A new kind of approval slip is turning up in software projects. Before I sign, I’d like to know what happens if I say no.
tags: ["Governance"]
description: A new kind of approval slip is turning up in software projects. Before I sign, I’d like to know what happens if I say no.
---

You can learn a great deal about a workplace by finding out who’s allowed to close a complaint.

Say a customer reports a problem on Monday. A programmer fixes it on Tuesday. On Wednesday an assistant offers to tidy up the list of outstanding work. The fix is in the building. The customer will get it on Friday.

Can the assistant mark the job done?

I’m particularly interested in the version of this conversation that takes place at 2 am when everyone with an opinion is asleep.

## The night manager

[GitHub](https://github.blog/changelog/month/07-2026/) runs a service where software teams keep the code, the discussion about the code, and a fairly candid account of everything that’s gone wrong with it. The last part lives in a filing system called Issues.

The company’s Copilot assistant can propose some housekeeping in there and leave the decision to a person. I’d like to try building that invitation to review. Here’s a little [component](#margin-note-component) in React, a library for assembling interactive pages.

```jsx
function AgentProposal({
  action,
  rationale,
  affectedResources,
  reversible,
  evidence,
}) {
  return (
    <section>
      <h2>{action}</h2>
      <p>{rationale}</p>

      <h3>Affected resources</h3>
      <ResourceList resources={affectedResources} />

      <p>
        Reversible: {reversible ? "Yes" : "No"}
      </p>

      <EvidenceLinks items={evidence} />
    </section>
  );
}
```

On July 27 GitHub expanded company-wide controls over the Copilot app and its cloud agent. A company might welcome an assistant in the editor on a programmer’s laptop and have quite particular feelings about sending it to work alone on the company’s projects. Here’s a fictional permission slip.

```yaml
capability: ai-development-agent

surfaces:
  ide:
    enabled: true
    allowedModels:
      - approved-model-a
    mcpAccess: registry-only

  cli:
    enabled: false

  cloudAgent:
    enabled: selected-organizations
    approvalRequired: true

  pullRequestReview:
    enabled: true

owner: developer-platform
reviewFrequency: quarterly
evidence:
  - enterprise-policy-export
  - agent-audit-stream
```

On Thursday morning I’d go looking for the name of the person who approved the change. [GitHub’s enterprise logs](https://docs.github.com/en/enterprise-cloud%40latest/copilot/how-tos/administer-copilot/manage-for-enterprise/review-audit-logs) can record what an agent did and who got the ball rolling. Some companies can [collect the entries](https://github.blog/changelog/2026-07-23-agent-automation-controls-in-github-issues-in-public-preview/) as they arrive.

```text
Policy documentation
What the agent is allowed to do

Product documentation
How the agent is expected to behave

Audit evidence
What the agent actually did

Incident documentation
What happened when behaviour diverged
```

I’d keep the customer’s original question open beside the record.

## A notice before the first word

Take a seat on the other side of the support desk. The chat window opens. When do you find out who’s answering?

[The European Commission’s guidance](https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems) on the EU AI Act describes transparency duties that began applying on August 2. For a support service that needs to tell visitors they’re interacting with AI, somebody has to decide where those words appear.

```text
Legal requirement
      ↓
Applicable product capability
      ↓
Required disclosure or marker
      ↓
Frontend implementation
      ↓
Export or API behaviour
      ↓
Verification test
      ↓
Customer-facing explanation
```

I’d borrow a stopwatch and take this fictional design to the team that tests the site.

```yaml
requirementId: AI-A50-INTERACTION-01
capability: customer-support-chatbot

obligation:
  discloseDirectAIInteraction: true

implementation:
  surface: chat-header
  timing: before-first-response
  component: AiInteractionDisclosure

verification:
  automatedTest:
    path: tests/chat/disclosure.spec.ts
  manualReview:
    frequency: quarterly

customerDocs:
  page: trust/ai-transparency/chatbot-disclosure

owner:
  product: support-platform
  compliance: responsible-ai
```

Set the connection to slow, open the conversation and listen with a screen reader. Which arrives first, the introduction or the answer?

## A move down the hall

A lot of that work gets done in a company’s developer portal. [Backstage](https://backstage.io/docs/releases/v1.49.0/) started at Spotify as a directory for engineers. Since version 1.49, a new installation starts out with its newer system for assembling the front end. One of the nicest places to see what [the parts](https://backstage.io/docs/releases/v1.47.0/) can do together is a large table. Sort a list by owner, select several entries and move on to the next page. Which ones are still selected?

The people who keep the public manual at [Docusaurus](https://docusaurus.io/blog) have a move coming up too. The software turns text files into a website. Version 3.10 lets teams try individual changes planned for version 4 by turning on little switches called [future flags](#margin-note-flags). I’d take the move one box at a time.

```text
Inventory custom plugins and themes
        ↓
Enable one future behaviour
        ↓
Run build and link tests
        ↓
Test custom MDX components
        ↓
Check accessibility and navigation
        ↓
Record required changes
        ↓
Repeat
```

On July 30 [Google Cloud](https://docs.cloud.google.com/api-registry/release-notes) retired the part of its API Registry that let a team look up and manage MCP servers and tools. MCP is one way to introduce a software assistant to a service it can use. [GitHub still has business for it](https://github.blog/changelog/). Here’s the forwarding information I’d keep for a search service of our own.

```yaml
name: internal-docs-search
protocol: mcp
owner: developer-experience
lifecycle: production

capabilities:
  - searchDocumentation
  - fetchCanonicalPage

dataAccess:
  classification: internal
  writeAccess: false

authentication:
  method: oauth
  scopes:
    - docs.read

approval:
  requiredForRead: false
  requiredForWrite: not-applicable

registries:
  - github-enterprise
  - internal-catalog
```

The people at [Next.js](https://nextjs.org/docs/app/guides/ai-agents) have come up with an especially neighbourly way to make sure an assistant can find directions to the correct edition of their web framework. They put the instructions in the parcel with the software and use a file called AGENTS.md to tell the assistant where to look.

```text
Installed product version
        ↓
Version-matched documentation bundle
        ↓
Repository instructions
        ↓
Agent retrieval
        ↓
Code or documentation change
        ↓
Automated verification
```

## Visiting hours

For a small experiment let’s keep a roll of documents, assistants and house rules.

```js
const documents = [];
const agents = [];
const policies = [];
```

The first visitor wants to read the instructions for creating an access token. Here’s the page.

```js
{
  id: "doc-101",
  title: "Create an API token",
  owner: "platform-docs",
  version: "4.2",
  lastVerified: "2026-07-20",
  status: "published",
  agentAccess: ["docs-search-agent"],
}
```

Here’s the caller.

```js
{
  id: "docs-search-agent",
  capabilities: ["read-docs"],
  requiresApproval: false,
  allowedSources: ["published"],
}
```

And these are the rules in force this evening.

```js
{
  id: "policy-01",
  action: "read-docs",
  allowedStatuses: ["published"],
  requireOwner: true,
  requireCurrentVersion: true,
}
```

Pass all three across the desk.

```js
function canAgentAccessDocument(agent, document, policies) {
  // Return both a decision and an explanation.
}
```

Now remove the owner’s name from the page and move the product ahead an edition. I’d like to give the visitor both reasons for the delay.

```js
{
  allowed: false,
  reasons: [
    "Document has no owner",
    "Document version does not match the active product version",
  ],
}
```

For a finale, put the name back and try again. I’d be pleased to hear just one complaint this time.

I keep thinking about our customer waiting for Friday. I’d give them a button too. It would say “That fixed it.”
