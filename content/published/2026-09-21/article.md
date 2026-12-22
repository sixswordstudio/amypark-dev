---
status: published
date: 2026-09-21
title: The agent reader is no longer hypothetical
summary: This week produced one of the clearest signals yet about where developer documentation is heading.
tags: ["AI Agents", "Retrieval"]
description: How to design for agents as documentation readers, with machine readership analytics, MCP tool documentation, and evidence in docs-as-code.
---

This week produced one of the clearest signals yet about where developer documentation is heading.

[Mintlify](https://www.mintlify.com/) published data showing that agents represented **66% of measured traffic across Mintlify-powered documentation in July**. [Mintlify](https://www.mintlify.com/blog/knowledge-engineer) [ReadMe](https://readme.com/) shipped MCP-specific analytics showing tool calls, clients, and error rates. [ReadMe](https://docs.readme.com/main/changelog/ask-ai-v2) [GitHub](https://github.com/) added enterprise usage metrics for skills, custom agents, MCP servers, slash commands, and plugins. [GitHub Blog](https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api/) [Redocly](https://redocly.com/) introduced tooling that can inspect a running MCP server and document the interface it actually exposes, while separately generating OpenAPI descriptions from observed HTTP traffic instead of asking an LLM to guess what a codebase probably does. [Redocly](https://redocly.com/blog/introspect-mcp)

Meanwhile, [Drata](https://drata.com/) released a third-party risk system explicitly built around continuous, evidence-backed decisions rather than static questionnaires and point-in-time scores. [Drata](https://drata.com/about/news/drata-debuts-agentic-third-party-risk-management-to-replace-checkbox-scoring-with-evidence-backed-defensible-vendor-risk-decisions)

There is a common idea hiding underneath all of this:

**Documentation is acquiring telemetry.**

That sounds less dramatic than “AI is transforming documentation,” but I think it is much more consequential.

Once documentation systems can observe who is consuming knowledge, what agents are invoking, which interfaces actually exist at runtime, whether documented API behavior matches production traffic, and which evidence supports a compliance claim, documentation stops being only a publishing discipline.

It starts developing a feedback loop with reality.

And feedback loops are what turn documents into systems.

## The agent reader is no longer hypothetical

Mintlify's September 16 State of Knowledge material puts a useful number on something we have been circling for months. According to its measurements, agents accounted for 66% of web traffic across Mintlify-powered documentation in July. Earlier in the year, Mintlify measured identifiable coding agents at 45.3% of requests, roughly level with traditional browser traffic, while also cautioning that some agents could not be identified reliably from user-agent data. [Mintlify](https://www.mintlify.com/blog/knowledge-engineer)

There are important caveats here. This is one documentation vendor's estate, not “66% of all developer documentation on Earth,” and traffic requests are not equivalent to human readers. An agent can make many requests while completing one task. Mintlify itself notes limitations in identifying some agent traffic. [Mintlify](https://www.mintlify.com/blog/state-of-ai)

But the exact percentage matters less than the direction.

Agents are now a major production audience for developer documentation.

That changes the job in a way that is easy to misunderstand.

The tempting conclusion is:

> We should write documentation for robots now.

I think that is mostly the wrong lesson.

The useful conclusion is:

> **We need to make the structure and authority humans infer from documentation explicit enough that machines can use it too.**

A human arriving at a documentation site receives enormous amounts of context almost accidentally.

They see that they are inside the *Version 6* documentation.

They notice a red “Deprecated” banner.

They understand that “Administrator Guide” probably does not apply to an ordinary user.

They recognize that an API reference is more authoritative about parameter names than a three-year-old blog post.

They see that a page lives under *Security → Authentication → Service Accounts*.

The navigation itself tells them something about meaning.

An agent retrieving a chunk of Markdown may receive none of those cues unless the system deliberately preserves them.

So the real challenge is not robot prose.

It is **machine-legible information architecture**.

A useful documentation record increasingly looks less like:

```text
Here is some Markdown.
```

and more like:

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

The paragraph still matters.

But the surrounding system now knows what kind of knowledge the paragraph represents.

That distinction is becoming foundational.

## Documentation analytics are splitting into readership analytics and agent observability

ReadMe's September 18 release is especially interesting because it includes **MCP Metrics** for all customers. Teams can inspect tool calls, top clients, error rates, and related MCP activity. The same release introduced Ask AI v2 with cited answers and tool calling. [ReadMe](https://docs.readme.com/main/changelog/ask-ai-v2)

GitHub made a strikingly similar move one day earlier. Its usage metrics API now reports activity involving skills, custom agents, MCP servers, slash commands, and plugins, including which ones are used most frequently. [GitHub Blog](https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api/)

This tells us that agent analytics are beginning to diverge from web analytics.

Traditional documentation analytics assume that knowledge consumption looks roughly like this:

```text
Person
   ↓
opens page
   ↓
reads page
   ↓
clicks another page
```

So we measure page views, session length, search terms, navigation paths, bounce rates, and perhaps feedback buttons.

Agent consumption looks different:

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

The meaningful telemetry is no longer simply:

> Which page was viewed?

It becomes:

> Which knowledge caused which action?

That gives documentation teams a fascinating new class of questions.

Suppose an MCP tool called `createApiToken` has 14,000 invocations this month and a 12% error rate.

Perhaps the tool itself is unreliable.

Perhaps its input schema is unclear.

Perhaps agents repeatedly supply the wrong parameter.

Perhaps the documentation describing prerequisites is not being retrieved.

Perhaps the tool description itself causes the model to choose it for the wrong task.

Those possibilities span software design, API design, documentation, retrieval, and agent behavior.

A documentation engineer can no longer reasonably stop at:

> The page looks correct.

The stronger question becomes:

> **What happens after this knowledge is consumed?**

That is the beginning of documentation observability.

And it suggests a new documentation-quality chain:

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

For decades we have had remarkably poor visibility below the first box.

That is changing.

## MCP servers have created an entirely new documentation surface

Redocly published a particularly instructive tool this week called `introspect-mcp`.

Its premise is wonderfully straightforward: if you ship an MCP server, that server itself has an interface consisting of tools, input schemas, prompts, arguments, and resources. Agents discover that interface dynamically, but humans evaluating or maintaining the system may have no convenient documentation describing it.

Redocly's experimental CLI command connects to the **running MCP server**, discovers what it exposes, and records those capabilities using an `x-mcp` extension in an OpenAPI description. That description can then be rendered alongside the rest of the API reference. [Redocly](https://redocly.com/blog/introspect-mcp)

There is a subtle but extremely important idea here.

The source of documentation is the **running interface**.

Not somebody's memory of the interface.

Not an architectural diagram.

Not an LLM reading source code and making an educated guess.

The actual server.

That reverses the conventional documentation workflow.

Traditionally:

```text
Developer understands system
        ↓
Developer or writer describes system
        ↓
Documentation
```

Runtime introspection gives us:

```text
System
   ↓
describes observable interface
   ↓
Structured specification
   ↓
Documentation
```

The writer's role does not disappear.

In fact, this removes exactly the part of technical writing that machines *should* be good at: tediously discovering whether a tool takes `repositoryId` or `repository_id`.

The writer can spend more time on the things introspection cannot tell us:

Why would somebody use this tool?

When should they avoid it?

What permissions are required?

What happens if it fails halfway through?

Is the operation destructive?

Is it idempotent?

What assumptions does the tool make?

How does it fit into a larger workflow?

Those are meaning questions.

And this is an important distinction for anyone wondering what technical writing looks like in an AI-heavy world.

Automation is steadily eating **fact transcription**.

That does not mean it is eating **technical explanation**.

Those are different jobs.

## Redocly's other experiment this week points toward evidence-first docs-as-code

Redocly also published a new `generate-spec` workflow that builds an initial OpenAPI description from **recorded HTTP traffic**.

The reasoning behind the feature is worth examining.

If an undocumented API already exists, there are two obvious ways to create an OpenAPI specification.

A human can document it manually.

Or an LLM can inspect the source code and infer the interface.

Redocly argues that source-code inference becomes unreliable in large systems because the model can lose context and produce plausible but subtly incorrect descriptions. Its alternative begins with observed HTTP traffic, constructs the basic API description from that evidence, and then uses AI endpoint-by-endpoint while verifying the output. [Redocly](https://redocly.com/blog/generate-openapi-from-traffic)

That architecture embodies a principle I would put in enormous letters over any AI documentation project:

> **Use AI to interpret evidence, not manufacture evidence.**

Suppose production traffic shows:

```http
POST /v1/projects

201 Created

{
  "id": "p_8472",
  "name": "Example"
}
```

That is evidence.

An LLM can help describe it.

It can infer useful names.

It can draft descriptions.

It can suggest schemas.

But the observed request and response constrain the model.

Compare that with:

```text
Read this 600,000-line repository
and tell me what the API probably does.
```

One workflow is evidence-bounded.

The other is epistemological jazz.

Sometimes magnificent. Occasionally on fire.

For technical writers studying programming, this is one of the most important AI lessons you can learn.

Do not ask:

> How can AI generate my documentation?

Ask:

> **What evidence can my system provide so AI has less freedom to be wrong?**

That immediately leads you toward better engineering:

tests,

schemas,

runtime observations,

configuration,

OpenAPI,

typed interfaces,

browser automation,

logs,

and reproducible examples.

Programming skill makes AI documentation safer because it gives you more ways to **constrain generation with reality**.

## Knowledge engineering is becoming an explicit job category

Mintlify used a particularly interesting term this week: **knowledge engineer**.

Its September 16 essay argues that organizations increasingly need people responsible not simply for publishing content, but for keeping company knowledge accurate, accessible, consistent, and usable wherever humans and agents encounter it. [Mintlify](https://www.mintlify.com/blog/knowledge-engineer)

I would treat the vendor's proposed job title cautiously. Vendors are extremely fond of discovering exciting new professions that happen to require their products.

But the underlying work is real.

We can see it emerging independently across multiple systems.

Someone has to manage:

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

That person might currently be called a technical writer, developer experience engineer, documentation engineer, knowledge manager, platform engineer, DevRel engineer, or information architect.

The title is less interesting than the convergence.

The traditional technical-writing organization often owns:

```text
Documentation output
```

The emerging knowledge organization increasingly needs somebody to own some portion of:

```text
Knowledge lifecycle
```

Those are very different scopes.

A lifecycle begins before the page exists and continues after somebody reads it.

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

That final arrow is what turns the line into a system.

And it is the piece traditional documentation platforms have largely lacked.

## React 19.3 is worth learning for reasons that have almost nothing to do with animation

React 19.3 shipped on September 9, so it remains the major current frontend change relevant to this week's briefing. It stabilizes View Transitions and Fragment Refs and adds Trusted Types support, among other changes. [React](https://react.dev/blog)

For a technical writer learning frontend programming, I would resist the temptation to turn this into a list of shiny React APIs.

The more useful lesson lies underneath them.

React is increasingly capable of representing **semantic interfaces without forcing information structure to bend around implementation details**.

Fragment Refs are a good example. They let code interact with a logical group of DOM elements without introducing a meaningless wrapper solely because the component needs a reference. [React](https://react.dev/blog/2026/09/09/react-19-3)

That matters in documentation interfaces because documentation contains semantic groups everywhere:

```text
procedure

parameter group

warning

code example

version-specific section

search result group

API operation
```

A good frontend architecture should preserve those meanings.

The HTML should not become a lasagna of meaningless `<div>` elements simply because the JavaScript wanted convenient handles.

Trusted Types points at another important lesson. Documentation platforms increasingly render content from Markdown, MDX, OpenAPI descriptions, AI output, code examples, embeds, and external integrations. Once that happens, a documentation site is not merely a website displaying prose. It is a **content-processing application**. React 19.3's Trusted Types support reflects the broader frontend concern with controlling dangerous string-to-DOM operations. [React](https://react.dev/blog/2026/09/09/react-19-3)

This is why learning frontend engineering makes a technical writer better at evaluating documentation platforms.

You begin seeing that:

> “Render some Markdown”

is not one problem.

It is a chain:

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

At every boundary, meaning can be altered, accessibility can be damaged, security assumptions can fail, and content can behave differently from what the author intended.

Understanding that machinery makes you much more dangerous in a useful way.

## Trust documentation is developing the same feedback loop

The trust side of B2B documentation supplied another useful signal this week.

Drata released its standalone agentic third-party risk management product on September 16. Its stated goal is to replace static, point-in-time vendor scoring with continuous, evidence-backed risk decisions. The workflow automates parts of vendor review while retaining evidence behind the resulting assessment. [Drata](https://drata.com/about/news/drata-debuts-agentic-third-party-risk-management-to-replace-checkbox-scoring-with-evidence-backed-defensible-vendor-risk-decisions)

Ignore the marketing adjective “agentic” for a moment.

The important word is **evidence-backed**.

Traditional compliance documentation frequently looks like this:

```text
Question

Do you encrypt data at rest?

Answer

Yes.
```

The answer may be completely correct.

But the knowledge architecture is primitive.

A stronger system asks:

```text
What control establishes that?

Who owns the control?

What implementation satisfies it?

What evidence verifies the implementation?

When was that evidence collected?

Which customer-facing claims depend on it?
```

Now the answer becomes a projection of an evidence system rather than an independently maintained sentence.

That matters tremendously for trust centers.

Consider:

> Customer data is encrypted at rest.

A sophisticated system could model:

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

If the evidence collector fails, the public sentence does not necessarily become false.

But its epistemic status has changed.

The system should know the difference between:

```text
VERIFIED

FAILED

UNKNOWN

STALE
```

This is one of the most important ideas technical writers can borrow from software engineering.

Real systems rarely contain only true and false.

They contain **known, unknown, stale, contradictory, pending, and unverified**.

Prose has always expressed those distinctions.

Programming lets us represent them explicitly.

## A lovely case study this week: let the agent accumulate documentation from failure

TomTom published a small but unusually instructive experiment recently in which it used Claude Code to extend an Android navigation SDK example application.

The interesting part was not simply that the coding agent implemented a feature.

The team manually tested the resulting application after each pass and instructed the agent to accumulate the pitfalls it encountered into a reusable skill file. Those lessons included compile and lint failures, unexpected SDK type shapes, experimental Compose APIs that compiled but failed at runtime, and edge cases in route instructions. The prompt, `CLAUDE.md`, and skill were published and pinned to the exact application commit and SDK version used in the experiment. [TomTom](https://www.tomtom.com/newsroom/product-focus/extending-the-tomtom-maps-and-navigation-sdk-android-example-app-with-claude-code)

This is a fantastic documentation pattern.

The usual process is:

```text
Developer encounters weird problem
      ↓
Developer figures it out
      ↓
Developer continues working
      ↓
Knowledge evaporates
```

TomTom's experiment instead creates:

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

That is a knowledge-acquisition loop.

But notice what makes it trustworthy.

The lesson does not arise merely because the agent “felt” that something worked.

There is an external adjudicator:

```text
compiler
lint
runtime
manual test
```

Again we arrive at the same principle.

The strongest AI knowledge systems have something outside the model capable of saying:

> No.

That is why tests are becoming so central to documentation engineering.

They provide friction against plausible nonsense.

## What I would build this week: an Agent Documentation Observatory

At this point, I would evolve the portfolio project again.

Build a tiny React application that models **agent interactions with documentation**.

You need three datasets.

Documents:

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

Retrievals:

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

Tool calls:

```js
const toolCalls = [
  {
    tool: "revokeToken",
    documentId: "token-revocation",
    outcome: "success"
  }
];
```

Now derive useful information.

Do not merely display counts.

Ask questions.

Which documents are frequently retrieved before failed tool calls?

Which deprecated documents are still being retrieved?

Which high-traffic documents have stale verification?

Which tools generate errors after a particular page is retrieved?

Which canonical documents are almost never retrieved for queries they ought to answer?

A useful UI might eventually say:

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

Now you have something genuinely interesting.

You are not building a dashboard because dashboards are what React students are sentenced to build.

You are using frontend programming to inspect a knowledge system.

That requires arrays, objects, joins between datasets, filtering, derived state, conditional rendering, components, TypeScript interfaces, and eventually API calls.

And every programming concept is attached to a real documentation problem.

That is exactly how I would learn this material.

## The career signal got much louder this week

A vendor explicitly naming “knowledge engineer” would not ordinarily convince me that a new profession exists.

But Mintlify's terminology happens to coincide with structural changes happening independently across the ecosystem. [Mintlify](https://www.mintlify.com/blog/knowledge-engineer)

ReadMe is exposing agent tool-call telemetry. [ReadMe](https://docs.readme.com/main/changelog/ask-ai-v2)

GitHub is exposing enterprise metrics for skills, agents, MCP servers, plugins, and commands. [GitHub Blog](https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api/)

Redocly is introspecting live MCP interfaces and generating specifications from observed API behavior. [Redocly](https://redocly.com/blog/introspect-mcp)

Drata is tying trust decisions more closely to continuously collected evidence. [Drata](https://drata.com/about/news/drata-debuts-agentic-third-party-risk-management-to-replace-checkbox-scoring-with-evidence-backed-defensible-vendor-risk-decisions)

React continues strengthening the frontend machinery through which increasingly dynamic knowledge systems are rendered safely. [React](https://react.dev/blog/2026/09/09/react-19-3)

These are different markets responding to the same underlying problem.

Once software agents become serious consumers and users of organizational knowledge, companies need infrastructure for maintaining the **reliability of knowledge under use**.

That phrase is worth unpacking.

Not merely accuracy when published.

Reliability **under use**.

Can it be found?

Is it current?

Is it authoritative?

Is the reader authorized?

Does the instruction work?

Did the resulting action succeed?

If it failed, can we learn why?

Can that failure improve the knowledge system?

That creates a closed loop:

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

That loop is the thing I would put a fluorescent circle around this week. 🧭

The technical writer's traditional superpower was making complicated systems legible.

Programming adds the ability to make some of that legibility **structural**.

React lets you turn state into explanation. TypeScript lets you define what valid knowledge objects look like. APIs let you connect documentation to source systems. Testing lets you challenge claims. Git lets you reason about change. Telemetry lets you observe what happens after knowledge leaves the page.

Put those together and the career path becomes much more interesting than “writer who can code.”

You are learning how to engineer the feedback mechanisms that keep an organization's explanation of its software tethered to the software itself.

That is a serious systems problem.

And, wonderfully, it is still fundamentally a communication problem.
