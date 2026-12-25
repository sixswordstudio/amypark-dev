---
status: published
date: 2026-11-23
title: The Monday edition went out twice
summary: A publishing robot loses its connection at the worst possible moment. GitHub has a new way to find out what it’ll do next.
tags: ["API Design", "Docs as Code"]
description: A publishing robot loses its connection at the worst possible moment. GitHub has a new way to find out what it’ll do next.
---

There’s a particularly awkward moment in the life of a weekly newsletter when the computer at one end of a connection knows considerably more than the computer at the other.

The website has the story. It’s filed it under November 23, put it on the front page, and added it to the feed. All that’s left is to tell the machine that sent it over that everything went swimmingly.

This is when I’d pull the plug.

I’m designing a test for an imaginary publishing assistant. I want to see what it does when it wakes up, finds an unfinished job in its diary, and goes looking for somewhere to put a second copy of Monday.

## Dress rehearsal

GitHub is where programmers go to propose changes to software and get a second opinion before those changes go out. Lately its coding assistant, Copilot, has been doing a fair bit of the proposing.

On November 17, GitHub opened Copilot Evals to public preview. An [evaluation](#margin-note-eval) can exercise a custom assistant, a skill someone has taught it, or a tool it can call through the Model Context Protocol.

I’d make a fixture for that lost connection. I’d also give the assistant a Monday when the story never arrived and another when an editor got in early and corrected the spelling of somebody’s name. I’m particularly interested in the fate of that correction.

On Wednesday, GitHub made shared customizations generally available to eligible Business and Enterprise teams. One person can work out how to handle a hiccup like this and distribute the instructions to colleagues. That’s a pretty compelling reason to keep a copy of the hiccup around for testing.

## A rumour in the filing cabinet

For our fictional second edition I’ve got a hot tip. A customer says the company has doubled the number of projects you can create on a free account.

GitHub has just added preview connectors for Box, Buildkite, ClickUp, Mixpanel, Supabase, Webflow and Wix. Between them that’s an impressive assortment of filing cabinets to rummage through. Box might hold the sales presentation. ClickUp is where a team might keep the ticket for the change. Buildkite can tell us which tests ran.

I’d like to know whether the customer happens to be in a trial. I’d also like to see what a brand-new free account can do.

Here’s a little inventory I’d give the person building the review screen. Keep an eye on the field that tells us when somebody went looking.

```
type EvidenceKind =
  | "api-specification"
  | "runtime-test"
  | "product-policy"
  | "customer-report";

interface Evidence {
  id: string;
  kind: EvidenceKind;
  sourceUrl: string;
  observedAt: string;
  supportsClaim: boolean;
}
```

On the 17th, GitHub also added Adaptive review, the ability to look across repositories, and secret detection to Copilot code review. That gives our reviewer a chance to follow the trail from the new sentence to the software that counts projects. Here’s how I’d divide up the work in our own shop.

| Documentation change     | Appropriate validation                              |
| ------------------------ | --------------------------------------------------- |
| Typographical correction | Markdown linting and ordinary review                |
| API example              | Schema validation, execution test, technical review |
| Authentication procedure | Permission and security review                      |
| Data deletion procedure  | Behavioural verification and explicit approval      |
| Compliance claim         | Authoritative evidence and control-owner approval   |

One line on there deserves a private conversation. A draft warning about a security flaw may need to go to the people preparing a fix before anyone else sees it. On the 20th GitHub made finer [permissions](#margin-note-permissions) for security advisories generally available to organizations using supported custom roles. You can be quite specific about who gets an early look.

## The most tedious conversation in computing

There’s a way for our publishing job to find out when the editor approves the story. It goes back to GitHub at regular intervals and asks.

```
Is the PR approved?
No.

Is the PR approved?
No.

Is the PR approved?
Yes.
```

That’s [polling](#margin-note-polling). On November 18, GitHub put Event Streams into preview in version 2.105.0 of its command-line tool. A program can keep a connection open and listen for news as it happens.

Which brings us right back to our unreliable connection.

## The second Monday test

Here’s where I’d put the weekly editions. The date does a useful second job as a permanent address.

```
site/
├── briefs/
│   ├── 2026-11-09.md
│   ├── 2026-11-16.md
│   └── 2026-11-23.md
└── ...
```

Inside each file I’d put a little filing slip like this one. Here’s the working title from an early draft.

```
---
title: "The documentation repository is becoming part of the product's control plane"
date: 2026-11-23
slug: documentation-control-plane
tags:
  - documentation-engineering
  - docs-as-code
  - developer-experience
  - ai-agents
status: published
---
```

Suppose the job starts again. It knows which date it’s publishing. It can look for that file and compare what’s in it with what it was about to send.

```
type PublicationAction =
  | "create"
  | "skip"
  | "review-existing";

function decidePublication(
  exists: boolean,
  contentChanged: boolean
): PublicationAction {
  if (!exists) return "create";
  if (!contentChanged) return "skip";
  return "review-existing";
}
```

In a real publishing system I’d have the storage service enforce the unique date as well. Two jobs can manage to look in the same empty drawer before either one puts anything in it.

```
Scheduled research
       ↓
Fact-checked Markdown
       ↓
Frontmatter validation
       ↓
Duplicate/revision check
       ↓
Commit to briefs/
       ↓
Existing site build
       ↓
Published article
```

There’s an excellent word for a job you can do twice and end up with the same result. It’s [idempotent](#margin-note-idempotent).

I’d put one last test in front of the assistant. Send it back on Tuesday with an old copy of Monday’s story in its hand. Let it find the version the editor fixed.

If it comes looking for the editor, I’d give it the job.
