---
status: published
date: 2026-10-26
title: The 101st person in the room
summary: An invitation goes through, a manual falls behind, and Mintlify gives a machine the job of noticing.
tags: ["Docs as Code", "Verification"]
description: An invitation goes through, a manual falls behind, and Mintlify gives a machine the job of noticing.
---

I’d like to propose a tiny celebration for the 101st person to join a software project.

Up until yesterday, the company in this example could fit 100 people in a workspace. Today somebody in accounting gets an invitation, clicks the link, and walks straight in. They’ll probably never know they’ve done anything remarkable.

The support department is still sending out very good instructions for opening a second workspace.

## The view from the mailroom

Mintlify builds the websites where software companies put their manuals. On October 20 it introduced [Autopilot](https://www.mintlify.com/) in beta. The agent can follow changes to the code, read support conversations, look in the project tracker, and check the switches that turn features on for customers. When something looks worth writing up, it can prepare an edit.

Here’s the trip I’d like it to take through our invitation department.

```text
PRODUCT REALITY
      │
      ↓
CHANGE DETECTION
      │
      ↓
DOCUMENTATION IMPACT ANALYSIS
      │
      ↓
PROPOSED CORRECTION
      │
      ↓
VERIFICATION
      │
      ↓
HUMAN APPROVAL
      │
      ↓
PUBLICATION
      │
      └────────→ CONTINUOUS MONITORING
```

I’d be curious which of these three changes got its attention.

```text
Commit A
Rename an internal variable.

Commit B
Change the maximum number of
workspace members from 100 to 250.

Commit C
Modify authentication middleware
to correct an internal race condition.
```

The middle one looks promising. Here’s what a particularly enthusiastic investigator might find in the piece of [React](#margin-note-react) that draws the settings page.

```tsx
function WorkspaceSettings() {
  return (
    <Setting
      label="Maximum members"
      value={250}
    />
  );
}
```

There’s our 250. I’d still be inclined to send the invitation. You can put any number you like on that page while the machine that actually issues the invitations carries on counting to 100.

Here’s a card for keeping track of what changed and where somebody might go to try it out.

```ts
interface ProductChange {
  id: string;

  affectedCapability: string;

  changeType:
    | "implementation"
    | "behavior"
    | "permission"
    | "configuration"
    | "availability";

  affectedAudiences: string[];

  releaseStatus:
    | "development"
    | "limited-rollout"
    | "generally-available";

  evidenceSources: string[];
}
```

And here’s the note I’d like to get back at the office.

```text
PRODUCT CHANGE DETECTED

Capability:
Workspace membership limits

Changed value:
100 → 250

Potentially affected documentation:
- Workspace administration
- Plan limitations
- Enterprise configuration

Unresolved questions:
- Is this generally available?
- Does it apply to existing customers?
- Are API limits changing too?

Recommended action:
Human investigation required
```

## Teaching the night shift

Three days later Mintlify gave teams a way to teach the assistant a recurring assignment. A [skill](#margin-note-skill) can contain the house style, the shape of a particular page, and the questions an editor habitually asks about a draft.

```text
SKILL: API Procedure Review

Purpose:
Evaluate procedures before publication.

Mechanical checks:
- Required headings exist.
- Commands use valid syntax.
- Referenced links resolve.

Semantic checks:
- Prerequisites are explained.
- Expected outcomes are identified.
- Error recovery is documented.

Evidence requirements:
- Destructive operations require
  an authoritative source.
- Permission claims require
  product or policy verification.

Escalation:
Flag unsupported claims for human review.
```

I can see a very human problem developing here. The editor changes the rule on Tuesday. How many copies of the old instructions do we have lying around?

```text
style-guide.md

AGENTS.md

SKILL.md

Documentation platform settings
```

I’d try putting the original in one place and giving each desk a copy with the edition marked on it.

```text
CANONICAL DOCUMENTATION POLICY
              │
              ├── Human style guide
              │
              ├── Agent skills
              │
              ├── Linting rules
              │
              └── Review checklist
```

[Redocly](https://redocly.com/) makes tools for publishing instructions about services other programs can talk to. Its [command-line kit](https://redocly.com/docs/cli/changelog) now lets developers install skills and, in early access, open a proposed documentation change and check on its progress.

There’s also a new edition of the machinery that builds the reference pages. Alongside OpenAPI, which describes requests and responses, Redoc 3 can take in AsyncAPI descriptions of messages and GraphQL descriptions of the data a reader can ask for.

```text
REST APIs
    Request and response contracts

GraphQL
    Types, queries and mutations

AsyncAPI
    Events and asynchronous messages

Arazzo
    Multi-step API workflows

MCP
    Agent-discoverable tools
```

I’d like to follow a customer through a subscription purchase. Halfway through, everybody has to stand around waiting for a message.

```text
Create customer
      ↓
Create subscription
      ↓
Wait for payment event
      ↓
Retrieve payment status
```

Arazzo gives developers a way to write down a sequence of calls like this. Redocly’s test runner gained support for more of the details you can pass along in version 1.1. Meanwhile [Backstage](https://backstage.io/), the service directory that started at Spotify, shipped version 1.56 with command-line tools for searching the catalogue and the manuals. Now a program following that trail can go looking for the people who own each stop.

```text
Knowledge source
      ↓
Structured description
      ↓
Validation
      ↓
Rendering
      ↓
Search and discovery
      ↓
Human or agent consumption
```

## The busiest page in the building

[Drata](https://drata.com/) runs trust centres where companies share details of their security arrangements with customers. Ordinarily you might drop by to pick up an audit report before signing a contract.

```text
SOC 2 reports

ISO certifications

Security policies

Data processing agreements

Compliance questionnaires
```

During the security disclosures of October 19 to 23, Drata saw its customers publish eight times the usual number of vulnerability and incident updates. The company says 36 percent of its enterprise customers published an update about the events. Most of those updates appeared within a day of the relevant patches.

I’d hate to be the engineer who got this form ten minutes into an investigation.

```text
Affected: Yes / No
```

Here’s a version I’d be a lot more comfortable filling out.

```ts
type AssessmentStatus =
  | "investigating"
  | "affected"
  | "not-affected"
  | "remediating"
  | "resolved";
```

Give the on-call team a place to put the next update time and a way to get the same information out to everyone waiting for it.

```ts
interface SecurityAdvisory {
  id: string;

  impact:
    | "unknown"
    | "affected"
    | "not-affected";

  response:
    | "investigating"
    | "remediating"
    | "monitoring"
    | "closed";

  lastUpdated: string;
  nextUpdateDue?: string;

  evidenceReferences: string[];
}
```

```text
SECURITY ADVISORY RECORD
          │
          ├── Trust Center
          │
          ├── Subscriber email
          │
          ├── Customer portal
          │
          └── Support response
```

## One question, several hundred errands

[GitHub](https://github.com/), where a lot of these edits get reviewed, has started giving companies more detail about what their Copilot assistants get up to. A team can see the names it gave its skills and tools, look at activity across applications, and check the rules for which models people can use. Explicit choices are particularly worth checking as GitHub rolls out its global default policy.

```text
Documentation Review Agent

API Migration Skill

Security Policy Assistant

Internal Knowledge MCP Server
```

A single request from a writer can set off several calls to a model. And some applications send back less information than others. Here’s the journey I’d be most interested in counting.

```text
AGENT INVOCATION
        ↓
Finding produced
        ↓
Finding reviewed
        ↓
Finding confirmed
        ↓
Correction applied
        ↓
Outcome verified
```

There’s a visitor on the other side of the counter, too. Redocly’s updated build-docs command produces pages that send usage information from the reader’s browser by default. I’d have a look at what leaves the browser before I put a private guide through the new build.

## An invitation for the test department

Here’s the [React](https://react.dev/versions) display I’d put in a little observatory for the manual. I want to know which pages somebody should take out for a spin.

```tsx
type DocumentationHealth =
  | "verified"
  | "stale"
  | "sync-failed"
  | "unknown";

function DocumentStatus({
  status
}: {
  status: DocumentationHealth;
}) {
  return (
    <output aria-live="polite">
      Documentation status: {status}
    </output>
  );
}
```

Start with the thing a customer can do, the page where we explain it, and a report of a possible [mismatch](#margin-note-drift).

```ts
interface ProductCapability {
  id: string;
  name: string;
  version: string;

  status:
    | "development"
    | "limited-rollout"
    | "released";
}
```

```ts
interface DocumentationPage {
  id: string;
  title: string;

  capabilityId: string;
  documentedVersion: string;

  owner: string;
  lastVerified: string;
}
```

```ts
interface ChangeFinding {
  id: string;

  capabilityId: string;
  documentId: string;

  reason: string;

  status:
    | "new"
    | "investigating"
    | "confirmed"
    | "dismissed"
    | "resolved";
}
```

```text
PRODUCT CAPABILITY
        │
        ↓
DOCUMENTATION PAGE
        │
        ↓
CHANGE FINDING
```

These two records ought to set something off.

```js
{
  id: "workspace-members",
  version: "6.2",
  status: "released"
}
```

```js
{
  capabilityId: "workspace-members",
  documentedVersion: "6.1"
}
```

```text
POTENTIAL DOCUMENTATION DRIFT

Capability:
Workspace membership

Released product version:
6.2

Documented version:
6.1

Status:
INVESTIGATION REQUIRED
```

Here’s where I’d put the person who gets to send the invitation.

```text
CHANGE DETECTED
       ↓
FINDING CREATED
       ↓
HUMAN INVESTIGATION
       │
       ├── Dismissed
       │
       └── Confirmed
              ↓
        Update proposed
              ↓
        Change verified
              ↓
        Review completed
              ↓
        Finding resolved
```

```text
                   PRODUCT REALITY
                          │
                          ↓
                    CHANGE EVENTS
                          │
                          ↓
                  IMPACT DETECTION
                          │
                          ↓
                   KNOWLEDGE MODEL
                          │
             ┌────────────┼────────────┐
             ↓            ↓            ↓
         Human docs    Agent skills   Trust claims
             │            │            │
             └────────────┼────────────┘
                          ↓
                      VALIDATION
                          │
                          ↓
                    HUMAN REVIEW
                          │
                          ↓
                     PUBLICATION
                          │
             ┌────────────┼────────────┐
             ↓            ↓            ↓
           Humans       Agents       Auditors
             │            │            │
             └────────────┼────────────┘
                          ↓
                      FEEDBACK
                          │
                          └──────→ CHANGE EVENTS
```

Once number 101 is settled in, I’d give them a small assignment. Go find the instructions for getting into this place.

I’d be especially interested in what they find in the email that invited them.
