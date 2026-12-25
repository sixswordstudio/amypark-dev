---
status: published
date: 2026-08-17
title: Did I just do that twice?
summary: An assistant loses the receipt for a change it made in a developer portal. A single word in the instructions could save it a very expensive second try.
tags: ["AI Agents", "Developer Portals"]
description: An assistant loses the receipt for a change it made in a developer portal. A single word in the instructions could save it a very expensive second try.
---

I’m rather fond of the lift button. It can accommodate quite a range of temperaments. There’s the person who presses it once and waits. There’s the person who arrives six seconds later, sees the light on, and feels obliged to press it again.

Both get the same lift.

I’d like to be able to tell an AI assistant which of the buttons at work behave that way.

## A trip to Spotify’s front desk

[Backstage](https://backstage.io/docs/next/releases/v1.53.0/) began at Spotify as a place for engineers to find out what their colleagues had built. A directory entry for a service might have started out with these particulars.

```text
Service
Owner
Repository
Documentation
API
Runbook
Deployment
```

Give the directory a way to take requests from a software assistant and the verbs start arriving.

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

Version 1.53 of Backstage brought some practical changes for these visitors. Programs connecting to its MCP actions service now need to use [Streamable HTTP](#margin-note-stream). The older connection that relied on Server-Sent Events has gone. And the people writing actions are being encouraged to tell visitors a little more about what happens when they use one.

Look at this name.

```text
catalog.updateEntity
```

Would you feel comfortable pressing it twice? Here’s the card I’d hang beside an imaginary update tool that could do some damage.

```yaml
name: catalog.updateEntity

readOnly: false
destructive: true
idempotent: false

requiresConfirmation: true

permissions:
  - catalog.entity.update
```

Two words on that card are especially easy to get tangled up. The first asks whether we’ll change anything at all.

```text
readOnly
```

The second asks what will happen if we repeat ourselves.

```text
idempotent
```

An operation can be [idempotent](#margin-note-repeat) and make quite a dramatic change to the office on its first outing. Here’s a candidate.

```text
status = "archived"
```

Compare that with the prospects for the popularity of a download if we let an impatient visitor loose on this one.

```text
incrementDownloadCount()
```

## The edition called four

[Backstage](https://backstage.io/docs/ai/mcp-actions/) also got better at following definitions in TypeScript from one settings file into another. A tool checking a configuration can now go and look up an imported type. That makes a nice excuse to try feeding it a little creative writing.

```yaml
product: Payments
version: four-point-two
status: sorta-current
owner: maybe-integrations
```

Suppose somebody wants to ask this question of the version.

```text
version >= 4.0
```

Here’s a proposed entry form for the manual. Take a minute to see which of the writer’s liberties it can catch.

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

```yaml
status: sorta-current
```

There’s still quite a range of things a person could enter under owner. We can ask a second checker to look the owner up in the company directory while the manual goes through the press.

```text
Markdown
+
Git
+
Pull requests
+
CI
```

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

```ts
owner: string;
```

```text
BUILD FAILED

docs/authentication/api-keys.md
Missing required property: owner
```

## The package has arrived. Has anybody opened it?

[Redocly](https://redocly.com/blog) makes tools that turn a description of a web service into a reference manual. Its proxy can stand between a program and the service and compare the messages going back and forth with what the manual promises.

Here’s the ordinary route to publication.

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

This is the response our fictional manual expects.

```yaml
responses:
  '200':
    description: Success
```

This one turns up in the post.

```http
202 Accepted
```

The server’s accepted the job. It may be some time before the work is finished. Think of the trouble that could cause a program that’s already started on the next instruction.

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

At [GitBook](https://www.gitbook.com/blog/create-documentation-with-ai-and-mcp) a visitor can ask an assistant to search the published manuals. There’s a separate entrance for an authenticated assistant that can edit them. I’d be very curious about the trail a number takes between those two doors.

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

```text
Published docs
      ↓
Agent reads them
      ↓
Agent modifies them
      ↓
Immediately published
```

Suppose this is the original entry.

```text
Token lifetime = 30 days
```

And this is the assistant’s excellent corroborating source.

```text
Tokens expire after 30 days.
```

I’d follow the pair home to the setting in the software. Here’s a record of the route, with a different number to investigate.

```text
SOURCE FACT
    ↓
Canonical interpretation
    ↓
Derived documentation
    ↓
AI answer
```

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

## The office move

[OpenAI’s engineering team](https://openai.com/index/harness-engineering/) tried keeping instructions for its coding agents together in one enormous file called AGENTS.md. The team describes how old advice piled up and crowded out space for the job at hand.

```text
AGENTS.md

EVERYTHING THE AGENT MIGHT EVER NEED
```

They ended up with a short directory and a series of destinations you could visit on business.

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

[New Backstage installations](https://backstage.io/docs/next/releases/v1.53.0/) also have somewhere to keep a visitor’s preferences in a database. This will be particularly welcome news to anyone who has ever taken a loaner laptop to work.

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

```text
Amy prefers JavaScript.
```

There’s one detail I’d fetch separately when Amy gets to the office.

```text
Product version = 4.2
```

```jsx
const [version, setVersion] = useState("4.2");
```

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

## The luggage test

[React](https://react.dev/blog) lets a page pass facts down to the pieces that draw it. Let’s pack a few things for the trip. This is a fact we got from the office.

```jsx
<ComplianceStatus status={control.status} />
```

One of the following needs a clock. The other needs somebody to remember to change it.

```js
const stale =
  daysSince(lastVerified) > freshnessLimit;
```

```js
stale: true
```

I’d give each travelling companion a good descriptive name.

```jsx
<Card />
```

```jsx
<SourceOfTruth />
<VersionWarning />
<ControlEvidence />
<OwnerStatus />
```

These are the choices our visitor gets to make along the way.

```text
selectedVersion
selectedAudience
permissions
environment
```

For a product subject to [the EU AI Act’s transparency requirements](https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems), one of the things I’d want to find on arrival is the notice that tells a visitor when they’re dealing with a machine. The [European Commission](https://digital-strategy.ec.europa.eu/en/faqs/signing-code-practice-transparency-ai-generated-content) has guidance for organizations choosing how to meet those requirements. I’d give a reviewer the longer of these two itineraries.

```text
"We comply."
```

```text
Here is the obligation.

Here is the control.

Here is the implementation.

Here is the test.

Here is the evidence.

Here is the public explanation.
```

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

## The missing link

Build a little map with three kinds of entries. Give them some addresses, then follow the trail from the manual back to the setting for our electronic passes.

```js
documents
claims
sources
```

```js
{
  id: "DOC-001",
  title: "API Token Security",
  owner: "identity-team",
  claimIds: ["CLAIM-01"]
}
```

```js
{
  id: "CLAIM-01",
  statement: "API tokens expire after 90 days.",
  sourceId: "SOURCE-01",
  lastVerified: "2026-08-12"
}
```

```js
{
  id: "SOURCE-01",
  type: "configuration",
  path: "src/auth/token-policy.ts"
}
```

```text
Document
    ↓ contains
Claim
    ↓ supported by
Source
```

Now move the file with the setting. Put it back and advance the clock past the review date. The two complaints we’re looking for sound quite different.

```text
⚠ Unsupported claim

"API tokens expire after 90 days."

Referenced source SOURCE-01 cannot be resolved.
```

```text
⚠ Verification expired
```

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

For the grand opening, I’d ask the assistant to make the correction. Then I’d stand behind it and reach over its shoulder for the button.

What happens if we both press it?
