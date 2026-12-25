---
status: published
date: 2026-10-19
title: The diagram came with a licence
summary: Somebody found the perfect little library for the company website. There’s a question on the way to the checkout.
tags: ["Governance", "Security"]
description: Somebody found the perfect little library for the company website. There’s a question on the way to the checkout.
---

If you’ve ever wanted a diagram on a website to scoot politely out of the way when somebody opens a sidebar, there’s a good chance a stranger has already spent a considerable part of their life working out how to do it.

That’s one of the great pleasures of writing software. You can borrow their work. The stranger gets a say in the arrangements.

On October 16, GitHub gave companies a way to bring the people who negotiate those arrangements a good deal closer to the person reaching for the diagram.

## A visit from Legal

Most programmers meet GitHub as a place to keep code. It’s also quite a good place to get between a proposed change and the moment it goes out to customers. Eligible Enterprise Cloud customers can now set an [open source licence policy](https://github.blog/changelog/2026-10-16-open-source-license-compliance-generally-available/) across their organization and have the rules on individual projects enforce it.

Picture the long trip from a conversation in the legal department to a little mark beside a proposed edit.

```text
ORGANIZATIONAL POLICY
          │
          ↓
STRUCTURED LICENSE RULES
          │
          ├── Approved licenses
          ├── Restricted licenses
          └── Exceptions
          │
          ↓
DEPENDENCY EVALUATION
          │
          ├── Compliant → Continue
          │
          └── Noncompliant → Block
                                  │
                                  ↓
                           Human review
                                  │
                                  ↓
                           Recorded decision
```

I’d like room on the form for an exception. Someone’s going to need to explain why a library we can use in an internal handbook deserves a second look before we bundle it into a product we sell.

```ts
interface DependencyPolicy {
  policyId: string;
  version: string;

  approvedLicenses: string[];
  restrictedLicenses: string[];

  owner: string;
  effectiveDate: string;
}
```

A day earlier GitHub made [agentic autofix](https://github.blog/changelog/2026-10-15-agentic-autofix-for-code-scanning-alerts-general-availability/) generally available for code scanning alerts. An assistant can investigate a problem and propose a repair. I’d want its homework attached to the change.

```text
Proposed documentation change
             │
             ├── Source specification
             ├── Changed API operations
             ├── Executed examples
             ├── Validation results
             ├── Remaining uncertainties
             └── Draft pull request
```

## What was in the parcel?

There’s another set of people whose software can end up on the site. They wrote the jobs that put the pages together. Here’s a very popular way to ask a machine at GitHub to fetch a copy of the project.

```yaml
uses: actions/checkout@v4
```

I’d like to know which exact edition of that job ran on the day we published. GitHub opened a [preview](https://docs.github.com/en/enterprise-cloud%40latest/actions/concepts/security/workflow-dependency-lockfiles) on October 14 of a way to keep the answer in the project itself.

```text
.github/workflows/actions.lock
```

There’s a useful little change in the language you can use when someone asks what went into the build. Here’s what we ordered.

```text
I depend on version 4 of this component.
```

Here’s what we got.

```text
This is the exact dependency revision
that was resolved and approved.
```

Follow one paragraph through the printing works and you can see just how much is missing from the date we ordinarily put at the top of a page.

```text
Markdown source
      │
      ├── Documentation framework
      ├── Theme
      ├── Plugins
      ├── Markdown processor
      ├── Build actions
      ├── Dependencies
      └── Deployment configuration
                │
                ↓
          Published site
```

```yaml
lastUpdated: 2026-10-19
```

Here’s a more generous [build record](#margin-note-build-record) I’d like to find in the filing cabinet.

```yaml
deployment:
  sourceCommit: "abc123"
  workflowRun: "run-482"
  buildStatus: "passed"
  validationStatus: "passed"
```

## The lights are on upstairs

[Redocly](https://redocly.com/docs/realm/changelog) builds sites where programmers look up the instructions for working with a company’s software. On Friday it added a way to notify the team when its credentials stop working or repeated failures shut down the delivery of fresh material. The old pages can carry on greeting visitors quite cheerfully.

```text
DEVELOPER PORTAL
       │
       ├── Product documentation
       │      └── Repository A
       │
       ├── API reference
       │      └── Repository B
       │
       ├── Security documentation
       │      └── Repository C
       │
       └── Internal runbooks
              └── Repository D
```

```ts
interface KnowledgeSource {
  repository: string;
  branch: string;

  lastSuccessfulSync: string;

  syncStatus:
    | "healthy"
    | "delayed"
    | "failed";

  lastError?: string;
}
```

There are at least three separate guest lists involved in getting a page from the office to a reader.

```text
Source repository permissions
          ≠
Portal permissions
          ≠
Agent retrieval permissions
```

Now add a visitor with an AI assistant. [Redocly’s October changes](https://redocly.com/docs/realm/changelog) include project-specific tools that assistants can call through the Model Context Protocol, plus support for tools a website can offer through the [browser](#margin-note-browser). One particularly interesting addition lets an assistant send feedback about the manual.

Before I let it do that I’d like to spend a minute with this instruction.

```text
Retrieve a customer's account status.
```

Whose customer? Which account? What are we allowed to put in a public bug report if the lookup fails? Here’s a contract I’d draw up for the tool and a route for the complaint to take home.

```ts
interface ToolContract {
  name: string;
  description: string;

  readOnly: boolean;
  requiresApproval: boolean;

  inputSchema: object;
  outputSchema: object;
}
```

```text
AGENT OBSERVATION
       ↓
Evidence attached
       ↓
Human or automated investigation
       ↓
Classification
       │
       ├── Documentation defect
       ├── Product defect
       ├── Configuration issue
       ├── Agent error
       └── Inconclusive
```

## The visitor with a purchase order

Drata helps companies assemble proof that they meet their security obligations. In [a customer account it published on October 15](https://drata.com/customers/wins/iso-27001-or-lose-the-customer), a sale depended on meeting an ISO 27001 requirement. The customer brought policies, the records behind them, and answers to buyers’ questions into the same system. I’d treat [the company’s account of the sale](https://drata.com/customers/wins/iso-27001-or-lose-the-customer) as one shop’s experience. I would quite happily borrow the filing system.

```text
Security control
       ↓
Documented policy
       ↓
Implementation evidence
       ↓
Review or audit
       ↓
Customer-accessible assurance
```

```ts
interface TrustClaim {
  claimId: string;
  statement: string;

  controlId: string;
  evidenceIds: string[];

  owner: string;

  verificationStatus:
    | "verified"
    | "stale"
    | "unverified";
}
```

## The page I’d take to the meeting

It’s October 19. The last person to check our sign-in instructions did so on August 1. Here’s what we know about the journey since then.

```ts
const document = {
  title: "API Authentication",
  lastVerified: "2026-08-01",
  syncStatus: "failed",
  sourceVersion: "6.2",
  publishedVersion: "6.1"
};
```

[React](https://react.dev/blog/2026/09/09/react-19-3) lets a team reuse a piece of an interface like this across a whole site.

```jsx
<DocumentHealth document={document} />
```

There’s quite a choice of things we could have it say.

```text
API AUTHENTICATION

Published version: 6.1
Source version: 6.2

Synchronization: FAILED

Verification: OUTDATED
```

```text
Published ✓
```

Both displays have a point. I know which one I’d want when the phone rings. And I’d like to have a word about how old a record can get before we retire it. See if you can spot where the team has to go to negotiate that in each of these versions.

```ts
const isStale =
  daysSince(document.lastVerified) > 90;
```

```ts
const freshnessPolicy = {
  maxAgeDays: 90
};

const isStale =
  daysSince(document.lastVerified) >
  freshnessPolicy.maxAgeDays;
```

## A small detective agency

I’d give a documentation monitor three files to keep on each case. One for the page, one for the connection that delivers it, and one for the rules we’ve agreed to apply.

```ts
interface DocumentRecord {
  id: string;
  title: string;

  owner: string;
  sourceVersion: string;
  publishedVersion: string;

  lastVerified: string;
}
```

```ts
interface SourceConnection {
  documentId: string;

  lastSuccessfulSync: string;

  status:
    | "healthy"
    | "delayed"
    | "failed";
}
```

```ts
interface DocumentationRule {
  id: string;
  description: string;

  severity:
    | "warning"
    | "blocking";

  enabled: boolean;
}
```

First assignment, find out why the office is on version 6.2 while the customer is reading 6.1.

```text
Source newer than published
             │
             ├── Expected release delay
             │
             └── Unexpected documentation drift
```

I’d check the [release candidate](#margin-note-candidate) before firing off the complaint.

```ts
type ReleaseState =
  | "development"
  | "release-candidate"
  | "released"
  | "deprecated";
```

Leave a place to record what the investigator turned up.

```ts
interface Finding {
  id: string;
  documentId: string;

  description: string;

  status:
    | "new"
    | "investigating"
    | "confirmed"
    | "resolved"
    | "dismissed";

  reviewedBy?: string;
}
```

```text
                  ORGANIZATIONAL REALITY
                           │
                           ↓
                    AUTHORITATIVE DATA
                           │
                           ↓
                    GOVERNING POLICIES
                           │
              ┌────────────┼────────────┐
              ↓            ↓            ↓
         Documentation   Automation   Compliance
              │            │            │
              └────────────┼────────────┘
                           ↓
                      VALIDATION
                           │
                           ↓
                       DELIVERY
                           │
              ┌────────────┼────────────┐
              ↓            ↓            ↓
            Human        Agent        Auditor
              │            │            │
              └────────────┼────────────┘
                           ↓
                      OBSERVATION
                           │
                           ↓
                      RECONCILIATION
```

If it turns out the customer is supposed to be on 6.1, I’d like the investigator to leave that finding somewhere obvious. We could save quite a bit of money on detectives.
