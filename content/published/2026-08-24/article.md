---
status: published
date: 2026-08-24
title: The wrong answer came in a very respectable second
summary: Google has put a number beside the passages a program finds in its manuals. I’ve got a question for the runner-up.
tags: ["AI Agents", "Retrieval"]
description: Google has put a number beside the passages a program finds in its manuals. I’ve got a question for the runner-up.
---

An employee has lost a laptop. Their manager would quite like to cancel the little electronic pass the computer uses to get into the company’s software.

Ask the help site about the pass and imagine getting these four results back.

```text
0.93  Rotate an API token
0.78  API token permissions
0.51  OAuth refresh tokens
0.37  Password rotation
```

A very good page on replacing your own key has romped home with a score of .93. The manager would probably be better off opening the one about permissions.

On Friday, [Google](https://developers.google.com/knowledge/release-notes) gave programmers a peek at the marks it awards in a contest like this. Its Developer Knowledge API lets an application search Google’s technical manuals and take away relevant passages. Each passage now comes with a [relevance score](#margin-note-relevance).

I’ve been waiting for somebody to let us see the runners-up.

## A day at the races

The old search experiment was a short one.

```text
Question
  ↓
Search magic
  ↓
Some chunks
  ↓
AI answer
```

Publishing teams already have a fair few questions for a new page. I’d take the first set to the copy desk.

```text
Does the page build?
Are the links valid?
Does the code example run?
```

Then I’d take the second set to the person standing beside the missing laptop’s empty bag.

```text
Can the system find the right knowledge
for realistic user language?
```

Let’s run two questions past our imaginary search engine. I’ve written down the page I hope will win each race.

```js
const queries = [
  {
    query: "How do I replace an expired token?",
    expectedDocument: "api-token-rotation"
  },
  {
    query: "Can an admin revoke someone else's token?",
    expectedDocument: "token-administration"
  }
];
```

Now go down the list until that page turns up.

```js
function evaluateRetrieval(results, expectedDocument) {
  return results.findIndex(
    result => result.id === expectedDocument
  );
}
```

The first place in this [JavaScript list](#margin-note-list) is numbered zero. Minus one is the result that would get me out of my chair. We’ve gone all the way down the list and the page I was hoping to find is missing.

Before I start rewriting the page, I’d go looking for the person in charge of the counter.

## A checkup for the checkup

[Backstage](https://backstage.spotify.com/release-notes/) started at Spotify as a place for developers to look up the services their colleagues had built. One of its additions is Soundcheck, which inspects those services against a team’s expectations. In August it got a Health page where people can investigate trouble with the checks themselves.

Follow the date on a manual through one of those inspections.

```text
Documentation freshness check
        ↓
Repository collector
        ↓
GitHub API
        ↓
Rate limit reached
        ↓
No current data
```

A field that gives us these choices can accommodate quite a range of mornings at the office.

```text
PASS
We checked and the requirement is satisfied.

FAIL
We checked and the requirement is not satisfied.

UNKNOWN
We could not reliably check.
```

```ts
type VerificationStatus =
  | "verified"
  | "failed"
  | "unknown"
  | "stale";
```

[Backstage 1.54](https://backstage.io/docs/releases/v1.54.0/) also has work underway on how AI tools sign in. I’d put the search assistant in the [directory](https://backstage.io/docs/ai/) alongside the service it uses. That way the manager who gets a peculiar answer has a reasonable chance of finding somebody to call.

```text
Software catalog
Documentation
Automation
AI instructions
Permissions
```

```text
Service
  │
  ├── owned by → Team
  ├── documented by → Docs
  ├── exposes → API
  ├── operated by → Actions
  ├── accessible through → MCP
  └── guided by → Skill
```

At [MuleSoft](https://docs.mulesoft.com/release-notes/developer-hub/mulesoft-developer-hub-release-notes), which helps businesses connect their software, visitors to the developer hub can look for the service itself and the tools an assistant can use to call it. Consider the length of these two journeys.

```text
Human
  ↓
Navigation
  ↓
Page
  ↓
Action
```

```text
Agent
  ↓
Structured discovery
  ↓
MCP / API / Markdown
  ↓
Action
```

I’m especially keen to get the region right on the second trip. An Australian customer can have a perfectly good account and a very long morning trying to use it at the wrong address.

```json
{
  "region": "au1",
  "apiBaseUrl": "...",
  "mcpEndpoint": "..."
}
```

[Redocly](https://redocly.com/blog/ai-features-summer-2026) now lets publishers give assistants an entrance through MCP, a protocol that lets programs discover tools and ask them to do specific jobs. I’d like to know where the search begins for each of these readers.

```text
Public API docs
Customer-only implementation guides
Partner documentation
Internal runbooks
Security procedures
Beta feature documentation
```

Here’s the route I’d give our manager.

```text
User
  ↓
Identity
  ↓
Permissions
  ↓
Eligible knowledge corpus
  ↓
Retrieval
  ↓
AI answer
```

There’s quite a bit of material I’d rather keep out of the waiting room in the first place.

```text
Everything
  ↓
AI
  ↓
"Please remember not to reveal secret things"
```

```text
Authentication
Who is requesting?

Authorization
What can they access?

Retrieval
Which permitted information is relevant?
```

## A disagreement at the copy desk

[GitLab](https://docs.gitlab.com/development/documentation/agents_md/) hosts software projects and maintains a rather substantial library of its own. It’s drawn a useful distinction between the instructions an assistant gets while it’s helping someone write and the ones it gets when a draft comes up for inspection.

```text
STYLE_GUIDE.md

AGENTS.md

CLAUDE.md

COPILOT_INSTRUCTIONS.md

REVIEW_AGENT.md
```

Imagine receiving these two notes about the same heading.

```text
Style guide:
Use sentence case.

Agent instructions:
Use title case.

Reviewer:
Nobody remembers why.
```

I’d keep a single signed copy of the house rules and send everybody back there to settle a dispute.

```text
Canonical documentation standard
          ↓
   Agent-specific guidance
          ↓
     Authoring agent

Canonical documentation standard
          ↓
   Review-specific guidance
          ↓
      Review agent
```

```text
Canonical product metadata
      ↓
Human docs
      ↓
Agent context
      ↓
Support knowledge
      ↓
Trust center
```

[Acceldata](https://engineering.acceldata.io/accelerating-technical-documentation-with-ai-guardrailed-code-tested-self-improving/) helps companies watch what happens to their data. Its own documentation assistant gets to consult the running product as well as the code. Give these two writers the same ticket and see which one discovers a missing menu.

```text
Ticket
  ↓
LLM
  ↓
Documentation draft
```

```text
Feature intent
    ↓
Codebase
    ↓
Running application
    ↓
Agent
    ↓
Generated procedure
    ↓
Execution / validation
    ↓
Human review
```

Especially if they’ve been asked to vouch for a line like this.

```js
client.tokens.create(...)
```

## Who gets to see the results?

[Context](https://www.context.ai/trust-center) expanded its trust centre on August 14 with details of where the software runs, how it handles information and who can request the reports behind its security claims. Trustible has been freshening up its own front office too.

```text
Public policies
Certifications
Audit reports
Bridge letters
Subprocessor updates
Penetration-testing reports
Security disclosures
Change history
Request-access workflows
```

```js
{
  artifact: "SOC 2 Type II",
  auditPeriodEnd: "2026-06-30",
  publishedAt: "2026-08-18",
  expiresAt: null,
  bridgeLetterAvailable: true,
  access: "request"
}
```

One benefit of [React](https://react.dev/blog) is that I can give the piece of the page that displays the report its dates and access conditions and have it work out what to show a particular visitor. Here are two job descriptions for that piece. One gives the painter an awful lot of say over the verdict.

```jsx
<ArtifactValidity artifact={soc2Report} />
```

```jsx
<GreenCardWithDate />
```

## The rematch

For our own search experiment, make a card for each page. Add a few questions from people doing quite different jobs. Keep the complete running order when the results come in.

```js
{
  id,
  title,
  body,
  owner,
  version,
  audience,
  status
}
```

```js
const testQueries = [
  {
    query: "How do I revoke a user token?",
    expected: "admin-token-revocation"
  },
  {
    query: "What happens when my token expires?",
    expected: "token-expiration"
  }
];
```

```js
const results = [
  {
    documentId: "admin-token-revocation",
    relevance: 0.92
  },
  {
    documentId: "token-security",
    relevance: 0.71
  },
  {
    documentId: "oauth-refresh",
    relevance: 0.43
  }
];
```

This time our manager gets a splendid result.

```text
QUERY
How do I revoke a user token?

EXPECTED DOCUMENT
Admin token revocation

RETRIEVED
0.92  Admin token revocation       ✓
0.71  Token security
0.43  OAuth refresh
```

I’d fill in the following function and see how many ways we can spoil the day with a page that comes in first.

```js
function evaluateResult(test, results, documents) {
  // Was the expected document retrieved?
  // What rank?
  // Is the top result deprecated?
  // Is the top result authorized?
}
```

```text
Retrieval tests: 5

3 passed
1 wrong document ranked first
1 deprecated document ranked first
```

```text
SOURCE INTEGRITY

Is the underlying fact authoritative?

        ↓

CONTENT INTEGRITY

Does the documentation represent it correctly?

        ↓

RETRIEVAL INTEGRITY

Does the system retrieve the correct documentation?

        ↓

ACTION INTEGRITY

Does the person or agent act appropriately on what was retrieved?
```

Then give the missing laptop’s owner a turn. Same search box. Same words. Very different set of keys.

I’m rooting for second place.
