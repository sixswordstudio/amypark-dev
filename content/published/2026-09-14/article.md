---
status: published
date: 2026-09-14
title: What happens to page 100,001?
summary: There’s a limit to what fits in the directory an AI assistant takes away from a website. A manual publisher hit it.
tags: ["AI Agents", "Retrieval"]
description: There’s a limit to what fits in the directory an AI assistant takes away from a website. A manual publisher hit it.
---

I’ve given this story the wrong unit of measurement. You can lose a page a great deal sooner than that.

The limit at [Mintlify](https://www.mintlify.com/blog) was 100,000 characters. That’s how much room the company allowed in a text file called llms.txt. Mintlify runs documentation sites for software companies. The file is a sort of pocket directory an AI assistant can pick up on the way in.

Every title, address, and helpful little description takes up some of the allowance. Put a moderately prolific software company on the premises and eventually somebody’s instructions get left off the list.

I’d put money on the entire missing page being available to anyone who knows the address.

## An excursion to the stacks

On September 1 [Mintlify described](https://www.mintlify.com/blog) how it broke the directory into smaller directories. Here’s the original travel plan.

```text
Human documentation
        ↓
Convert everything into machine-friendly text
        ↓
Give it to the agent
```

And here’s the walk I’d take if I were in a hurry to cancel a key.

```text
Documentation index
        │
        ├── Authentication
        │      ├── API keys
        │      ├── OAuth
        │      └── Service accounts
        │
        ├── APIs
        │      ├── Payments
        │      └── Accounts
        │
        └── Administration
               ├── Users
               └── Permissions
```

Tuck this inside the entry for the page on [revoking tokens](#margin-note-revoke). I like the idea of getting the version number before I make the trip.

```js
{
  id: "auth-token-revocation",
  product: "Developer Platform",
  concept: "authentication",
  task: "revoke-token",
  audience: ["administrator"],
  version: "5.x",
  status: "canonical"
}
```

A week later the people at [GitBook](https://www.gitbook.com/blog/how-we-rebuilt-gitbooks-docs) told the story of rebuilding their own manual. GitBook sells software for organizing technical information. I take considerable comfort in hearing that the people who do this for a living can also wake up one morning and find themselves in a house with two kitchens.

Here’s how the floor plan can develop over the years.

```text
Feature ships
   ↓
Page appears

Another feature ships
   ↓
Another page appears

Team reorganizes
   ↓
New category appears

Acquisition happens
   ↓
Another documentation island appears
```

Read these names as someone who’s just joined the company.

```text
Platform
Solutions
Advanced Platform
Integrations
New Platform
Developer Tools
Legacy Integrations
```

[The team](https://www.gitbook.com/blog/how-we-rebuilt-gitbooks-docs) brought the material together in a single GitHub repository and organized it around what visitors came to do. Their AI tools helped with the move. I suspect the longer conversation was about which kitchen had the good knives.

## An extraordinarily short visit

On September 4 [ReadMe](https://docs.readme.com/main/changelog/themes-multiplayer-editing) started counting visits to the machine directory, its list of services, its skills index, and the calling card for its MCP server. A writer used to [the old figures](https://docs.readme.com/main/changelog/themes-multiplayer-editing) might have a moment of alarm.

```text
page views
sessions
bounce rate
search terms
time on page
navigation path
```

```text
session depth = terrible
time on page = 0
pages per visit = 1
```

It could be quite an achievement to get the visitor out the door in a matter of seconds. I’d like to ask a few more questions in the lobby.

```text
Agent retrievals

Canonical-source retrieval rate

Deprecated-content retrieval rate

Top queries with weak retrieval confidence

Documents repeatedly retrieved together

Human vs agent traffic

Retrieval-to-action conversion

Agent-triggered documentation failures
```

```text
Documentation retrieved
       ↓
Procedure attempted
       ↓
Step 3 failed
```

Here’s a fictional week at the desk that hands out [API tokens](#margin-note-token). I’m interested in the 31 people who couldn’t find the menu.

```text
CREATE API TOKEN

1,284 retrievals this week

Procedure completion:
96.7%

Failures:
31 users could not locate
"Security → API Tokens"

Possible UI/documentation drift detected.
```

Keep that menu name handy. We’ll need it in a minute.

## Somebody actually tried the command

[GitHub](https://github.blog/changelog/2026-09-11-auto-resolution-and-analysis-updates-in-copilot-code-review/) keeps copies of software projects and gives programmers a place to look over a colleague’s proposed changes. On September 11 it gave Copilot, its automated reviewer, a wider selection of tools for building and testing the work in front of it. In the lighter review mode, several assistants can now contribute findings to the same report.

I’ve got a lovely assignment for [the new reviewer](https://github.blog/changelog/2026-09-11-auto-resolution-and-analysis-updates-in-copilot-code-review/). Here’s a line from a made-up installation guide.

```md
Run:

npm run build-docs
```

Would you mind?

```bash
npm run build-docs
```

```text
npm error Missing script: "build-docs"
```

I’d hang on to that error message. Look how little room there is for a surprise in this arrangement.

```text
AI writes documentation
      ↓
AI reads documentation
      ↓
AI says "looks good"
```

And how quickly we got one when we tried this.

```text
AI proposes documentation
      ↓
Environment is interrogated
      ↓
Commands are run
      ↓
Examples are executed
      ↓
UI workflow is exercised
      ↓
Results are compared
      ↓
Human reviews unresolved meaning
```

Once the build works I’d give the reviewer a little test for the request that creates a token.

```js
expect(result.status).toBe(201);
```

And these directions for getting there.

```text
Open Settings
      ↓
Click Authentication
      ↓
Click Create API token
      ↓
Confirm dialog appears
```

Take another look at the menu the 31 readers were hunting for. Anybody fancy trying the directions on the current edition of the site?

## A change of scenery

[React](https://react.dev/blog/2026/09/09/react-19-3) gives a web developer the pieces to assemble a working guide. On September 9 [version 19.3](https://react.dev/blog/2026/09/09/react-19-3) brought View Transitions and [Fragment refs](https://react.dev/blog/2026/09/09/react-19-3) into the stable release. One can ease the reader from one view to another. The other lets a programmer reach a group of elements on the page together. Here are some families I’d like to keep together during a move.

```text
Procedure steps

Code tabs

API parameter groups

Callout collections

Search results

Version-specific fragments
```

There’s another arrival called [Trusted Types](https://react.dev/blog/2026/09/09/react-19-3). Take a look at all the places material can come from before it reaches the browser.

```text
Markdown

MDX

API descriptions

OpenAPI examples

user-generated comments

generated AI output

third-party embeds

code snippets

support content
```

I’d use a browser policy to require a visit to an approved function on the way into any opening that takes raw HTML. I’d be especially interested in how [the finished page](https://react.dev/blog/2026/09/09/react-19-3) handles a sample that includes someone else’s markup.

## The buyer at the door

A purchaser about to send company records to a new supplier has a related problem. Can anybody find the current answer to a question about how the supplier handles data?

[Drata](https://drata.com/updates) helps companies gather the paperwork behind those decisions. On September 9 it introduced a [workflow for investigating vendors](https://drata.com/updates). Follow one assurance through a purchasing decision.

```text
Vendor
   ↓
Evidence
   ↓
Criteria
   ↓
Assessment
   ↓
Residual risk
   ↓
Decision
   ↓
Record
```

Each stop below gives a buyer a little more to go on.

```text
Somebody wrote the sentence.
```

```text
Security reviewed the sentence.
```

```text
The sentence belongs to a control
with an owner and review date.
```

```text
The control is attached to continuously
collected technical evidence.
```

```text
A change in evidence can flag the
customer-facing claim for review.
```

For companies dealing with [the EU AI Act’s transparency provisions](https://digital-strategy.ec.europa.eu/de/policies/guidelines-ai-transparency-obligations), I’d take one applicable disclosure and follow it into the interface where a person first encounters the software.

```text
Regulatory interpretation
        ↓
Product requirement
        ↓
Implementation
        ↓
Automated test
        ↓
Evidence
        ↓
Public claim
```

## A tiny lost-and-found

For this week’s project, keep a directory, a diary of what visitors asked for, and the results of a few attempts to follow the directions. Here’s room for all three.

```js
{
  id,
  title,
  owner,
  version,
  status,
  lastVerified
}
```

```js
{
  query: "how do I revoke an API token",
  documentId: "token-revocation",
  readerType: "agent",
  relevanceScore: 0.91
}
```

```js
{
  documentId: "token-revocation",
  test: "tests/token-revocation.spec.js",
  lastResult: "passed"
}
```

I’d have a go at these questions with the first week’s entries.

```text
Which documentation gets used most by agents?

Which deprecated pages are still being retrieved?

Which high-traffic documents have not been verified recently?

Which procedures currently have failing tests?

Which documents have no owner?
```

```text
                   PRODUCT REALITY
                         │
             ┌───────────┼───────────┐
             │           │           │
           Code       Runtime     Configuration
             │           │           │
             └───────────┼───────────┘
                         │
                    KNOWLEDGE MODEL
                         │
          ┌──────────────┼──────────────┐
          │              │              │
       Claims         Metadata        Evidence
          │              │              │
          └──────────────┼──────────────┘
                         │
                  DELIVERY SYSTEM
                         │
        ┌────────────────┼────────────────┐
        │                │                │
      Human            Agent           Auditor
       docs           retrieval        evidence
        │                │                │
        └────────────────┼────────────────┘
                         │
                  OBSERVABILITY
                         │
             Retrieval / tests / drift
```

Then I’d take the most popular page in the directory and move its entry to the very bottom. Give the assistant a fresh start and ask the same question.

How far down the list does it get?
