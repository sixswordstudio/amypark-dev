---
status: published
date: 2026-08-10
title: I’d like to see the picture after you download it
summary: The label was there when the image left the studio. Now for a little trip through the export menu.
tags: ["Governance", "Security"]
description: The label was there when the image left the studio. Now for a little trip through the export menu.
---

Imagine a family photograph of six people on a beach. Five are looking at the camera. Through a small miracle of modern software the sixth has finally opened his eyes.

In the photo editor there’s a little notice explaining that AI helped with the picture. It’s in the grey area just outside the frame. I’m wondering how much of that news is going to make it into the Christmas card.

## The trip to the printer

On August 2 the [EU AI Act’s Article 50 transparency provisions](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content) began to apply. They cover several situations, including telling people when they’re interacting with certain AI systems and marking certain kinds of generated or altered material in a form a machine can read. [The details](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content) depend on the job, the circumstances and who’s doing it.

Let’s take a fictional image service whose team has worked out what applies to one of its exports. I’d like to follow the decision into the file that lands in Downloads.

```text
Regulatory obligation
        ↓
Product requirement
        ↓
Implementation
        ↓
Verification
        ↓
Evidence
        ↓
Customer-facing claim
```

Here’s the card I’d give the engineer in charge of the export. I’m particularly keen to keep the visible notice and the [machine-readable marker](#margin-note-marker) in separate boxes.

```yaml
controlId: AI-TRANSPARENCY-01

requirement:
  source: EU-AI-ACT
  article: 50

capability:
  name: generated-image-export

implementation:
  component: provenance-service
  visibleDisclosure: true
  machineReadableMarker: true

verification:
  automatedTest: tests/provenance/export.spec.ts

documentation:
  customerPage: trust/ai-generated-content

owners:
  engineering: media-platform
  compliance: responsible-ai

lastVerified: 2026-08-06
```

A web page could look up the result of the last inspection and display it like this.

```jsx
<TransparencyStatus control={control} />
```

I’d have some fairly stiff questions for the author of this alternative.

```jsx
<p>All AI-generated images are compliant with Article 50.</p>
```

Especially after I’d sent a copy through the family group chat and saved it again at the other end.

## The guide goes back into the machine

[GitBook](https://www.gitbook.com/blog/create-documentation-with-ai-and-mcp) makes a home for software manuals. This week I got interested in [an excursion through one of those manuals](https://www.gitbook.com/blog) that ends with the visitor putting something back on the shelf.

Here’s the familiar trip.

```text
Documentation
     ↓
AI retrieves it
     ↓
AI answers question
```

With a connection through the Model Context Protocol an assistant can consult the existing pages, draft a new one in the house style and, with the right [permissions](#margin-note-permissions), send it back into [GitBook](https://www.gitbook.com/blog/create-documentation-with-ai-and-mcp).

```text
Product knowledge
       ↓
Documentation
       ↓
AI retrieves documentation
       ↓
AI performs work
       ↓
AI creates or proposes documentation
       ↓
Human verifies
       ↓
Documentation changes
```

Now imagine that our assistant finds a promise about every photo retaining its label. Half a dozen articles say so. Where did the first one get it? Here’s my proposed order of inquiry.

```text
LEVEL 1
Executable source / schema / configuration

LEVEL 2
Verified product specification

LEVEL 3
Canonical documentation

LEVEL 4
Derived documentation

LEVEL 5
Generated summaries and AI answers
```

Google gives programs [a way into its own manuals](https://developers.googleblog.com/introducing-the-developer-knowledge-api-and-mcp-server/) through a developer service and an MCP server. I’d start the search there for a question about a Google tool. For a question about our Christmas card I’m still going to want the picture.

## The signature on the parcel

If an assistant puts a new page up, I’d like to be able to send a query back to the person who asked it to. [GitHub’s enterprise activity records](https://docs.github.com/en/copilot/reference/agentic-audit-log-events) can tie an action to the agent, the person who got it started and the session they were in.

```text
Human
  ↓ delegates
Agent
  ↓ invokes
Tool
  ↓ accesses
Resource
  ↓ performs
Action
```

Try following [that trail](https://docs.github.com/en/copilot/reference/agentic-audit-log-events) for a job with a little more at stake. This page explains how to replace the keys a company uses to sign its software. Read down to the last permission.

```json
{
  "title": "Rotate production signing keys",

  "audience": [
    "security-engineering"
  ],

  "humanAccess": "restricted",

  "agentPermissions": {
    "retrieve": true,
    "summarize": true,
    "executeProcedure": false
  }
}
```

I’d be delighted to get a summary of that procedure with my morning mail. Finding out that the keys had been replaced overnight would wake me up considerably faster.

## A forwarding address

At Spotify, [Backstage](https://backstage.io/docs/releases/v1.50.0/) grew out of the difficulty engineers had finding their way around the services other teams ran. Newer editions have been moving more of the decisions about how to put the portal together into settings a program can check against a common set of rules.

Here’s a piece of the furniture that used to go straight into a page.

```jsx
<MyPlugin url="/internal/catalog" />
```

Here’s the path I’d try with [a check at the entrance](https://backstage.io/docs/releases/v1.50.0/).

```text
Configuration
      ↓
Schema validation
      ↓
Application state
      ↓
Plugin
      ↓
Rendered experience
```

Now the guide to an old payments service can bring along the address of its successor.

```json
{
  "product": "Payments",
  "version": "4.7",
  "lifecycle": "deprecated",
  "replacementVersion": "5.0"
}
```

```jsx
<VersionStatus document={document} />
```

[React](https://react.dev/blog) gives us a way to introduce a small working piece like that into an otherwise ordinary article. I’m quite fond of its [gradual approach](https://react.dev/learn/installation) to moving in.

```text
Data
  ↓
State
  ↓
Derived values
  ↓
Components
  ↓
Interface
```

```text
Knowledge
  ↓
Metadata
  ↓
Derived status
  ↓
Documentation components
  ↓
Reader experience
```

```text
Markdown
for durable explanation

Structured data
for governed facts

React
for derived and interactive presentation
```

## One sentence under glass

For this week’s experiment I’d take a single promise about how long a software pass lasts and give it a home address, a caretaker and a date somebody last tried it.

```js
{
  id,
  title,
  owner,
  product,
  version,
  status,
  lastVerified,

  claims: [
    {
      statement,
      source,
      verifiedAt
    }
  ]
}
```

```js
{
  id: "auth-001",
  title: "API Token Expiration",
  owner: "identity-team",
  product: "Developer API",
  version: "4.2",
  status: "published",
  lastVerified: "2026-08-04",

  claims: [
    {
      statement: "API tokens expire after 90 days.",
      source: "src/auth/token-policy.ts",
      verifiedAt: "2026-08-04"
    }
  ]
}
```

Make the sentence itself the part you can inspect.

```jsx
<ClaimEvidence claim={claim} />
```

```text
API tokens expire after 90 days.

SOURCE
src/auth/token-policy.ts

VERIFIED
August 4, 2026
```

Then work out what you’d like the page to say if the source goes missing or the date of the last test gets a bit embarrassing.

```js
function getClaimStatus(claim, today) {
  // verified
  // stale
  // missing-source
}
```

```text
DOCUMENT STATUS

✓ Verified
⚠ Stale
? Unsupported claim
✕ Deprecated
```

There are two ways of remembering the verdict. One relies on us being here the day the calendar turns over.

```js
claim.status = "stale";
```

```text
verification date
+
current date
+
freshness policy
```

```text
                    KNOWLEDGE
                       │
          ┌────────────┼────────────┐
          │            │            │
        Human        Agent       Auditor
          │            │            │
          └────────────┼────────────┘
                       │
                 Knowledge layer
                       │
          ┌────────────┼────────────┐
          │            │            │
        Docs        Schemas       Policies
          │            │            │
          └────────────┼────────────┘
                       │
                  Source systems
                       │
          ┌────────────┼────────────┐
          │            │            │
        Code       Runtime       Evidence
```

I’d like the Christmas card to get the same treatment. Take the copy that came back through the family chat, feed it to the checker and see what survived.

I suspect Uncle John will have his eyes open either way.
