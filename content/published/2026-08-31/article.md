---
status: published
date: 2026-08-31
title: The shop that sold the assistant a new verb
summary: An automatic update can change what a coding assistant knows how to do. I’d start the inspection with a two-line edit.
tags: ["Governance"]
description: An automatic update can change what a coding assistant knows how to do. I’d start the inspection with a two-line edit.
---

Take a look at the renewal notice for an imaginary piece of office software. There’s been a small improvement to the instructions that come with it.

```diff
- May query production logs.
+ May query and modify production logging configuration.
```

Until yesterday the assistant could read the logbook. Today it would also like to rearrange the security cameras.

Somebody still has to give it permission. I’m very interested in whether that somebody gets a look at the new verb.

## A regular delivery

GitHub sells a coding assistant called Copilot. Teams can outfit it with plugins, much the way you might add a password manager to a browser. This week GitHub gave enterprise administrators the option of letting plugins update themselves from marketplaces the company approves.

Say we buy a skill that helps the night shift look into outages. I’d want a look at the list of things it can do every time the shop sends round a new edition. Here are the two parcels we might get on the same day.

```text
Repository changes

and

Agent capability changes
```

Have a look around an ordinary software project. There are some predictable places to find a change to the product.

```text
src/
tests/
api/
components/
```

Now take a look at the files where somebody might have left the assistant its marching orders.

```text
AGENTS.md
skills/
instructions/
schemas/
docs/
policies/
```

Which one gets the correction when the boss decides the logbook is strictly for reading? I’d try following one instruction on its way out of the office.

```text
Canonical policy
      ↓
Agent rule
      ↓
Tool restriction
      ↓
Human-facing explanation
```

Then I’d check the other desks for carbon copies.

```text
policy.md

AGENTS.md

copilot-instructions.md

database-skill.md

runbook.md

...and everyone hopes they continue agreeing.
```

GitHub’s global model policy also started taking effect this week. A business can decide what happens when a fresh model arrives on the shelf. The choices it’s already made for individual models stay in place. “We use Copilot” is getting to be a surprisingly short answer to a purchasing questionnaire.

## A reader with keys

I used to worry about who’d get a copy of the manual for replacing the digital keys a company uses to sign its software. Here’s where that manual might once have gone.

```text
Product knowledge
      ↓
Documentation
      ↓
Developer
```

Add an assistant that can take a reader’s instructions and carry them out.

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

Now I’d like to put this little slip inside the cover.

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

The assistant can talk the engineer through a [key rotation](#margin-note-rotation). The engineer has the final turn of the key. Somebody has to enforce that arrangement in the service doing the signing.

GitHub also widened the range of work Copilot can review, including large changes and proposed edits from its own cloud agent. I’d be curious to see the following request make the round trip through the review department.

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

Suppose the assignment concerns this promise to a customer.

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

A test account with a controllable clock would make a fine additional member of the panel.

## A bad day for “sorta-current”

Here’s the route the page takes to the website.

```text
Markdown
   ↓
Build
   ↓
Website
```

And here are a few stops along the way I’d find useful.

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

First get the owner, edition and review date down on paper.

```yaml
owner:
product:
version:
lastVerified:
status:
```

Then see how far we can get with this admirably candid entry.

```yaml
status: sorta-current
```

[TypeScript](#margin-note-typescript) can limit the choice of words inside a program. A checker at the door can inspect the files that come in from writers.

```ts
owner: string;
```

```text
BUILD ERROR

docs/auth/tokens.md

Missing required field: owner
```

I’d be fairly happy to get that message while I still had the page open.

## A little arithmetic at reception

Suppose a prospective customer comes looking for a SOC 2 report. It’s an auditor’s account of how the company looks after things like access to its systems. Here’s the sign in reception.

```jsx
<p>Our current SOC 2 report is available.</p>
```

There’s a bit of a gamble in the word “current.” Here’s the actual report.

```js
{
  type: "SOC 2 Type II",
  reportDate: "2026-06-30",
  access: "request",
  owner: "security"
}
```

A web library like React lets us hand a little piece of the page the facts and have it draw the sign. Look at the other things we might know about the visitor before we decide which sign to put up.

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

```jsx
<ArtifactStatus artifact={report} />
```

```jsx
<DocumentStatus document={doc} />
```

Programmers call the result [derived state](#margin-note-derived). These two calculations are remarkably close relatives.

```text
source data
     ↓
state
     ↓
derived state
     ↓
presentation
```

```text
source knowledge
     ↓
metadata
     ↓
derived knowledge state
     ↓
reader experience
```

For a product covered by the EU AI Act’s Article 50 disclosure rules I’d follow one obligation right down to the place the visitor actually meets the assistant.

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

```jsx
<AiInteractionDisclosure />
```

## The inspection

I’d make a miniature register with a page, a claim from that page and the setting we can go and check.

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

```js
{
  id: "CLAIM-001",
  statement: "API tokens expire after 90 days.",
  source: "SOURCE-001",
  verifiedAt: "2026-08-18"
}
```

```js
{
  id: "SOURCE-001",
  type: "configuration",
  path: "src/auth/token-policy.ts"
}
```

Now invite the assistant in and ask what it wants to do with the page.

```js
{
  document: "DOC-001",
  retrieve: true,
  summarize: true,
  modify: false
}
```

Here’s the display I’d put in front of the editor.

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

For the last experiment I’d send the editor home, have the shop deliver the overnight update, and repeat exactly the same request in the morning.

I want to know if the answer changes before anybody’s opened the mail.
