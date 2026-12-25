---
status: published
date: 2026-11-30
title: Somebody changed a 3 to a 9
summary: It takes one keystroke to promise a customer another two months of data. I’d like to know who gets to approve that edit.
tags: ["Docs as Code", "Governance", "Verification"]
description: It takes one keystroke to promise a customer another two months of data. I’d like to know who gets to approve that edit.
---

Here’s a rotten choice to give somebody at five to five on a Friday. Two changes to the manual are waiting for review. The first is a 180-line rewrite of the introductory tutorial. The second is a typo. They’ve both passed the automated checks. You’ve got time to look at one.

I’ll take the typo.

    We keep deleted files for 30 days.
    We keep deleted files for 90 days.

Somewhere a machine is going to wake up on day 31 with extremely specific instructions about what to do with those files. I’d like a word with whoever looks after it.

## The newest member of the Friday shift

Anthropic makes Claude, an AI assistant that’s picked up a fair bit of work writing software. On November 23 the company introduced [Claude Ship](https://www.reuters.com/business/anthropic-launches-claude-ship-help-developers-ship-code-faster-2026-11-23/). It gives Claude a few things to do while the rest of the team is looking over the proposed edits.

Code Review goes looking for problems. PR Steward can take a crack at fixing failed checks, working through conflicting edits, and answering a reviewer’s objections. Then there’s Claude Approvals. You can describe the sorts of routine changes you’re happy to let through and give it permission to approve them. The latter two arrived in beta.

Here’s a little pile of work I’d like to try on that last one.

| Proposed change                              | Lines changed | Potential risk |
| -------------------------------------------- | ------------- | -------------- |
| Rewrite an introductory tutorial             | 180           | Low            |
| Change a retention period from 30 to 90 days | 1             | High           |
| Correct a heading typo                       | 1             | Low            |
| Change an authentication prerequisite        | 3             | High           |

I’d start by writing down what the team means by routine. I’d be especially particular about changes to numbers.

```
documentation_policy:
  automatic_approval:
    allowed:
      - spelling
      - formatting
      - verified_link_repair

  human_review_required:
    - security_claims
    - permission_requirements
    - product_limits
    - contractual_commitments
    - destructive_operations
    - compliance_statements
```

Then I’d go looking for some truly dreadful edits that were approved in the past. They’d make a lovely collection of test cases for the next time somebody changes those instructions.

GitHub runs a popular meeting place for software projects. Its [Copilot Evals project](https://github.com/github/evals) lets developers save tests for customized assistants, run them locally, and compare results across editions. I’d put our little 9 in there twice. Once it’s a correction to a manual that’s fallen behind the software. Once it’s a promise the software can’t possibly keep.

## Three votes for the wrong answer

Suppose the person who wrote the original 30-day rule left the company. The team has since moved the setting into a different piece of software. A perfectly respectable old specification still turns up first in search.

Here’s what can happen when we send several machines off to investigate.

![An agent proposes documentation, a reviewer investigates, an agent repairs defects, policy evaluates eligibility, and the approved revision is published.](./assets/2026-11-30-automated-workflow.svg)

There’s a name for what happens when the same bad lead spoils several otherwise careful investigations. It’s called [correlated error](#margin-note-correlation).

I’d send one reviewer to the settings on the live service. I’d ask another for the logs from the last cleanup. Now I’m interested in the vote.

![Three agents share one obsolete specification in correlated verification. Complementary verification compares the API contract, source code, and runtime tests.](./assets/2026-11-30-verification.svg)

Spotify built [Backstage](https://backstage.io/docs/) to help its engineers find their way around the company’s software. A team can give a service an entry in a catalogue, name its owners, and link the manuals that go with it. What I’d most like to find in that entry is a way to get from the abandoned specification to the people currently in charge of the cleanup job.

![One knowledge source can have many documents. Each document can have many revisions, and each revision can have many retrieval events.](./assets/2026-11-30-document-provenance-model.svg)

[Open the full-size document provenance model](./assets/2026-11-30-document-provenance-model.svg)

## The machine with the filing cabinet key

On November 19, [GitHub](https://github.blog/changelog/2026-11-19-s3-audit-log-streaming-with-openid-connect-expands-to-ghe-com/) expanded the way eligible enterprise customers with data residency can send their audit records to Amazon’s S3 storage service. The software doing the filing can use OpenID Connect to identify itself and get temporary credentials. I like being able to retire a permanent key. I’d also want to know which drawers the new one opens.

![Automation obtains an identity token from an identity provider. A trust policy validates the claims before temporary scoped credentials allow an operation and audit record.](./assets/2026-11-30-workload-identity.svg)

I’d keep a little publishing receipt alongside our correction. Six months down the line someone may well ask which robot put the 9 there.

```
interface PublicationEvent {
  documentRevisionId: string;

  initiatedBy: string;
  executedBy: string;
  approvedBy: string;

  evidenceIds: string[];

  publishedAt: string;
  commitSha: string;
}
```

And I’d give the page room to say when it last checked. Watch what happens if we store our verdict next to the dates that produced it.

```
interface Evidence {
  verifiedAt: string;
  expiresAt: string;
  isExpired: boolean;
}
```

Midnight arrives. Who’s going to change the verdict? Here’s another arrangement. Save the dates and let the program calculate the answer whenever someone asks.

```
interface Evidence {
  verifiedAt: string | null;
  expiresAt: string | null;
}

function getEvidenceStatus(
  evidence: Evidence,
  now: Date
): "current" | "expired" | "unknown" {
  if (!evidence.verifiedAt || !evidence.expiresAt) {
    return "unknown";
  }

  const verified = Date.parse(evidence.verifiedAt);
  const expiry = Date.parse(evidence.expiresAt);

  if (
    !Number.isFinite(verified) ||
    !Number.isFinite(expiry) ||
    verified > now.getTime() ||
    expiry < verified
  ) {
    return "unknown";
  }

  return now.getTime() >= expiry
    ? "expired"
    : "current";
}
```

[React](https://react.dev/learn/choosing-the-state-structure), a library for building interactive pages, can do that calculation as it draws the result. For a page someone leaves open overnight I’d arrange for a clock to give it a nudge too.

```
function EvidenceStatus({
  evidence,
  now
}: {
  evidence: Evidence;
  now: Date;
}) {
  const status = getEvidenceStatus(evidence, now);

  return (
    <section aria-label="Evidence validity">
      <p>Verified: {evidence.verifiedAt ?? "Unknown"}</p>
      <p>Expires: {evidence.expiresAt ?? "Unknown"}</p>
      <p>Status: {status}</p>
    </section>
  );
}
```

Try setting the clock on either side of the expiry date in this example.

![The record was verified November 1 and expires November 25. With a simulated date of November 20 and a verification record available, the result is Current.](./assets/2026-11-30-derived-evidence-status-snapshot.png)

[Open the full-size derived-evidence-status snapshot](./assets/2026-11-30-derived-evidence-status-snapshot.png)

## About that Delete button

Here’s the entire description a piece of software might find for an operation it’s considering on a customer’s behalf.

```
deleteWorkspace

Deletes the specified workspace.
```

I have a few follow-up questions. I’d like answers before the program gets anywhere near my workspace.

```
operation: deleteWorkspace

description: >
  Permanently deletes a workspace and its
  associated resources.

required_permission: workspace.delete

side_effects:
  - removes workspace
  - removes associated resources

reversible: false

confirmation_required: true
```

[OpenAPI](https://spec.openapis.org/oas/latest.html) lets a team describe the requests a service accepts. The [Model Context Protocol](https://modelcontextprotocol.io/specification) gives an assistant a way to discover tools and call them. The little worksheet above is what I’d take to the people deciding which of those tools the assistant should be allowed to use. I’d start by circling the word “permanently.”

## An hour before closing

Here’s a small review desk to build in [TypeScript](#margin-note-typescript). Feed it an edit, the results of the tests, and the decision of the person who checked the evidence. A spelling correction gets first crack at the express lane.

![A low-risk spelling or formatting change with verified evidence and passing automated validation is eligible for automatic approval under the illustrative policy.](./assets/2026-11-30-documentation-review-gate-snapshot.png)

[Open the full-size Documentation Review Gate snapshot](./assets/2026-11-30-documentation-review-gate-snapshot.png)

```
type ChangeType =
  | "formatting"
  | "link"
  | "security"
  | "permission"
  | "limit"
  | "deletion";

interface DocumentationChange {
  type: ChangeType;
  evidenceVerified: boolean;
  testsPassed: boolean;
  humanApproved: boolean;
}

function requiresHumanReview(
  type: ChangeType
): boolean {
  return [
    "security",
    "permission",
    "limit",
    "deletion"
  ].includes(type);
}

function canPublish(
  change: DocumentationChange
): boolean {
  if (!change.evidenceVerified) return false;
  if (!change.testsPassed) return false;

  if (requiresHumanReview(change.type)) {
    return change.humanApproved;
  }

  return true;
}
```

I’d spend the first half hour trying every kind of change in that list. For the second half I’d take a closer look at who supplies the [change type](#margin-note-change-type).

Try filing the extra 60 days under formatting. See how quickly you can get it through.

Then take the word “days” out of the manual and replace it with “business days.”

I’d quite like to know what time that computer wakes up on Saturday.
