---
status: published
date: 2026-09-21
title: Who’s opening the manual 1,842 times?
summary: A documentation company counted the machines coming through the door. I’d like to know how many of them had to come back.
tags: ["AI Agents", "Retrieval"]
description: A documentation company counted the machines coming through the door. I’d like to know how many of them had to come back.
---

Here’s a small mystery for a Monday morning. In a fictional set of website logs, the instructions for cancelling a developer’s access key have been fetched 1,842 times in a week.

Perhaps we’ve had an exciting week in security. Or perhaps one particularly determined computer is having a terrible time getting a key cancelled.

There’s a way to go looking for that computer now.

## Two sorts of foot traffic

[Mintlify](https://www.mintlify.com/) hosts manuals for companies that make software. In July, AI agents accounted for [66 percent of the traffic it measured](https://www.mintlify.com/blog/knowledge-engineer) across those sites. It’s quite a sight to see the machines outnumber us at the circulation desk. [One person with a question](https://www.mintlify.com/blog/state-of-ai) can send a program back to the shelves a dozen times.

Here’s the trip we’re accustomed to counting.

```text
Person
   ↓
opens page
   ↓
reads page
   ↓
clicks another page
```

Here’s the trip a visitor with an assistant might take.

```text
Person
   ↓
asks agent
   ↓
agent retrieves docs
   ↓
agent discovers tool
   ↓
agent calls tool
   ↓
tool fails
   ↓
agent retrieves more docs
```

For the second trip I’d pack a few extra details with the page. Here’s the old parcel.

```text
Here is some Markdown.
```

And the label I’d like on the new one.

```json
{
  "title": "Revoke an API token",
  "product": "Developer Platform",
  "version": "6.x",
  "audience": ["administrator"],
  "task": "token-revocation",
  "status": "canonical",
  "owner": "identity-platform",
  "lastVerified": "2026-09-14"
}
```

The label says which edition to use and who has the authority to do the job. Back at the desk I’d start a running tally.

```text
Knowledge published
       ↓
Knowledge retrieved
       ↓
Knowledge interpreted
       ↓
Action selected
       ↓
Action attempted
       ↓
Outcome observed
```

On September 18 [ReadMe](https://readme.com/), another company that runs developer guides, gave all its customers [a look at the calls](https://docs.readme.com/main/changelog/ask-ai-v2) coming through their [MCP](#margin-note-mcp) servers. These are the services assistants use to ask for information or get something done. A publisher can see which programs came in, which tools they tried, and how often they got an error. There’s a [new edition of Ask AI](https://docs.readme.com/main/changelog/ask-ai-v2) in the same release.

A day earlier [GitHub](https://github.com/) started reporting which custom assistants, skills, plugins and shortcuts people use with its coding tools. I’d take [those figures](https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api/) and [the library records](https://docs.readme.com/main/changelog/ask-ai-v2) along to the same meeting. They’re two interesting views of the journey. Matching up an individual traveller would take more information.

## A field trip to the loading dock

[Redocly](https://redocly.com/) builds reference sites for software services. Its experimental [introspect-mcp](https://redocly.com/blog/introspect-mcp) command goes up to a running server and asks what it can do. It writes the results into a corner of the service description called x-mcp.

Here’s the customary way to produce a list of services.

```text
Developer understands system
        ↓
Developer or writer describes system
        ↓
Documentation
```

Here’s the itinerary for a bit of [introspection](#margin-note-introspection).

```text
System
   ↓
describes observable interface
   ↓
Structured specification
   ↓
Documentation
```

Another [Redocly experiment](https://redocly.com/blog/introspect-mcp) [called generate-spec](https://redocly.com/blog/generate-openapi-from-traffic) starts with actual traffic. Here’s something it might have to work with.

```http
POST /v1/projects

201 Created

{
  "id": "p_8472",
  "name": "Example"
}
```

I can see why the company prefers that as a starting point to the following assignment.

```text
Read this 600,000-line repository
and tell me what the API probably does.
```

I’d keep a pencil handy. A successful request is a good witness to one particular afternoon. I’m also interested in what happened when the intern tried it on a free account.

In a [September 16 essay](https://www.mintlify.com/blog/knowledge-engineer) Mintlify puts a job title to the person I’d send on that errand. Here’s what I’d put on a [knowledge engineer’s](https://www.mintlify.com/blog/knowledge-engineer) desk.

```text
canonical sources
content schemas
agent retrieval
MCP descriptions
permissions
knowledge freshness
AI instructions
documentation tests
content provenance
retrieval analytics
agent failures
```

There’s an interesting difference between paying someone to look after this.

```text
Documentation output
```

And giving them time to follow this all the way round.

```text
Knowledge lifecycle
```

```text
Product reality
      ↓
Knowledge captured
      ↓
Knowledge structured
      ↓
Knowledge verified
      ↓
Knowledge published
      ↓
Knowledge retrieved
      ↓
Knowledge used
      ↓
Outcome observed
      ↓
Knowledge corrected
```

## A family outing

[React](https://react.dev/blog) is the library a lot of web developers use to build a page out of pieces. Version 19.3 gives programmers an interesting way to get hold of a group of them. A [Fragment ref](https://react.dev/blog/2026/09/09/react-19-3) can give a program access to a whole little family of elements without putting another box around them. Here are some groups I’d like to travel with.

```text
procedure

parameter group

warning

code example

version-specific section

search result group

API operation
```

Then there’s [Trusted Types](https://react.dev/blog/2026/09/09/react-19-3). When a page assembles text from all over the place, the browser can insist it goes through an approved function before handing it to a part of the page that can interpret HTML. I’d mark the stops along this route where we pick up material from outside.

```text
Source
  ↓
Parser
  ↓
AST
  ↓
Transformation
  ↓
Components
  ↓
DOM
  ↓
Browser
```

## The follow-up question

[Drata](https://drata.com/) helps companies decide whether they’re comfortable doing business with a supplier. Its [new risk service](https://drata.com/about/news/drata-debuts-agentic-third-party-risk-management-to-replace-checkbox-scoring-with-evidence-backed-defensible-vendor-risk-decisions) can keep collecting evidence about that supplier after everyone’s signed the contract. I’d be inclined to give it this old favourite from the procurement questionnaire.

```text
Question

Do you encrypt data at rest?

Answer

Yes.
```

Then I’d [pull up a chair](https://drata.com/about/news/drata-debuts-agentic-third-party-risk-management-to-replace-checkbox-scoring-with-evidence-backed-defensible-vendor-risk-decisions).

```text
What control establishes that?

Who owns the control?

What implementation satisfies it?

What evidence verifies the implementation?

When was that evidence collected?

Which customer-facing claims depend on it?
```

```text
Customer claim
      ↓
Security control
      ↓
Cloud configuration
      ↓
Evidence collection
      ↓
Verification status
```

```text
VERIFIED

FAILED

UNKNOWN

STALE
```

At [TomTom](https://www.tomtom.com/newsroom/product-focus/extending-the-tomtom-maps-and-navigation-sdk-android-example-app-with-claude-code), the company behind the navigation software, a team found a clever use for a record of wrong turns. They had Claude Code extend a sample Android app, tried it out by hand after each pass, and had the assistant write down the pitfalls in a file the next run could consult. Unexpected data types and failed builds finally got to make a contribution to the manual.

```text
Developer encounters weird problem
      ↓
Developer figures it out
      ↓
Developer continues working
      ↓
Knowledge evaporates
```

```text
Agent encounters failure
      ↓
Human/environment establishes solution
      ↓
Lesson recorded
      ↓
Skill improves
      ↓
Next attempt starts smarter
```

```text
compiler
lint
runtime
manual test
```

## Back to the 1,842 visits

Here’s how I’d set up our fictional observatory. Start with the page, save each trip to fetch it, and keep the outcome of the attempt to cancel the key.

```js
const documents = [
  {
    id: "token-revocation",
    title: "Revoke an API token",
    status: "canonical",
    owner: "identity",
    lastVerified: "2026-09-14"
  }
];
```

```js
const retrievals = [
  {
    query: "remove someone's API access",
    documentId: "token-revocation",
    agent: "coding-agent",
    relevance: 0.94
  }
];
```

```js
const toolCalls = [
  {
    tool: "revokeToken",
    documentId: "token-revocation",
    outcome: "success"
  }
];
```

Now have a look at the complaints.

```text
TOKEN REVOCATION

Agent retrievals this week: 1,842

Successful downstream actions: 94.1%

Failed actions: 5.9%

⚠ 72% of failures involved:
"administratorId missing"

Possible documentation gap:
Administrator prerequisite may not be
sufficiently represented in agent context.
```

I’d put the instructions for finding the administrator ID right next to the cancellation example. Then I’d get [ReadMe’s counter](https://docs.readme.com/main/changelog/ask-ai-v2) going again and watch how many people made it to the end of the trip.

```text
              REALITY
                 │
                 ↓
              KNOWLEDGE
                 │
                 ↓
              RETRIEVAL
                 │
                 ↓
               ACTION
                 │
                 ↓
              OUTCOME
                 │
                 ↓
             TELEMETRY
                 │
                 ↓
              REVIEW
                 │
                 └────────→ KNOWLEDGE
```

If next Monday’s readership figures are absolutely dreadful, we might have to get a cake.
