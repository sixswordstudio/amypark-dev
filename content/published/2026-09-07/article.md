---
status: published
date: 2026-09-07
title: The pass that gave out a month early
summary: Three witnesses have come forward with information about an access token. Two of them have been comparing notes.
tags: ["Governance", "Retrieval", "Security"]
description: Three witnesses have come forward with information about an access token. Two of them have been comparing notes.
---

On day 61 the night shift loses access to the payroll system.

I’m making up an incident to try out a little detective work. Our payroll program signs in with a token, the software equivalent of a staff pass. The manual gives it 90 days. The person who designed the system put 90 days in the specification. The computer running the place has other ideas.

Here are the three witnesses.

```js
const specification = {
  tokenExpiryDays: 90
};

const runtimeConfig = {
  tokenExpiryDays: 60
};

const documentation = {
  tokenExpiryDays: 90
};
```

I want to see how quickly we can get a second opinion that’s actually independent of the first.

## The library card

[GitHub](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/) is home to a great deal of software and an even larger collection of instructions for looking after it. Its assistant Copilot can go through a project looking for clues. On [September 3](https://github.blog/changelog/2026-09-04-github-copilot-weekly-releases-august-31/) GitHub extended its [content exclusions](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/) to the Copilot app and command line. That gives the people running a project some say over which material [these editions can consult](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/).

Here’s a tempting plan for a very large library.

```text
Company knowledge
      ↓
Index everything
      ↓
Retrieve relevant chunks
      ↓
Give them to the model
```

You can imagine putting up a sign at the exit.

```text
"Do not reveal confidential information."
```

I’d check the library card on the way in.

```text
Identity
   ↓
Policy
   ↓
Permitted corpus
   ↓
Retrieval
   ↓
Model
   ↓
Answer or action
```

Take this stamp inside a payroll guide.

```yaml
visibility: internal
```

I’m an employee. I’m still a little doubtful about my qualifications to give the payroll program instructions. Here’s a more discriminating stamp I’d try.

```yaml
audience:
  - identity-engineering

retrieval:
  customerAssistant: false
  employeeAssistant: true
  codingAgent: true

agentUse:
  summarize: true
  modifyFromInstructions: false
```

With the necessary [permissions](#margin-note-permission) in hand, the assistant goes looking for a manual. It finds these two.

```text
docs/current/api-authentication.md
```

```text
docs/archive/api-authentication-v2.md
```

The archivist has a good reason to keep both. A line of [metadata](#margin-note-metadata) could save us quite a long night.

```yaml
status: canonical
productVersion: 6.2
supersedes:
  - DOC-AUTH-V5
owner: identity-platform
lastVerified: 2026-08-28
sourceOfTruth:
  - api/openapi.yaml
  - src/auth/policy.ts
```

## May we ask who’s asking?

GitHub’s [weekly releases](https://github.blog/changelog/2026-09-04-github-copilot-weekly-releases-august-31/) brought new models to Copilot. The company also [gave notice](https://github.blog/changelog/2026-09-03-upcoming-deprecation-of-selected-github-copilot-models/) that some [older choices are leaving](https://github.blog/changelog/2026-09-03-upcoming-deprecation-of-selected-github-copilot-models/). A company that’s picky about where payroll information goes has a surprisingly lively job keeping its approved list up to date.

I’d be going back to the people who signed these two permission slips.

```text
"GitHub Copilot is approved."
```

```text
"Claude is approved."
```

Here’s the detail I’d want to get down to for a model such as [Anthropic’s Claude Fable 5.1](https://github.blog/changelog/2026-09-01-claude-fable-5-1-generally-available-in-github-copilot/). This is a fictional company’s proposed policy.

```yaml
provider: Anthropic
model: Claude Fable 5.1

allowedTeams:
  - application-engineering

dataPolicy:
  retention: prohibited-unless-exempt
  trainingUse: false

approvedUse:
  sourceCodeAnalysis: true
  customerData: false

effectiveDate: 2026-09-01
owner: AI-governance
```

[The people running Copilot](https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/) now have more choice over the model a company starts with. The answer to “Which one did we use last night?” might begin life looking like this.

```text
Copilot model = X
```

Then take a few detours through [the settings](https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/).

```text
Enterprise default
        ↓
Team override
        ↓
User context
        ↓
Actual model
```

```text
Global product defaults
        ↓
Plan configuration
        ↓
Organization settings
        ↓
Role permissions
        ↓
Individual preferences
```

Give this visitor a go at finding the right instructions.

```js
{
  plan: "enterprise",
  role: "administrator",
  aiFeaturesEnabled: true,
  managedSettings: true
}
```

Which of these two desks would you send them to first?

```text
Enterprise administrators
```

```text
Team administrators
```

## Two signatures in the same handwriting

On [September 1](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/) GitHub started trying out a way for [Copilot to approve a proposed edit](https://github.blog/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/). Here’s the journey a correction once took across the room.

```text
Writer
   ↓
Pull request
   ↓
Reviewer
   ↓
Merge
```

Here’s an arrangement I’d want to ask [the review team](https://github.blog/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/) about.

```text
Agent
   ↓
changes documentation

Agent
   ↓
reviews change

Agent
   ↓
addresses findings

Agent
   ↓
approves PR

Automation
   ↓
publishes
```

Say two assistants have both read the same old specification. Both will be perfectly capable of agreeing about this number.

```text
Maximum workspace members: 500
```

I’d have one of them go and try the limit on a test account. Here are the two paths I’d like to see come together.

```text
Specification
      │
      ├──────────┐
      ↓          ↓
Documentation  Runtime test
      │          │
      └────┬─────┘
           ↓
       Verification
```

There’s a similar return journey I’d like our manual to make after publication.

```text
Docs
 ↓
Website
```

```text
                Product spec
                     │
                     ↓
Code ───────────→ CLAIM ←────────── Configuration
                     ↑
                     │
Runtime ─────────────┼──────────── Documentation
                     │
                     ↑
                  Evidence
```

## The waiting room

[Redocly](https://redocly.com/docs/realm/changelog) makes the help sites where developers ask questions about software. On September 4 it fixed a problem that could leave a reader waiting several minutes for an AI answer before the whole thing timed out. Here’s the sort of contrast I’d try when testing a fix like that.

```text
50 pages
```

```text
18 products
7 API versions
14,000 pages
hundreds of repositories
private customer documentation
release branches
generated references
translations
security content
archived material
```

While I’m waiting I’d give the manual a little date display. [React](https://react.dev/blog) lets you work out what to draw from the information on hand.

```text
props
state
derived state
composition
conditional rendering
data flow
```

This is the entry on file.

```js
const document = {
  status: "published",
  version: "5.2",
  lastVerified: "2026-04-01",
  owner: "payments"
};
```

Someone could come in and do this.

```js
document.isStale = true;
```

Or [the page could work it out](https://react.dev/blog) from the date every time we open it.

```js
const isStale =
  daysSince(document.lastVerified) >
  freshnessPolicy.maxAge;
```

```text
verification date
+
current time
+
organizational freshness policy
```

That would be especially helpful for the people following up on [Article 50 of the EU AI Act](https://github.blog/changelog/2026-09-04-github-copilot-weekly-releases-august-31/). When a disclosure is required, I’d want to follow the review all the way to the screen where a customer encounters the AI feature.

```text
Legal reviewed paragraph.
```

```text
Requirement
    ↓
Product capability
    ↓
Implementation
    ↓
Test
    ↓
Evidence
    ↓
Public claim
```

## Day 61

I’d give our night shift a small program that compares the three records at the top of this story. Here’s the report I’d want taped to the office door in the morning.

```text
TOKEN EXPIRY

Specification       90 days
Documentation       90 days
Runtime              60 days

⚠ CONTRADICTION DETECTED

Specification and documentation agree.
Runtime configuration differs.
Human investigation required.
```

Here are two entirely reasonable theories about the case.

```text
the documentation is stale
```

```text
production is misconfigured.
```

Keep the location of the setting alongside the number, then give the investigator somewhere to put the answer.

```js
{
  value: 60,
  source: "config/auth.yaml",
  observedAt: "2026-09-06",
  owner: "identity-platform"
}
```

```js
{
  contradictionId: "CONFLICT-004",
  resolution: "runtime defect",
  canonicalValue: 90,
  resolvedBy: "identity-platform",
  resolvedAt: "2026-09-07"
}
```

```text
schemas
retrieval
permissions
provenance
testing
source hierarchy
automation
frontend state
AI instructions
agent capabilities
runtime evidence
compliance traceability
```

I’d take one more look at the time on that first failed payroll request. Our program spotted a difference in three files. We still have to find out whether the machine that turned us away last night was running any of them.
