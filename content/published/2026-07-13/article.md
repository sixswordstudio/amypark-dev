---
status: published
date: 2026-07-13
title: The first album on page zero
summary: An innocent line in a photo gallery makes a surprisingly good audition for an AI technical writer.
tags: ["AI Agents", "Developer Portals"]
description: An innocent line in a photo gallery makes a surprisingly good audition for an AI technical writer.
---

Quick question. There are 30 records in a crate. You’ve been asked to put the first ten on display. Somebody’s built you a little website to show off the covers. You open the program, give it the number 1 for the page and 10 for the number of records you want to see.

Which album gets pride of place?

```js
function getVisibleAlbums(albums, page, pageSize) {
  const start = page * pageSize;
  const end = start + pageSize;

  return albums.slice(start, end);
}
```

Eleven.

I’m very interested in the sentence an AI assistant might write about this piece of [JavaScript](#margin-note-javascript). Something along the lines of “Returns the albums displayed on the selected page” would sail through a remarkable number of editorial checks. I can picture the period sitting very neatly at the end.

We’re going to miss ten extremely good records.

## The crate

Take a trip along the first line inside that function. Multiply the page by the size of the display and you know how many albums to walk past. To begin at the beginning, we have to ask for [page zero](#margin-note-zero).

That’s an appealingly small example of a problem a group of [researchers](https://arxiv.org/abs/2606.22247) calls documentation-to-code equivalence. How much of the behaviour of a program could somebody reconstruct from the explanation alone? In their experiments, writing with that question in mind helped a language model predict what functions would do.

There’s a fair amount of new writing to check. The authors of [a study of 1,997 proposed edits to documentation](https://arxiv.org/abs/2601.20171) found plenty of contributions from AI agents getting through with little subsequent human revision. I’d love to know how often a reviewer tried the example with a crate of their own.

Here’s the trip I’d send our little gallery on before it opens.

```text
Source code
   ↓
Generated API schema
   ↓
Documentation examples
   ↓
Automated build
   ↓
Example execution
   ↓
Output comparison
   ↓
Preview deployment
```

Give it 21 records. I’m especially interested in seeing who gets the last shelf all to themselves.

## The visitor in a hurry

Another [group of researchers](https://arxiv.org/abs/2604.02544) looked at nine coding agents and six AI services. A journey that might take a human reader through several pages could be over in one or two requests for a machine.

Think of the opportunities we’ve had to mention page zero on the way into the gallery. It’s in the tour, the introduction to the collection and a little pop-up the first time you visit. Our electronic visitor has gone straight to the one entry for getVisibleAlbums.

I’d put enough information on each entry to get a stranger started. Here’s what I’d pack with a procedure for creating an API token, the pass a program needs to get into a service.

```md
---
title: Create an API token
product: Developer Platform
version: 3.x
audience:
  - application-developer
prerequisites:
  - administrator-access
  - verified-email
last_verified_against: 3.8.2
source_of_truth:
  - src/auth/token-service.ts
---

This procedure creates a user-scoped API token.

It does not create service-account credentials.
```

That little bit of writing above the article is called [front matter](#margin-note-front). I’d give five pages a set of these and deal them out in a random order to see who can find their way in.

## A record of a different kind

There’s a second-hand market for facts about software. A salesperson wants to know whether the company records what its administrators do. An auditor would like to know the same thing. A customer may have a very particular afternoon in mind.

For that lot I’d like to be able to walk the sentence back to the machine that keeps the diary.

```text
Requirement
   ↓
Control
   ↓
Implementation
   ↓
Evidence
   ↓
Owner
   ↓
Review date
```

[One research project](https://arxiv.org/abs/2604.13767) uses OSCAL, a format developed at the US National Institute of Standards and Technology, to put security records in a form other programs can read. Here’s the sort of entry I’d want for our administrators.

```yaml
control_id: LOG-004
title: Administrative action logging
frameworks:
  - SOC2-CC7.2
  - ISO27001-A.8.15
product_scope:
  - admin-console
implementation:
  component: audit-log-service
  repository_path: services/audit-log
evidence:
  - log-retention-report
  - quarterly-access-review
owner: security-engineering
review_frequency: quarterly
```

Another [team](https://arxiv.org/abs/2604.04749) proposes looking for AI systems through the traces they leave while they’re running and testing their safeguards along the way. On July 9 [Reuters](https://www.reuters.com/legal/litigation/un-digital-tech-agency-launches-initiative-improve-trust-ai-agents-2026-07-09/) covered an initiative by the International Telecommunication Union, the UN agency that helps countries agree on how communication systems work together. Among its questions is how to identify an AI agent and find out who authorized it.

That’s a question I’d be keen to put to our gallery visitor if it ever decides to take a record home.

## An audition at the counter

A developer portal can put the service, the manual and the evidence behind it within reach of the same counter. I’d leave these instructions there for anyone building the display.

```text
Content does not own policy.
Components do not invent status.
Metadata describes state.
Services determine derived truth.
Views render it.
```

React is a handy library for making the parts that respond when a visitor does something. Give the gallery a working page selector and we can try the journey ourselves.

```text
Idle
  ↓ submit
Loading
  ↓ response
Success

Loading
  ↓ failure
Error
```

I’d leave the liner notes in ordinary text. I’d save some of the programming budget for the people who’ve got to check the next batch of contributions. [The Financial Times](https://www.ft.com/content/cec8df9e-b43b-4cd1-8feb-c07e804e8d33) has a good account of what happens when the supply of plausible-looking patches outruns the number of volunteers willing to spend an evening testing them.

Here’s the assignment I’d give an assistant preparing the next edition of the release notes.

```text
Authoritative inputs
Allowed inference
Required validation
Human owner
Failure condition
```

```yaml
task: Draft release notes
authoritative_inputs:
  - merged pull requests
  - issue tracker
  - migration tests
allowed_inference:
  - group related changes
  - simplify technical wording
not_allowed:
  - claim performance improvements without benchmark evidence
  - infer breaking changes from filenames
required_validation:
  - engineering owner approval
  - link check
  - version check
```

And here’s a function I’d like to finish before the first batch arrives. Give it an ownerless article, an old one and one written for the wrong edition of the software. Let the editor see why each one got pulled out of the pile.

```js
function getDocumentHealth(document, currentDate) {
  // Determine health from ownership,
  // verification date, status, and version.
}
```

Back at the record shop, I’ve made a small amendment to the sign.

“Ask for page zero to hear the first ten albums.”

I’d be tempted to stick the name of the first record underneath. It gives the person at the counter a fighting chance of spotting a mistake before the music starts.
