---
status: published
date: 2026-10-12
title: The curious case of the missing last page
summary: An auditor and a programmer go looking for records that fell out of two different reports. Only one of them can get the missing material back.
tags: ["Governance", "Verification"]
description: An auditor and a programmer go looking for records that fell out of two different reports. Only one of them can get the missing material back.
---

For a few days in October the most interesting part of certain security policies was the bit that fell off on the way to the printer.

[Drata](https://drata.com) helps companies get ready for audits. Inside its application you could open an affected policy and check who approved it and when. Ask for a PDF to send to the auditor and the pages containing that history could go missing.

Drata [worked through the problem](https://status.drata.com/incidents/vhgmrrkfl82p) from October 5 to 9. I imagine I’d have been quite relieved to open the original and find the records sitting there.

Across town, figuratively speaking, [GitHub](https://github.com) had a much less obliging set of originals.

## Where did everybody go?

On October 6 the company [explained a curious dip](https://github.blog/changelog/2026-10-06-update-your-ide-to-restore-agent-activity-in-copilot-usage-metrics) in the figures it supplies to businesses that pay for Copilot, its coding assistant. Some of the work developers did inside their programming tools had been credited to the command-line edition. Some had dropped out of the count altogether.

When certain sessions switched to using Copilot’s [software development kit](#margin-note-sdk), a detail about where the session started stopped making it into the record. Imagine a switchboard that keeps connecting every call and quietly stops writing down the extensions.

[An update for Visual Studio Code](https://github.blog/changelog/2026-10-06-update-your-ide-to-restore-agent-activity-in-copilot-usage-metrics), version 1.139.0, fixes the problem going forward. Other editors have updates expected through November. For the weeks already on the books, the missing detail never made it to the switchboard.

Here’s a little set of imaginary library figures I’d be very careful about taking into a budget meeting.

```text
Agent documentation retrievals

August:       14,200
September:    11,400
October:       7,100
```

Before anybody cancels the new server, I’d have a few questions about the [telemetry](#margin-note-telemetry). Here’s what I’d want back with every figure.

```ts
interface UsageMetric {
  period: string;
  value: number;

  source: "client" | "server";
  collectionVersion: string;

  completeness:
    | "complete"
    | "partial"
    | "unknown";

  knownLimitations: string[];
}
```

```text
AGENT DOCUMENTATION ACTIVITY

Observed requests: 7,100

Collection status:
PARTIAL

Known issue:
Some client versions do not report
agent attribution correctly.

Historical reconstruction:
UNAVAILABLE
```

## A trip to the print room

Let’s go back to Drata with a fictional policy of our own.

```text
POLICY: Information Security

Version: 4.2
Owner: Security Operations
Approved by: Chief Information Security Officer
Approval date: September 14, 2026

Status: Published
```

Follow the approval date through the export.

```text
AUTHORITATIVE RECORD
        │
        │ Contains policy,
        │ ownership and approvals
        ↓
TRANSFORMATION
        │
        │ Generates PDF
        ↓
DISTRIBUTED ARTIFACT
        │
        │ Missing version history
        ↓
EXTERNAL INTERPRETATION
        │
        └── Incomplete evidence
```

There are three fairly cheap questions we could ask along the way.

```text
SOURCE INTEGRITY
Is the underlying information correct?

        ↓

TRANSFORMATION INTEGRITY
Was the information preserved correctly?

        ↓

DELIVERY INTEGRITY
Did the intended reader receive it?

        ↓

INTERPRETATION INTEGRITY
Does the representation support the right conclusion?
```

Put yourself in the shoes of someone testing the export. Here’s a test that could have gone on passing quite happily throughout the incident.

```js
expect(pdf).toExist();
```

I’d like to open the finished PDF and get a second opinion.

```js
expect(exportedPolicy.version).toBe(sourcePolicy.version);

expect(exportedPolicy.approvalHistory)
  .toEqual(sourcePolicy.approvalHistory);

expect(exportedPolicy.owner)
  .toBe(sourcePolicy.owner);
```

On October 8 Drata [described its work](https://drata.com/blog/partner-pov-aikido-security) with [Aikido Security](https://www.aikido.dev), which looks for vulnerabilities in software. Reports of what Aikido finds can go straight into the material a company keeps for a security review. Here’s how much space I’d make for the results on the customer’s copy.

```text
CONTROL STATUS: PASS
```

```text
CONTROL
Production vulnerability assessment
        │
        ├── Scanner configured
        │
        ├── Latest scan completed
        │
        ├── Findings triaged
        │
        ├── Critical findings resolved
        │
        └── Penetration test current
```

There’s an interesting difference between a record that’s had a good long life and one the collector tried and failed to pick up this morning. Follow the two journeys down the page.

```text
VERIFIED
    ↓
Evidence becomes outdated
    ↓
STALE
```

```text
VERIFIED
    ↓
Evidence collection fails
    ↓
UNKNOWN
```

## Moving day at the library

[Backstage](https://backstage.io/blog/2026/10/02/automating-backstage-upgrades-with-codemods) started life as Spotify’s directory of software and the people who look after it. On October 2 the project released [recipes](https://backstage.io/blog/2026/10/02/automating-backstage-upgrades-with-codemods) for a fairly labour-intensive part of moving a site to a newer edition. Somebody has to find all the places where the old way of doing things is still in use.

```text
MIGRATION REQUIREMENT
        ↓
DETERMINISTIC TRANSFORMATION
        ↓
UPDATED SOURCE
        ↓
UNRESOLVED EXCEPTIONS
        ↓
HUMAN REVIEW
```

A [codemod](#margin-note-codemod) can recognize this old badge.

```jsx
<OldStatusBadge status="active" />
```

And turn it into this one.

```jsx
<ServiceStatus state="active" />
```

You can take the recipes for a dry run and get markers for the bits that still need attention. I’d love to give the dates in a set of manuals the same treatment.

```text
Unstructured text
       ↓
Recognized structure
       ↓
Mechanical transformation
       ↓
Validation
```

Suppose the old filing system gives us this.

```yaml
lastUpdated: 2026-10-01
```

Here’s what the new one wants.

```yaml
verification:
  date: 2026-10-01
  method: manual
```

I’d leave a marker beside every date we couldn’t explain. That ought to give the new feedback tool at [Redocly](https://redocly.com) some business. Its [documentation server](https://redocly.com/docs/realm/customization/mcp-server) lets an assistant report a problem to the people running the site, right down to the page where it got stuck. Here’s a record I’d be pleased to receive.

```ts
interface DocumentationFinding {
  documentId: string;

  reportedBy: "human" | "agent";

  category:
    | "incorrect"
    | "outdated"
    | "incomplete"
    | "unclear";

  observedProblem: string;

  evidence?: string;

  status:
    | "new"
    | "investigating"
    | "confirmed"
    | "dismissed"
    | "resolved";
}
```

I’d also give the assistant its own little workroom. On October 7 GitHub made [local sandboxing](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available) generally available in its Copilot app, command-line tool and supported VS Code sessions. The operating system can draw a fairly firm line between these two lists.

```text
Read documentation
Read package configuration
Run a local build
Inspect errors
Create a documentation issue
```

```text
Read unrelated personal files
Access production credentials
Modify arbitrary repositories
Contact unrestricted network destinations
```

## And now for the audio edition

[GitHub gave screen readers](https://github.blog/changelog/2026-10-08-screen-readers-can-navigate-timelines-as-lists) a better way to follow the history of a proposed change. A listener can hear how many events there are, where they are in the list, and when more entries arrive.

Here’s how I’d arrange our policy’s history in [React](https://react.dev/blog/2026/09/09/react-19-3), the library a lot of teams use to build those pages. I’d listen to the whole thing with the monitor off.

```jsx
function VerificationHistory({ events }) {
  return (
    <ol aria-label="Verification history">
      {events.map(event => (
        <li key={event.id}>
          <strong>{event.result}</strong>
          <p>{event.description}</p>
        </li>
      ))}
    </ol>
  );
}
```

## A desk for lost property

For a small experiment I’d keep three sets of records. First the promises we’ve made to readers, then what we’ve got to back them up, then the actual files we sent out.

```js
const claims = [
  {
    id: "CLAIM-001",
    statement: "API tokens expire after 90 days.",
    source: "auth-config",
    owner: "identity-team"
  },
  {
    id: "CLAIM-002",
    statement: "Security policies have approval histories.",
    source: "policy-system",
    owner: "security-team"
  },
  {
    id: "CLAIM-003",
    statement: "Agent activity is measured accurately.",
    source: "telemetry-system",
    owner: "platform-team"
  }
];
```

```js
const evidence = [
  {
    claimId: "CLAIM-001",
    observedValue: 90,
    expectedValue: 90,
    collectedAt: "2026-10-11",
    collectionStatus: "complete"
  },
  {
    claimId: "CLAIM-002",
    observedValue: "approval history present",
    expectedValue: "approval history present",
    collectedAt: "2026-10-11",
    collectionStatus: "complete"
  },
  {
    claimId: "CLAIM-003",
    observedValue: null,
    expectedValue: "complete telemetry",
    collectedAt: "2026-10-11",
    collectionStatus: "partial"
  }
];
```

```js
const artifacts = [
  {
    claimId: "CLAIM-002",
    format: "pdf",
    includesApprovalHistory: false
  }
];
```

Take a pass through this fictional inventory.

```text
KNOWLEDGE EVIDENCE MONITOR

CLAIM-001
API tokens expire after 90 days.

Source evidence: VERIFIED
Delivery integrity: NOT TESTED


CLAIM-002
Security policies have approval histories.

Source evidence: VERIFIED
PDF export: INCOMPLETE

Finding:
The source contains approval history,
but the exported artifact omits it.


CLAIM-003
Agent activity is measured accurately.

Source evidence: INCOMPLETE
Collection status: PARTIAL

Finding:
Available telemetry cannot establish
the completeness of reported activity.
```

Here’s a way to work out what to put beside each entry. I’d try taking the last page out of a perfectly good report before running it.

```js
function getEvidenceStatus(record) {
  if (record.collectionStatus === "partial") {
    return "unknown";
  }

  if (record.observedValue !== record.expectedValue) {
    return "contradictory";
  }

  return "verified";
}
```

```text
OBSERVATION
     ↓
INTERPRETATION
     ↓
PRESENTATION
```

```text
                 PRODUCT REALITY
                        │
                        ↓
                AUTHORITATIVE DATA
                        │
                        ↓
                  OBSERVATIONS
                        │
                        ↓
                    EVIDENCE
                        │
                        ↓
                INTERPRETATION
                        │
                        ↓
                DOCUMENTATION
                        │
             ┌──────────┼──────────┐
             ↓          ↓          ↓
           Human      Agent      Auditor
             │          │          │
             └──────────┼──────────┘
                        ↓
                     FEEDBACK
                        │
                        ↓
                   RECONCILIATION
```

The first person I’d give a copy to is the auditor. They’re in the enviable position of knowing exactly which file arrived. Everyone else has spent the week looking at the one we meant to send.
