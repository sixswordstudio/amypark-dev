---
status: published
date: 2026-11-09
title: The computer remembers how we used to do it
summary: A coding assistant with a good memory is about to meet the oldest page on the company intranet.
tags: ["AI Agents", "Governance", "Security"]
description: A coding assistant with a good memory is about to meet the oldest page on the company intranet.
---

Somewhere in the archives of our imaginary software company is a very good answer to the question “How do I get into the building after six?”

Take the south entrance. Use the silver intercom. Ask for Len.

Len retired in 2019.

I have a soft spot for this particular sort of instruction. Somebody went to the trouble of walking around the building in the dark to find out what colour the intercom was. Give me a choice of ten search results and I’ll probably click on the one with that degree of local knowledge.

I wonder how often a coding assistant makes the same choice.

## A long memory

GitHub stores the working history of software projects. That includes an extraordinary amount of gossip about why things work the way they do. People debate a decision in the comments on a proposed edit, make the change and leave the entire conversation there for posterity.

On October 28 GitHub [described how its assistants can draw on that history](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/) and remember things about a particular [repository](#margin-note-repo). I’d find that enormously useful the next time I went to resurrect a forgotten project. I’d also like a way to leave a forwarding address for Len.

Here’s a filing card for a source. My favourite field is the one right at the bottom.

```
type KnowledgeAuthority =
  | "canonical"
  | "approved-supporting"
  | "historical"
  | "unverified";

interface KnowledgeRecord {
  id: string;
  title: string;
  authority: KnowledgeAuthority;
  productVersion: string;
  owner: string;
  verifiedAt?: string;
  supersededBy?: string;
}
```

The [canonical](#margin-note-canonical) guide for an old release can be a marvellous source of information for somebody still running it. I’d keep the version number in plain view when I handed it to the assistant.

## On the wall in reception

Spotify had enough teams building software that finding out who owned a particular service became a job of its own. The company built [Backstage](https://backstage.io/docs/), an internal directory that other organizations can adapt. An entry can point to its owners, their code, and a manual assembled from files the team keeps with the project. The bit that takes care of the manual is called TechDocs.

Suppose the team corrected the after-hours instructions last Tuesday. I’d want a look at these two records before I sent anybody round to the south side.

```
interface KnowledgeSource {
  id: string;
  repository: string;
  revision: string;
  lastSuccessfulSync: string;
  syncStatus: "healthy" | "delayed" | "failed";
}

interface DocumentationPage {
  id: string;
  title: string;
  sourceId: string;
  sourceRevision: string;
  publishedRevision: string;
  owner: string;
}
```

There’s a revision back at the office and a revision hanging on the wall. I’m particularly interested in the last successful [sync](#margin-note-sync).

[GitHub’s Agentic Workflows](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available/), also announced as generally available on October 28, give the team a way to send somebody after a missing delivery. A writer can describe the investigation in ordinary language. A compiler turns the instructions into a job for GitHub Actions, the service that runs automated work on the repository.

Here’s the division of labour I’d try. Let an assistant find the pages that sound like they’re talking about the old entrance. Let a link checker try the addresses. Give the list to the person who has keys.

![A product change triggers impact investigation and a proposed correction. Failed checks or declined approval return findings for revision. Passing checks and human approval lead to merge and publication.](./assets/2026-11-09-agentic-documentation-workflow.png)

[Open the full-size agentic documentation workflow](./assets/2026-11-09-agentic-documentation-workflow.png)

## Last checked by whom?

Companies like Drata and Vanta help businesses keep track of the records behind the assurances they give customers. There’s a version of the intercom problem in nearly every security questionnaire. Someone asks whether the company still tests its recovery plan. The most recent drill on file went very well. How recent was it?

I’d give the drill and the promise separate filing cards.

```
interface TrustClaim {
  id: string;
  statement: string;
  controlId: string;
  owner: string;
}

interface EvidenceRecord {
  id: string;
  claimId: string;
  collectedAt: string;
  verifiedAt?: string;
  expiresAt?: string;
  status: "verified" | "stale" | "unknown";
}
```

And here’s the little display I’d build in React, the library that decides what shows up on a lot of web pages. I want two lines on it.

```
type SourceStatus =
  | "synchronized"
  | "sync-failed"
  | "unknown";

type VerificationStatus =
  | "verified"
  | "stale"
  | "unverified";
```

```
function DocumentHealth({
  sourceStatus,
  verificationStatus
}: {
  sourceStatus: SourceStatus;
  verificationStatus: VerificationStatus;
}) {
  return (
    <section aria-label="Documentation health">
      <p>Source: {sourceStatus}</p>
      <p>Verification: {verificationStatus}</p>
    </section>
  );
}
```

That gives us room to say that the copy on the wall is absolutely up to date and we’re still looking for someone who can vouch for the instructions.

## A night at the door

For a small piece of working software, I’d build the last stop before publication. Give an assistant somewhere to put its proposed fix and give the people doing the review a place to record what they tried.

```
interface DocumentationProposal {
  id: string;
  documentId: string;
  baseRevision: string;
  proposedRevision: string;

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

Here’s the first pass at the door policy.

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

In this snapshot the links work. The example is still waiting for a test and the editor hasn’t signed off yet.

![Publication gate blocked. Link validation passed, code example validation is pending, and human review is in Draft. Code examples must pass and human approval is required.](./assets/2026-11-09-publication-gate-snapshot.png)

[Open the full-size publication gate snapshot](./assets/2026-11-09-publication-gate-snapshot.png)

Try approving the draft and passing the tests. Then let somebody change the instructions a second time. Our little function has an embarrassing blind spot. It’ll accept yesterday’s approval unless we tie the checks and the reviewer’s signature to the exact edition going out.

For the last test, I’d put my coat on, take a walk around the building at six, and ask whoever answers the intercom what they’d like us to put in the manual.
