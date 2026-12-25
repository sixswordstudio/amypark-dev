---
status: published
date: 2026-07-20
title: The manual gets a driving test
summary: GitHub’s assistant can sit down at a browser and try the directions. I’d like it to start with a rather small button.
tags: ["API Design", "Docs as Code"]
description: GitHub’s assistant can sit down at a browser and try the directions. I’d like it to start with a rather small button.
---

There’s a moment in the life of a technical writer when the software you’ve been describing gets a new coat of paint and a very nice button called “New project” becomes a little plus sign.

Somewhere on the company website is a screenshot you spent 40 minutes getting exactly right.

I’ve been thinking about letting the computer be the one to break the news.

## A learner’s permit

GitHub’s Copilot is a coding assistant that usually spends a fair bit of time looking at the machinery behind the page. On July 1 [GitHub gave it browser tools](https://github.blog/changelog/2026-07-01-browser-tools-for-github-copilot-in-vs-code-are-generally-available/) in Visual Studio Code, a popular editor for programmers. It can drive an application, type into a form, listen for errors, and bring back a snapshot of where it ended up.

On a test copy of our imaginary product I’d give it the following assignment.

```yaml
procedure: Create a project
documentation: docs/projects/create-project.md
steps:
  - open: /projects
  - clickText: New project
  - fill:
      field: Project name
      value: Documentation QA
  - clickText: Create
expected:
  urlContains: /projects/
  visibleText: Documentation QA
```

There’s a small matter of interpretation at the second stop. Does the plus sign still have the name “New project” in the information the browser gives a [screen reader](#margin-note-screen)? Did our test look for those words on the face of the button? If the assistant guessed what the plus sign meant and got through on the first try, I’d still like to see the screenshot.

## Which edition is in the glovebox?

On July 17 [Google](https://developers.google.com/knowledge/release-notes?hl=en) made AnswerQuery generally available. It gives programs a way to send questions straight to the library of manuals Google keeps for developers. The service can draw its answer from those manuals and point back to the reading. There’s also a [server for assistants](https://developers.google.com/knowledge/release-notes?hl=en) that speak the Model Context Protocol.

Follow a question through a library like that.

```text
Canonical source content
        ↓
Normalized document records
        ↓
Searchable chunks
        ↓
Grounded answer endpoint
        ↓
IDE, chatbot, portal, support tool, or agent
```

On the way in I’d slip a bookmark like this one into the guide to a payments service. There’s nothing like getting all the way to the last step before discovering you need the administrator.

```json
{
  "title": "Configure webhook retries",
  "product": "Payments API",
  "version": "4.2",
  "audience": ["backend-developer"],
  "permissionsRequired": ["integration-admin"],
  "owner": "payments-platform",
  "lastVerified": "2026-07-14",
  "sourceOfTruth": "services/webhooks/retry-policy.ts"
}
```

[Next.js](https://nextjs.org/blog) is a framework that helps web developers assemble a site. Version 16.3 makes a rather good travel companion. It brings along a copy of the instructions that matches the software you installed and gives coding assistants directions to it in AGENTS.md. It also has tools for peeking at the working page and the React pieces inside it.

That gives the assistant a couple of different places to look when it finds a discrepancy between the plan and the paintwork.

```text
Repository documentation answers:
“What should this project do?”

Runtime tooling answers:
“What is this project doing right now?”
```

```text
Normative documentation
Defines intended behavior.

Source code and schemas
Define implemented structures and interfaces.

Runtime telemetry
Shows observed behavior.

Tickets and conversations
Provide evidence of problems, not canonical truth.

Generated summaries
Provide convenience, not authority.
```

Here’s a little note I’d leave in the project for the next traveller.

```md
# Agent instructions

## Authoritative sources

- Product behaviour: `src/`
- API contract: `openapi.yaml`
- User documentation: `docs/`
- Design decisions: `docs/adr/`

## Documentation rules

- Do not invent API parameters.
- Run code examples before editing their documented output.
- Preserve beginner explanations unless behaviour changed.
- Flag undocumented behaviour rather than silently documenting it as intentional.

## Required checks

- `npm test`
- `npm run docs:lint`
- `npm run docs:build`
```

## Where did we agree to put the button?

If you’ve ever gone back through a month of group chat looking for the moment everybody agreed on a decision, the following archaeological dig may look familiar.

```text
Conversation
    ↓
Ticket
    ↓
Implementation
    ↓
Memory loss
    ↓
Writer reconstructs intent
```

[Google’s Conductor](https://developers.googleblog.com/search/?query=MCP) started as an extension for Gemini, the company’s AI assistant. On July 16 Google announced a portable plugin that lets people bring the same working habits to other assistants. Decisions get a home in a handful of text files that can travel with the code.

```text
Intent
    ↓
Versioned specification
    ↓
Implementation plan
    ↓
Code changes
    ↓
Validation against specification
    ↓
User-facing documentation
```

Imagine the visitor to our project directory has spent some time getting all the filters the way they like them. Here’s the agreement I’d want in the file called spec.md before anybody offered to remember their choices.

```md
# Feature: Saved documentation filters

## User problem

Users repeatedly select the same product version and audience filters.

## Required behaviour

- Save filters per signed-in user.
- Restore them on the next visit.
- Allow users to reset them.
- Do not apply saved filters to shared links.

## Non-goals

- Team-wide filter presets
- Anonymous-user persistence
- Cross-product preferences

## Acceptance examples

Given a signed-in user with version 4 selected,
when they return to the portal,
then version 4 remains selected.
```

[Spotify](https://backstage.spotify.com/release-notes/) uses a portal called Backstage to help engineers find their way around the company’s services. Soundcheck, a tool for inspecting what’s in that directory, can now export a selection, go looking for patterns through GitHub Code Search, and put a speed limit on collection. I’d use it to go hunting for other teams who’ve made a similar promise.

```yaml
rule: service-documentation-baseline
required:
  - README.md
  - catalog-info.yaml
  - docs/overview.md
  - docs/runbook.md
checks:
  ownerDeclared: true
  lifecycleDeclared: true
  supportContactDeclared: true
```

## The trip through the export menu

There’s a reason I’d take this experiment beyond buttons. In July the [European Commission](https://digital-strategy.ec.europa.eu/en/library/commission-opinion-assessment-code-practice-transparency-ai-generated-content) published its opinion on the code of practice for transparency around AI-generated material. With relevant Article 50 duties due to apply on August 2, I’d be interested in taking a picture through a fictional image editor.

```text
Regulatory obligation
        ↓
Internal policy
        ↓
Product requirement
        ↓
UI or metadata implementation
        ↓
Test procedure
        ↓
Customer-facing explanation
        ↓
Audit evidence
```

Somebody has to follow the picture out of the editor and inspect what turns up in the saved file. Here’s my packing list for that journey.

```yaml
controlId: AI-TRANSPARENCY-02
requirement: Identify AI-generated images
productSurface: marketing-image-generator
implementation:
  visibleLabel: true
  machineReadableMarker: true
  exportPreservation: true
verification:
  automatedTest: tests/provenance/export-marker.test.ts
  manualReview: quarterly
owner: responsible-ai-team
customerDocumentation: docs/trust/ai-generated-content.md
```

## A passenger manifest

If you’re building the manual in [Next.js](https://nextjs.org/blog), most of the explanation can sit quite happily on the page while a few small pieces take care of the moving parts. Here’s how I’d divide up the baggage.

```text
Markdown or MDX
Carries durable explanatory content.

Structured data
Carries reusable facts and metadata.

React components
Render interaction and derived views.
```

For one of those pieces I’d try a little traffic report on the pages themselves. Consider the difference a report date can make to the following pair of signs.

```jsx
function ComplianceBadge() {
  return <span>SOC 2 compliant</span>;
}
```

```jsx
function ComplianceBadge({ status, reportDate }) {
  return (
    <span>
      {status} · report dated {reportDate}
    </span>
  );
}
```

Give each page an owner, an edition and a record of the last time somebody tried the directions. Then let this bit of JavaScript pick out the ones that are due for another drive.

```js
function getDocumentHealth(document, today) {
  if (!document.owner) {
    return "unowned";
  }

  if (document.status === "deprecated") {
    return "deprecated";
  }

  const verifiedDate = new Date(document.lastVerified);
  const ageInDays =
    (today.getTime() - verifiedDate.getTime()) /
    (1000 * 60 * 60 * 24);

  if (ageInDays > 90) {
    return "stale";
  }

  return "verified";
}
```

One last check before we hand the keys over to an assistant. Look at the [conditions joined by double ampersands](#margin-note-and).

```js
function canAgentUse(document) {
  return (
    document.agentVisibility === "approved" &&
    document.status === "published" &&
    Boolean(document.owner)
  );
}
```

I’d give it a tour of the site on Tuesday, change the button on Wednesday, and send it round again on Thursday.

My favourite outcome would be a photograph of the plus sign attached to a proposed correction that begins “Look for New project.”

Now I’ve got two good questions for the designer.
