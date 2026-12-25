---
status: published
date: 2026-10-05
title: The editor, the robot and the 12 missing hours
summary: A small experiment in Google Docs begins with a sentence two people have very good reasons to change.
tags: ["API Design", "Docs as Code"]
description: A small experiment in Google Docs begins with a sentence two people have very good reasons to change.
---

Open a document on your laptop, take it on the train, spend an hour polishing the opening paragraph, and wait until you get a signal to discover what your colleagues have been up to.

I’d like to give an AI editor the full commuter experience.

In our experiment the editor leaves the station with a copy of the instructions for signing in to a service. An access token is the little pass the service gives a program so it can come and go for a while. Here’s how long the pass lasts according to the copy on the train.

```text
Revision 41:
API tokens expire after 24 hours.
```

While our editor is busy making the paragraph more inviting, somebody in security gets to work.

```text
Revision 42:
API tokens expire after 12 hours.
```

By the time we pull in, the editor has a lovely sentence about getting a whole day’s use out of a pass. I’d like to catch it just as it steps onto the platform.

```text
Agent’s base:       revision 41
Current document:   revision 42
Result:             reject or require rebase
```

## A pencil with an eraser

On September 30, [Google](https://developers.google.com/workspace/docs/release-notes) opened up more of the editorial furniture in Docs to programs. An application can leave a comment attached to a particular passage, reply in the thread, and submit the words it would like to see on the page as a suggestion.

Here are two records I’d want to keep on our end. One gives the conversation a home. The other keeps the proposed wording with the edition the editor took on the train.

```ts
interface ReviewComment {
  documentId: string;
  anchor: DocumentRange;
  author: string;
  createdAt: string;
  status: "open" | "resolved";
  replies: Reply[];
}
```

```ts
interface Suggestion {
  baseRevisionId: string;
  operation: Insert | Replace | Delete;
  proposedBy: string;
  status: "pending" | "accepted" | "rejected";
}
```

On October 1 Google updated its preview server for the [Model Context Protocol](https://developers.google.com/workspace/docs/release-notes). MCP gives software assistants a common way to ask applications like Docs to do things. Now an assistant can send along a [required revision](#margin-note-revision) when it asks to write.

[The tool descriptions](https://developers.google.com/workspace/docs/release-notes) also offer clues about which operations read, which can destroy something, and which you can safely repeat. Here’s the route I’d pick for the assistant.

```text
Agent proposes change
        ↓
Change is attached to a revision
        ↓
Automated checks gather evidence
        ↓
Review comments preserve disagreement
        ↓
Human accepts, rejects or requests work
        ↓
New authoritative revision is created
```

Here’s an express service I’d skip.

```text
Agent rewrites page
        ↓
Page is published
```

## The itinerary

On October 1 [GitHub](https://github.blog/changelog/2026-10-01-dynamic-workflows-in-copilot-cli-and-the-copilot-app/) introduced dynamic workflows. They let a developer mix ordinary programming with assignments for an AI agent, run several errands at once and stop the proceedings to wait for a person.

Here’s a job I might once have left in a chat window.

```text
Please research the release, find documentation impacts,
update the relevant pages, verify the examples, and open a PR.
```

Here’s the itinerary I’d give it now.

```text
1. Read changed files.
2. Extract affected public interfaces.
3. Compare them with the documentation index.
4. Run documentation tests.
5. Ask an agent to explain unresolved differences.
6. Produce structured findings.
7. Pause for a human decision.
8. Apply approved changes.
9. Run checks again.
10. Open a draft pull request.
```

And a first pass at getting it underway.

```ts
const impact = await detectDocumentationImpact(diff);

const [apiFindings, uiFindings, trustFindings] = await parallel(
  inspectApiChanges(impact),
  inspectUiChanges(impact),
  inspectTrustClaims(impact)
);

const proposal = await agentDraft({
  evidence: [apiFindings, uiFindings, trustFindings]
});

await runExamples(proposal);
await checkLinks(proposal);
await checkAccessibility(proposal);

await pauseForHumanReview(proposal);

await createDraftPullRequest(proposal);
```

The particularly useful thing about numbering the stops is how quickly we can narrow down where somebody got off.

```text
Impact detection missed the page?

Evidence retrieval returned stale material?

Agent interpretation was wrong?

Automated example test was incomplete?

Human approved despite unresolved evidence?
```

## Would you mind trying the directions?

GitHub’s [Copilot assistant](https://github.blog/changelog/2026-10-01-github-copilot-can-now-interact-with-desktop-apps/) also picked up a new ability in preview on Mac and Windows. It can look around a program, read what’s on the screen, and use a keyboard and mouse. I have just the job for it.

```text
Open Settings.
Select Connections.
Choose New Connection.
Enter the server address.
Select Test.
Confirm that “Connection successful” appears.
```

I’d give it a test account and a server we can afford to experiment with. Here’s the trip report I’d ask for.

```ts
interface ProcedureRun {
  procedureId: string;
  productVersion: string;
  startedAt: string;
  completedAt?: string;
  result: "passed" | "failed" | "blocked";
  failedStep?: number;
  observedLabel?: string;
  expectedLabel?: string;
  screenshots: EvidenceReference[];
}
```

Consider these two ways of finding a button.

```text
button: "Add server"
```

```text
click approximately x=842, y=611
```

The first one has a decent chance of surviving a decision by the marketing department to put a banner across the top of the site. It uses information the browser also supplies to people navigating with a screen reader.

```text
Assistive technology
Automated browser tests
Computer-use agents
```

A day later GitHub [gave programs a way to request a Copilot review](https://github.blog/changelog/2026-10-02-copilot-code-review-api-support-and-new-default-effort-level/) through its REST and GraphQL interfaces. Here’s where I’d slip that extra reader into the itinerary.

```text
Markdown builds successfully
        ↓
Links pass
        ↓
Code examples execute
        ↓
Accessibility checks pass
        ↓
Request AI semantic review
        ↓
Human evaluates findings
```

I’d put this on the job description.

```text
AI review = findings generator
```

I’d cross this one out.

```text
AI review = proof of correctness
```

Here’s the arrangement I’d try. Somebody has to request a review. We still get to discuss what the reviewer found.

```yaml
documentation_review:
  reviewer: copilot
  effort: balanced
  required: true
  blocking: false
```

## The right answer at the wrong address

The people behind [Next.js](https://nextjs.org/blog/september-2026-security-release), a framework that assembles pages for websites, shipped versions 16.3.8 and 15.5.27 on September 30. Among the seven security fixes were some distinctly editorial nightmares. A perfectly good page could turn up under another page’s address. Material from an authenticated preview could hang around during a cache fill.

A [cache](#margin-note-cache) makes a fine place to start looking when two readers swear they’re looking at the same address and describe entirely different pages.

The release also fixed an [origin check](https://nextjs.org/blog/september-2026-security-release) on a development tool running on the programmer’s own machine. I’d take these questions along on a [tour of the development setup](https://nextjs.org/blog/september-2026-security-release).

```text
Who can discover the endpoint?

Which origins can call it?

What repository information can it return?

Can it expose unpublished documentation?

Does it inherit developer credentials?

Is it present only in development?

How is it disabled or patched?
```

## Meanwhile, back at security

A company partway through an audit has an excellent reason to keep yesterday’s instructions. AIUC revises its AIUC-1 standard for AI systems quarterly. [Drata](https://drata.com/updates/aiuc-1-version-update-july-2026), which helps businesses organize the work of getting certified, keeps customers on the edition associated with their certification cycle.

Imagine coming in from the train and finding this had happened to six months of work.

```text
Current framework updated
        ↓
Old requirements disappear
        ↓
Existing evidence becomes ambiguously attached
```

I’d give the two editions adjoining rooms.

```text
AIUC-1 version A
    ├── requirements
    ├── controls
    ├── evidence
    └── certification period

AIUC-1 version B
    ├── revised requirements
    ├── revised mappings
    └── future applicability
```

```ts
interface GovernedRequirement {
  framework: string;
  frameworkVersion: string;
  requirementId: string;
  effectiveFrom: string;
  effectiveUntil?: string;
  applicability: string[];
  supersedes?: string;
}
```

```ts
interface EvidenceRecord {
  requirementId: string;
  frameworkVersion: string;
  observedAt: string;
  source: string;
  result: "supports" | "contradicts" | "inconclusive";
}
```

[Drata also added](https://drata.com/updates/eu-cyber-resilience-act-eu-cra) a framework for the 22 requirements in Annex I of the EU Cyber Resilience Act. Here’s how I’d follow one of those obligations all the way into the box a customer opens.

```text
Product requirement
        ↓
Engineering implementation
        ↓
Security test
        ↓
Vulnerability process
        ↓
Support commitment
        ↓
Technical documentation
        ↓
Compliance evidence
```

For the people preparing a public explanation, [SafeBase](https://drata.com/updates/rich-text-editor-for-trust-centers) now offers a [rich-text editor](https://drata.com/updates/rich-text-editor-for-trust-centers) alongside [Markdown](#margin-note-markdown). I’d try taking a table through both views. The new editor can handle an existing table and still needs a little help getting one started.

```text
Multiple editing experiences
          ↓
One durable representation
```

## The return ticket

Here’s the review desk I’d build for our returning commuter. Take a copy of the original, the proposed edit, and the record of the checks it went through.

```ts
interface DocumentRevision {
  id: string;
  documentId: string;
  body: string;
  createdAt: string;
}

interface Suggestion {
  id: string;
  documentId: string;
  baseRevisionId: string;
  proposedBody: string;
  proposedBy: "human" | "agent";
  status: "pending" | "accepted" | "rejected" | "conflicted";
}

interface ReviewComment {
  id: string;
  suggestionId: string;
  author: string;
  message: string;
  resolved: boolean;
}

interface VerificationCheck {
  suggestionId: string;
  type: "links" | "examples" | "accessibility" | "product-version";
  result: "pending" | "passed" | "failed";
  evidence?: string;
}
```

```text
A suggestion must name its base revision.

A stale base revision produces “conflicted.”

Failed checks prevent acceptance.

Open review comments remain visible.

An agent may propose but cannot approve its own change.

Acceptance creates a new immutable revision.
```

```text
Current document

Proposed change and review discussion

Verification evidence
```

```text
Base revision
Proposed change
Evidence
Discussion
Decision
New revision
```

For the first test I’d send the editor off again with the very same sentence. This time the security team leaves it alone. Somebody in accounting corrects the office phone number on page 83.

The document has moved on. Can the editor find out what happened and get that perfectly good sentence published before the train leaves again?
