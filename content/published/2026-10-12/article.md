---
status: published
date: 2026-10-12
title: The Evidence Was Missing, Not the Work
summary: This week, two unrelated software failures exposed a problem that documentation engineers are going to spend a great deal of time solving: the difference between what a system knows, what it can prove, and what it…
tags: ["Governance", "Verification"]
description: Why documentation teams need evidence they can verify across the knowledge pipeline, from agent telemetry to developer portal migrations and compliance.
---

*This week, two unrelated software failures exposed a problem that documentation engineers are going to spend a great deal of time solving: the difference between what a system knows, what it can prove, and what it actually tells people.*

Something rather interesting happened in enterprise software this week.

On October 6, [GitHub](https://github.com) disclosed that some of its Copilot usage metrics had been undercounting agent activity. The agents were working. Developers were using them. But changes in how IDE sessions identified themselves meant that some activity never appeared correctly in enterprise reports. Some was incorrectly attributed to Copilot CLI, and some was omitted altogether. The historical gaps cannot be reconstructed. [The GitHub Blog](https://github.blog/changelog/2026-10-06-update-your-ide-to-restore-agent-activity-in-copilot-usage-metrics)

Meanwhile, [Drata](https://drata.com) spent October 5–9 resolving an issue in which certain exported compliance-policy PDFs were missing their version-history pages.

The underlying policies were intact. The version histories existed in the application. The content was accurate. But the exported artifacts were missing the information that established who had approved the policy, when it had changed, and which version was being presented. Customers who had already shared affected PDFs with auditors were advised to download them again. [Drata Status](https://status.drata.com/incidents/vhgmrrkfl82p)

These incidents were not caused by the same technology.

One involved telemetry attribution. The other involved document generation.

But they reveal the same architectural weakness.

**A system can contain correct information and still produce an incorrect representation of reality.**

That distinction is becoming extraordinarily important as documentation platforms evolve from publishing tools into knowledge infrastructure.

And I think it gives us a more precise way to understand what documentation engineering is actually becoming.

## 1. The next documentation problem is the integrity of the entire knowledge pipeline

Traditional technical writing focuses heavily on source accuracy.

We investigate how something works, establish the correct explanation, and publish it.

Docs-as-code added a useful engineering layer. We could version that explanation, review changes, run tests, and reproduce the published website.

But both approaches can leave a dangerous assumption unexamined.

We assume that once the underlying information is correct, the systems delivering it will preserve that correctness.

Drata's incident demonstrates why that assumption is insufficient.

Consider a policy-management system containing this record:

```text
POLICY: Information Security

Version: 4.2
Owner: Security Operations
Approved by: Chief Information Security Officer
Approval date: September 14, 2026

Status: Published
```

The system also contains the policy's complete revision history.

An auditor requests a PDF.

The export process produces the current policy text but omits the version-history appendix.

What has failed?

Not necessarily the policy.

Not necessarily the database.

Not necessarily the approval process.

The failure occurred during the transformation from authoritative system data into a distributable artifact.

That matters because the PDF is not simply another visual representation of the same information.

It is the evidence package being handed to someone outside the system.

The receiving auditor cannot infer the missing approval history merely because it exists somewhere in the application.

The export has lost part of the knowledge required to interpret the document's authority.

We can model the problem as:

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

This is a form of **representation integrity failure**.

The data was correct at its source, but the representation did not preserve all the information necessary for its intended use.

Now look at GitHub's telemetry problem through the same lens.

The underlying agent activity occurred.

But the reporting system depended on identifying the IDE from which each session originated. When some sessions moved to the Copilot SDK, that identifying information was no longer supplied correctly.

The resulting metrics were incomplete.

GitHub explained that the missing activity could not be backfilled because the necessary attribution data had never been captured. The fix is available in VS Code 1.139.0, with other IDE updates expected through November. [The GitHub Blog](https://github.blog/changelog/2026-10-06-update-your-ide-to-restore-agent-activity-in-copilot-usage-metrics)

This is an important difference from Drata's incident.

Drata could regenerate the missing artifact from surviving authoritative information.

GitHub could not fully reconstruct the missing historical measurements.

The distinction is between **information that exists but was omitted** and **information that was never adequately recorded**.

Both can produce a misleading report, but they require different recovery strategies.

For documentation engineering, this suggests a useful model:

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

A document can pass the first test and fail the other three.

That is why I think documentation QA is going to expand beyond checking whether a page builds or whether a link resolves.

Increasingly, we need to verify whether important knowledge survives every transformation between its source and its consumer.

### What this changes in docs-as-code

Suppose an organization generates customer-facing security documentation from structured records.

A conventional pipeline might verify that the generated Markdown is syntactically valid.

A stronger pipeline would verify that the generated artifact preserves required relationships.

If a policy must contain its owner, approval date, current version, and revision history, the test should inspect the exported artifact, not merely the underlying record.

This is the difference between testing the source and testing the output.

And it creates an interesting opportunity for technical writers learning programming.

You can write tests about **meaningful completeness**.

Not just:

```js
expect(pdf).toExist();
```

but conceptually:

```js
expect(exportedPolicy.version).toBe(sourcePolicy.version);

expect(exportedPolicy.approvalHistory)
  .toEqual(sourcePolicy.approvalHistory);

expect(exportedPolicy.owner)
  .toBe(sourcePolicy.owner);
```

The exact implementation depends on the export format.

The principle is much more important than the syntax.

**A successful export is not necessarily a complete export.**

That is the sort of distinction an experienced technical writer recognizes immediately, but programming gives us a way to enforce it.

---

## 2. Agent observability is growing up, and its first lesson is that telemetry can lie

The GitHub metrics incident deserves a closer look because it exposes a weakness in the emerging field of documentation observability.

For several months, we've been discussing the possibility of measuring how agents retrieve documentation, which knowledge they use, and what happens afterward.

That remains promising.

But telemetry is not a direct window into reality.

It is another representation of reality.

And representations have failure modes.

GitHub's October 6 explanation distinguishes client-side telemetry from server-side activity data.

Server-side systems can reliably observe that requests occurred. But they cannot necessarily observe what happened inside the developer's editor.

Detailed measurements, such as lines of code added by an agent or accepted suggestions, depend on information sent by the IDE.

If that information is missing, the server cannot simply infer it afterward. [The GitHub Blog](https://github.blog/changelog/2026-10-06-update-your-ide-to-restore-agent-activity-in-copilot-usage-metrics)

This has a direct parallel in documentation analytics.

Imagine a developer portal reporting:

```text
Agent documentation retrievals

August:       14,200
September:    11,400
October:       7,100
```

The obvious interpretation is that agents are using the documentation less frequently.

But several other explanations are possible.

Perhaps a new agent client retrieves the same information through an MCP server rather than ordinary HTTP requests.

Perhaps the platform changed how requests are classified.

Perhaps a caching layer now serves information without contacting the documentation server.

Perhaps an SDK update stopped attaching the expected client identifier.

Perhaps the documentation has become easier to retrieve, so fewer requests are necessary to complete the same task.

Those are fundamentally different situations.

One indicates declining usage.

Another indicates changing infrastructure.

Another might indicate an improvement.

If a documentation team treats every measurement as an unquestionable fact, it can make very confident decisions about completely imaginary trends.

This suggests that documentation observability needs its own observability.

A metric should ideally carry information about how it was collected.

For example:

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

The interesting field here is `completeness`.

A dashboard displaying 7,100 retrievals should not necessarily imply that exactly 7,100 retrievals occurred.

It might mean:

> We observed 7,100 retrievals through the instrumentation currently available.

Those are different claims.

One describes reality.

The other describes evidence.

### The deeper knowledge-management lesson

I think this is where documentation engineering begins to intersect with epistemology in a surprisingly practical way.

A knowledge system needs to distinguish:

**What happened?**

**What did we observe?**

**What can we establish from those observations?**

**What remains unknown?**

These questions are familiar in scientific research, security investigations, and distributed systems.

They are less familiar in traditional documentation publishing, where the finished page often presents information without exposing the evidence chain underneath it.

As documentation systems become more dynamic, that distinction becomes increasingly important.

A healthy dashboard should be capable of displaying:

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

That is a better representation of knowledge than a perfectly polished chart displaying a misleading downward trend.

It also reinforces something I keep returning to in these briefings:

**Unknown is a legitimate system state.**

It is not a failure to be hidden.

It is information that should be preserved.

---

## 3. Developer portals are becoming easier to maintain because migration knowledge is becoming executable

One of the more useful developments for documentation engineers came from Backstage.

On October 2, the project announced official codemod recipes for upgrading Backstage applications. These recipes are published through the Codemod Registry and the Backstage codemods repository.

The existing upgrade process already handled package-version changes and provided guidance about changes to application scaffolding. The new recipes address another category of work: modifying existing plugin code to accommodate changes in imports, configuration, components, and deprecated interfaces. [Backstage](https://backstage.io/blog/2026/10/02/automating-backstage-upgrades-with-codemods)

This is more significant than it initially appears.

An internal developer portal is not a static documentation site.

It is an application containing integrations, service catalogs, ownership records, deployment information, documentation, and potentially agent-facing actions.

That means the portal itself has a software lifecycle.

It acquires dependencies.

Its frameworks change.

Components become deprecated.

Configuration conventions evolve.

Eventually, somebody must migrate it.

Historically, migration documentation often looks like:

> Replace the old component with the new component, update these imports, and modify the configuration as shown.

That is perfectly reasonable when the migration affects three files.

It becomes painful when the same transformation must be applied across hundreds of components.

A codemod turns a documented transformation into executable logic.

Instead of requiring every developer to interpret a migration instruction independently, the project supplies a program that performs the mechanical transformation.

Backstage's recommended workflow includes updating packages, consulting its Upgrade Helper, running the appropriate versioned codemod recipe, and reviewing any remaining manual work.

The codemods support dry runs and can leave markers identifying changes that still require attention. [Backstage](https://backstage.io/blog/2026/10/02/automating-backstage-upgrades-with-codemods)

Conceptually:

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

This is a particularly interesting evolution of technical documentation.

The migration guide explains the change.

The codemod implements the repeatable portion of the change.

The remaining documentation explains the exceptions.

That is a much healthier division of labour than making developers repeatedly execute a long sequence of manual substitutions.

### Why this matters for a technical writer learning programming

A codemod is a small program that transforms source code according to known rules.

It can be built using an abstract syntax tree, which represents the structure of source code rather than treating it as an undifferentiated string.

For example, imagine a deprecated React component:

```jsx
<OldStatusBadge status="active" />
```

A migration might require:

```jsx
<ServiceStatus state="active" />
```

A naive text replacement can change the component name.

But a proper source transformation can understand that `OldStatusBadge` is a JSX element, update its import, rename its prop, and preserve unrelated code.

That is an important distinction.

Text substitution operates on characters.

A codemod operates on program structure.

This is the same progression we have been discussing in documentation:

```text
Unstructured text
       ↓
Recognized structure
       ↓
Mechanical transformation
       ↓
Validation
```

It also suggests a useful future for documentation migrations.

Imagine changing a documentation schema from:

```yaml
lastUpdated: 2026-10-01
```

to:

```yaml
verification:
  date: 2026-10-01
  method: manual
```

A documentation codemod could update hundreds of Markdown frontmatter records automatically.

The transformation would not prove that the content was verified on that date.

But it could migrate the structure consistently while preserving the existing value.

That is a very good example of using automation for the work it can perform reliably without pretending it can supply missing meaning.

---

## 4. The next generation of documentation feedback comes from the agents consuming it

Another development worth watching is the evolution of [Redocly](https://redocly.com)'s documentation MCP server.

Its current documentation describes a `submit-feedback` tool that agents can use when a page they relied upon is incorrect, outdated, confusing, or incomplete.

The resulting report appears in Redocly's feedback interface with information identifying the page, the agent, and the feature involved. Agents can report only pages they are authorized to access. [Redocly](https://redocly.com/docs/realm/customization/mcp-server)

This is an important architectural step.

Traditional documentation feedback usually requires a human to recognize a problem and take the additional step of reporting it.

That creates substantial friction.

A developer might discover that an API example is wrong, correct the request locally, and continue working.

The documentation team may never learn what happened.

An agent working through the same procedure could potentially identify the failure and submit a structured report as part of its workflow.

The important word is *potentially*.

An agent's conclusion that documentation is wrong is not necessarily correct.

The product might be misconfigured.

The agent might have misunderstood the procedure.

The documentation might describe a different version.

The user might lack the required permission.

That means agent feedback should enter the knowledge system as an observation, not an authoritative correction.

A useful record might look like:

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

Notice that `reportedBy` and `status` are separate fields.

An agent reporting a problem does not make the problem confirmed.

Likewise, dismissing the report does not mean the agent acted improperly. It may have encountered a legitimate ambiguity that still deserves investigation.

This is how a knowledge system can benefit from automated readers without surrendering editorial authority to them.

### The security boundary is becoming explicit

GitHub's October 7 release of local sandboxing for Copilot provides an important complement to this development.

Local sandboxing is now generally available in Copilot CLI, the Copilot app, and supported VS Code agent sessions. It uses operating-system controls to restrict agent-executed commands, including their access to files, networks, credentials, and other local capabilities.

Enterprise administrators can enforce sandbox policies that developers cannot weaken. [The GitHub Blog](https://github.blog/changelog/2026-10-07-local-sandboxing-for-github-copilot-now-generally-available)

This matters because an agent that can read documentation and report problems is one kind of actor.

An agent that can execute the documented commands is another.

Suppose a documentation agent is investigating an outdated installation guide.

It may need permission to:

```text
Read documentation
Read package configuration
Run a local build
Inspect errors
Create a documentation issue
```

It probably does not need permission to:

```text
Read unrelated personal files
Access production credentials
Modify arbitrary repositories
Contact unrestricted network destinations
```

The sandbox allows some of those boundaries to be enforced outside the model's instructions.

That distinction is essential.

A prompt can ask an agent to behave carefully.

A sandbox can restrict what its tools are capable of doing.

Those are different controls.

For documentation engineering, the practical implication is that AI-assisted verification should be designed around narrowly scoped capabilities.

A documentation-testing agent should not automatically inherit every permission available to the developer running it.

The principle is familiar from security engineering:

**Grant the minimum capability required to perform the task.**

Applied to documentation, that means the agent may be allowed to test an example without being allowed to deploy it.

---

## 5. Trust documentation is discovering that continuous monitoring and continuous evidence are not the same thing

On October 8, Drata published an analysis of its integration with [Aikido Security](https://www.aikido.dev).

The central argument is that organizations have become better at continuously monitoring security controls while still collecting some of the evidence supporting those controls on a much slower schedule.

A vulnerability-management dashboard might update daily.

The penetration-test report supporting a compliance claim might be eight months old.

Drata and Aikido describe an integration in which vulnerability findings flow into compliance evidence automatically, reducing the need for manual exports. Their discussion also emphasizes on-demand penetration testing and the importance of keeping evidence current. These are vendor-described capabilities and benefits, rather than an independent evaluation of the products. [Drata](https://drata.com/blog/partner-pov-aikido-security)

The architectural distinction is important regardless of vendor.

Consider a security control:

> Production applications undergo regular vulnerability assessment.

A compliance system might display:

```text
CONTROL STATUS: PASS
```

But what does that mean?

Perhaps the vulnerability scanner is enabled.

Perhaps the last scan completed successfully.

Perhaps the latest results were reviewed.

Perhaps a penetration test was completed within the required period.

Those are different assertions.

A mature system should be able to represent the evidence behind each one.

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

Now imagine the scanner stops reporting.

The control may not immediately become false.

But the evidence supporting its current status has changed.

That should produce a meaningful state transition:

```text
VERIFIED
    ↓
Evidence becomes outdated
    ↓
STALE
```

Or perhaps:

```text
VERIFIED
    ↓
Evidence collection fails
    ↓
UNKNOWN
```

Neither transition should be silently interpreted as success.

This is the connection between trust documentation and the GitHub telemetry incident.

Both involve the danger of treating missing observations as meaningful observations.

If a system stops reporting vulnerabilities, that does not establish that vulnerabilities have disappeared.

If a system stops counting agent activity, that does not establish that developers have stopped using agents.

If a PDF omits its approval history, that does not establish that the policy was never approved.

**The absence of evidence and evidence of absence are not interchangeable.**

This is one of the most important principles to encode in any documentation or compliance system.

---

## 6. React's most useful contribution this week is the accessibility tree

There was no new major React release this week. React 19.3, released September 9, remains the latest major framework update, introducing stable View Transitions and Fragment Refs, among other features. [React](https://react.dev/blog/2026/09/09/react-19-3)

But an October 8 GitHub accessibility improvement offers a better practical lesson than another framework API.

GitHub updated issue and pull-request timelines so screen readers can navigate them as lists.

Assistive technology can now announce the number of timeline events, the current position, and newly loaded events. Previously, additional timeline content could appear without a corresponding announcement. [The GitHub Blog](https://github.blog/changelog/2026-10-08-screen-readers-can-navigate-timelines-as-lists)

Visually, the interface remains essentially the same.

Semantically, it has become more informative.

That distinction is fundamental to frontend engineering.

A browser interface has more than one representation.

There is the visual interface that sighted users see.

There is the DOM structure that the browser maintains.

And there is the accessibility tree through which assistive technologies understand the interface's semantics.

A React component can look perfectly reasonable while producing a poor accessibility experience.

Consider a timeline containing 50 events.

Visually, each event might be displayed as a card.

But if the cards are merely unrelated `<div>` elements, a screen reader may not communicate that they form a sequence.

If they are represented as a list, the user gains information about structure and position.

The component is no longer merely displaying events.

It is explaining their relationship.

That is an information-architecture decision.

### Why this matters for documentation portals

Documentation interfaces contain many structured sequences:

Procedures have steps.

API references have parameter groups.

Changelogs have chronological entries.

Search results have relevance order.

Audit histories have events and transitions.

A component should preserve those relationships in its semantic structure.

For example:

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

This is not especially sophisticated React.

That is precisely the point.

The important engineering decision is not the complexity of the component.

It is choosing a representation that communicates the underlying structure correctly.

This also connects back to AI and agent systems.

A machine consuming structured information benefits when relationships are explicit rather than implied by visual placement.

Accessibility semantics and machine-readable documentation are not identical problems, but they share an important design principle:

**Meaning should survive changes in presentation.**

That principle applies to HTML, Markdown, JSON, PDF, API responses, and agent tool descriptions.

---

# What I would build this week: a Knowledge Evidence Monitor

I would resist the temptation to build another full documentation portal.

There is a much smaller and more interesting project hiding in this week's news.

Build a React application that distinguishes **the state of a claim from the state of the evidence supporting it**.

Start with a fictional B2B product and three claims.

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

Then represent the evidence separately.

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

Now add a third layer: delivery artifacts.

```js
const artifacts = [
  {
    claimId: "CLAIM-002",
    format: "pdf",
    includesApprovalHistory: false
  }
];
```

Your application should not collapse these records into one simplistic status.

It should explain the relationships.

For example:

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

This is an excellent exercise because it forces you to model distinctions that prose can easily conceal.

A document's source may be verified while its export is incomplete.

A metric may be correctly calculated from incomplete observations.

A claim may be true while the evidence supporting it has become stale.

Those are not edge cases.

They are normal conditions in complex information systems.

### The programming lesson: derived state should explain, not obscure

This is where React becomes genuinely useful.

You could write a function:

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

The function is deliberately simple.

It does not attempt to determine whether the underlying claim is objectively true.

It determines what the available evidence establishes under a defined rule.

That is an important separation of concerns.

The data describes observations.

The logic interprets those observations.

The component presents the interpretation.

```text
OBSERVATION
     ↓
INTERPRETATION
     ↓
PRESENTATION
```

If the rules change, you update the interpretation.

If the evidence changes, the result changes.

If the UI changes, the underlying meaning remains intact.

This is the same architectural discipline that makes good documentation systems maintainable.

And it is a much stronger portfolio demonstration than another collection of styled cards.

You would be showing that you understand how to model uncertainty, preserve evidence, and prevent a user interface from claiming more than the data supports.

That is a valuable skill in documentation engineering, compliance systems, analytics platforms, and AI governance.

---

# The larger pattern: documentation engineering is becoming evidence engineering

I think this week's developments sharpen the career direction considerably.

GitHub's telemetry incident demonstrates that observing activity and accurately representing activity are different problems.

Drata's PDF incident demonstrates that authoritative information can lose essential context during export.

Backstage's codemods demonstrate how migration knowledge can become executable without eliminating the need for human interpretation.

Redocly's MCP feedback capability shows how automated consumers can contribute observations about documentation quality.

GitHub's sandboxing makes it possible to constrain what those consumers can do while investigating problems.

Drata's continuous-evidence discussion illustrates why monitoring a control and maintaining current proof of that control are separate responsibilities.

And GitHub's accessibility improvements reinforce the importance of preserving information structure across different interfaces.

These developments point toward a common architecture:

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

The interesting part is that every arrow represents a potential loss of meaning.

Source data may be incomplete.

Observations may be missing.

Evidence may be stale.

Interpretations may be incorrect.

Documentation may omit necessary context.

Agents may retrieve the wrong version.

Exports may discard approval history.

Feedback may be mistaken.

A sophisticated knowledge system does not pretend these failures are impossible.

It makes them detectable.

And that brings me to the most important distinction I would carry forward from this week.

**A technical writer is concerned with whether a statement accurately explains a system.**

**A documentation engineer is additionally concerned with whether the machinery producing, validating, distributing, and maintaining that statement can be trusted.**

The two disciplines share the same intellectual foundation.

Both require understanding what is true, what is known, what is uncertain, and what the reader needs to understand.

Programming adds the ability to represent those relationships explicitly and test whether they survive change.

That is why learning TypeScript, React, APIs, Git, databases, and automated testing fits together so naturally with technical writing.

You are not collecting unrelated technical skills.

You are acquiring the tools to build a system that can explain what it knows, where that knowledge came from, and where its confidence ends.

And increasingly, that is exactly what trustworthy B2B software needs.

**My priority for this week: learn to model evidence separately from conclusions.** It is a small programming concept with enormous consequences for documentation, compliance, analytics, and AI systems.

The best knowledge system is not the one that always displays a green checkmark.

It is the one that knows when the checkmark is no longer justified. 🔬
