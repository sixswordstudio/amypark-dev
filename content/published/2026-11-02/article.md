---
status: published
date: 2026-11-02
title: Who gets the robot when you quit?
summary: GitHub has given teams a way to share custody of their automated colleagues. I have a few questions about the handover.
tags: ["AI Agents", "Verification"]
description: GitHub has given teams a way to share custody of their automated colleagues. I have a few questions about the handover.
---

The departure of a well-organized employee can take months to detect.

The first Monday goes beautifully. The weekly report arrives at eight. The website rebuilds. A helpful little program goes through the customer feedback, puts the complaints in order and delivers them to the right teams.

On the second Monday somebody in IT gets around to closing the employee’s account.

I’d like to know how many of those jobs we’ll be doing by hand on Tuesday.

## A name on the rota

GitHub runs a service called Actions where programmers can leave a list of chores for a computer to do when something happens to a project. A writer saves a change and off it goes to check the spelling, try the links, and build a copy of the site for the editor.

```
Markdown changed
      ↓
Build documentation
      ↓
Validate links and examples
      ↓
Deploy
```

On October 28, GitHub made [Agentic Workflows](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available/) generally available. Now the writer can describe an assignment in a [Markdown](#margin-note-markdown) file. GitHub turns it into instructions the service can run. I’m interested in a job that gets underway when someone edits the product and forgets all about the manual.

```
Product change detected
      ↓
Agent investigates documentation impact
      ↓
Agent proposes a Markdown change
      ↓
Deterministic validation
      ↓
Human reviews proposed change
      ↓
Approved change is merged
      ↓
Documentation deployed
```

That same Wednesday the company expanded the arrangements for sharing custody of Copilot Automations. A team can take responsibility for a job, give it more ways to get started, and connect it to outside tools. A particularly enterprising automation can even look at how its suggestions went over with the staff and propose an amendment to its own instructions. Somebody has to approve the amendment.

I’d like to see the proposal from a machine that spends all week helpfully correcting a deliberate misspelling in an example.

I’d also keep the receipt for the software doing the work. GitHub’s new [lockfile](#margin-note-lockfile) support for Actions lets a team use `gh actions-lock` to record the versions of the jobs it relies on in `.github/workflows/actions.lock`.

## What the new hire remembers

With [GitHub intelligence](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/), Copilot can look across projects and carry knowledge from one job to the next. There’s an optional process called dreaming that sorts through those memories.

Suppose our departing colleague once told the assistant to leave a broken link alone until the new site opened. I’d like that instruction to have a fairly short life expectancy. Here’s the order I’d go digging in when the link turns up on the list again.

```
Current authoritative specification
                ↓
Approved repository instructions
                ↓
Versioned technical decisions
                ↓
Retrieved supporting evidence
                ↓
Agent memory and inferred conventions
```

GitHub also began trying out attachments called issue artifacts. They give an investigation a home for the research, the proposed fix, and even a little HTML visualization. I’d attach the conversation that got the link its reprieve in the first place.

## Which door did you come in?

Redocly makes portals where software companies explain how to connect to their products. On October 27 it fixed a problem that could leave some Realm Plus projects running with an old configuration or none at all.

Three days later it fixed a particularly awkward route into an organization. Start at the portal and you could be offered a way to sign in that the organization had ruled out.

I’d want to take this drawing on a walk through the site. I’d begin at the public entrance and try the trip again from a bookmark halfway inside.

```
Versioned configuration
          ↓
Build and deployment
          ↓
Portal access rules
          ↓
Search and AI retrieval
          ↓
Authorized consumer
```

There’s a new way to follow the assistant around too. Version 1.1.0 of Redocly’s AI assistant component hands back a list of the tools it used when a search finishes. A developer can collect that list in a [callback](#margin-note-callback) called onAISearchComplete.

And the two jobs that collect feedback and discover material can now keep different schedules. I’d have one get in before the writers and the other wait for the afternoon build.

## Four dates for one fact

Drata helps companies organize the records they need for security reviews. On October 28 it added a date field to its enterprise governance software. An editor can decide who sees it and whether anybody’s allowed to leave it blank.

I’d be tempted to ask for a few more.

```
date: 2026-10-28
```

Was that the day somebody collected the record? The day a reviewer read it? The day the new rule took effect? Here’s how much space I’d give the answer.

```
interface ControlEvidence {
  controlId: string;

  observedAt: string;
  verifiedAt?: string;
  effectiveFrom?: string;
  expiresAt?: string;

  verificationStatus:
    | "verified"
    | "stale"
    | "unknown";
}
```

GitHub’s [Replica](https://github.blog/changelog/2026-10-28-introducing-replica-an-open-source-ai-prototyping-tool/) lets a designer try an idea with the company’s existing interface components. I’d borrow a familiar badge, put the status in words, and take a trip through the page with the keyboard and a screen reader. Redocly’s accessibility fixes this week are a good excuse to make the trip.

```
type EvidenceStatus =
  | "verified"
  | "stale"
  | "unknown";

function EvidenceBadge({
  status
}: {
  status: EvidenceStatus;
}) {
  return (
    <span aria-label={`Evidence status: ${status}`}>
      {status}
    </span>
  );
}
```

## One last job before you go

Here’s the handover I’d like to get from our helpful colleague. Every proposed correction gets a copy of the old edition’s address, the new one, the reason for the edit, and the records somebody consulted.

```
interface DocumentationProposal {
  id: string;
  documentId: string;

  baseRevision: string;
  proposedRevision: string;

  reason: string;
  evidenceUrls: string[];

  checks: {
    links: "passed" | "failed" | "pending";
    examples: "passed" | "failed" | "pending";
  };

  reviewStatus:
    | "draft"
    | "under-review"
    | "approved"
    | "rejected";
}
```

Then give the incoming editor a little switchboard.

```
function canPublish(
  proposal: DocumentationProposal
): boolean {
  return (
    proposal.checks.links === "passed" &&
    proposal.checks.examples === "passed" &&
    proposal.reviewStatus === "approved"
  );
}
```

Run a proposed fix through it with a working link, a passing example, an approval and an empty list of evidence. See what gets through. GitHub’s new preview of code scanning for AI applications gives us another place to look for mistakes in the machinery itself.

```
AUTHORITATIVE KNOWLEDGE
          ↓
CHANGE OR EVENT
          ↓
AUTOMATED INVESTIGATION
          ↓
PROPOSED ACTION + EVIDENCE
          ↓
VALIDATION + POLICY CHECKS
          ↓
HUMAN OR AUTHORIZED APPROVAL
          ↓
PUBLISHED CHANGE
          ↓
OUTCOME OBSERVATION
          ↓
WORKFLOW IMPROVEMENT
```

On the Monday after the account closes, I’d be delighted to find the weekly report in my inbox at eight.

At eight fifteen I’d like to be able to turn it off.
