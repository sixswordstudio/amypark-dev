---
status: published
date: 2026-12-07
title: November had a remarkably good December
summary: A number lingered on a screen for a few seconds too long. A privacy policy can pull off the same trick for nearly two weeks.
tags: ["AI Agents", "Retrieval", "Verification"]
description: A number lingered on a screen for a few seconds too long. A privacy policy can pull off the same trick for nearly two weeks.
---

In our imaginary marketing department, December is off to a flying start. It’s barely breakfast on the first and the developer website has already handled 4,820 requests from AI agents. We did exactly that much business in the whole of November.

Exactly.

On December 3, [Redocly](https://redocly.com/docs/platform/changelog) fixed a small timing problem in the reports it gives people who run developer websites. Pick a new reporting period and the old figures could sit there under their handsome new label while the computer went looking for the right ones. There was nothing on the screen to suggest it was still looking.

I made up the 4,820. I’d be willing to bet quite a few screenshots of dashboards get taken in that little interval.

## The new arrivals

Redocly had good reason to tinker with the reports. That same day it gave visitors three separate entrances to the statistics department. You can look at the people who came by, the bots that crawled the place, and the AI agents that turned up with an errand.

Mintlify hosts technical manuals for software companies. Here’s a December snapshot from its [traffic counter](https://www.mintlify.com/data).

![Mintlify traffic snapshot showing 123.09 million agent requests and 25.08 million human visits, with agents accounting for 83.07 percent of the combined measurements.](./assets/2026-12-07-machine-readership.png)

[Open the full-size Mintlify traffic chart](./assets/2026-12-07-machine-readership.png)

That enormous 83.07 percent makes me want to follow one of those visitors around. A human visit gets one tick on this particular counter. A program that asks for 12 different pages can put a dozen ticks in the other column while the very same human waits for it to come back with an answer.

Say I’m trying to sign in and I give an assistant the error number. I’d be delighted if it could go straight to the one paragraph in the reference that explains it. If it reads the authentication guide 40 times in quick succession I have some concerns.

Here’s a fictional pair of pages I’d like to investigate.

| Measurement                | Authentication guide | Error reference |
| -------------------------- | -------------------- | --------------- |
| Human visits               | 1,200                | 180             |
| Agent requests             | 300                  | 8,000           |
| Confirmed task completions | Unknown              | Unknown         |

![The developer task leads to documentation retrieval, an answer or proposed action, an execution result, and the task outcome.](./assets/2026-12-07-task-outcome.svg)

## How old is Wednesday?

Drata helps companies answer the questions customers ask before they’ll entrust them with their data. On December 2 it gave the people running a SafeBase trust centre a convenient way to feed [public web pages](https://drata.com/updates/add-webpages-to-the-trust-library) into the library its AI uses to answer questions.

I’d start with the privacy policy. There’s probably a lawyer somewhere who’s quite particular about the wording of that page. It would be lovely to let them carry on maintaining a single copy.

SafeBase takes a snapshot when it [synchronizes](#margin-note-sync). It goes back every 14 days. An editor can send it back sooner.

Now let the lawyer change the policy on December 3. The library was here yesterday.

![Five days after synchronization, the public website is on Revision 2 while the Trust Library copy is on Revision 1. Manual refresh is unchecked and Refresh succeeds is checked.](./assets/2026-12-07-synchronization-lag-snapshot.png)

[Open the full-size synchronization-lag snapshot](./assets/2026-12-07-synchronization-lag-snapshot.png)

Five days in, a prospective customer can get two beautifully worded answers about how long the company keeps their data. Both can have the company logo at the top.

Here’s what I’d keep beside that copy. I’m particularly fond of the two separate dates for the last time we tried to get the page and the last time we actually got it.

```
interface WebKnowledgeSource {
  id: string;
  url: string;
  ownerId: string;

  lastAttemptAt: string | null;
  lastSuccessAt: string | null;

  contentHash: string | null;

  syncStatus:
    | "pending"
    | "successful"
    | "failed";

  maximumAgeHours: number;
}
```

## Putting November back where it belongs

I’d like to try a little reproduction of the dashboard problem in React, a library for building interfaces out of parts that can update independently. These two lines let me change the month and the number separately.

```
const [period, setPeriod] = useState("November");
const [count, setCount] = useState(4820);
const [loading, setLoading] = useState(false);
```

Pick December and I can give November’s number a whole new career. Let’s have the [server](#margin-note-server) put the month it counted right on the parcel.

```
interface AnalyticsResponse {
  period: string;
  count: number;
  generatedAt: string;
}
```

Now the part of the page that displays the answer can check the label before it opens the box.

```
function AnalyticsCount({
  selectedPeriod,
  response
}: {
  selectedPeriod: string;
  response: AnalyticsResponse | null;
}) {
  if (
    !response ||
    response.period !== selectedPeriod
  ) {
    return <p role="status">Loading analytics…</p>;
  }

  return (
    <section>
      <h2>{response.period}</h2>
      <p>{response.count.toLocaleString()}</p>
    </section>
  );
}
```

The [React team](https://react.dev/learn/choosing-the-state-structure) has a good guide to spotting these awkward pairings. A library called [TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/query-keys) puts the month to work in the [query key](#margin-note-query-key) so we can even keep the old figures handy for the trip back.

## The other 20

Drata also opened its [executive dashboard](https://drata.com/updates/executive-dashboard-is-now-in-open-beta) to enterprise customers in beta on December 1. I’d like to bring along a fictional report for its first board meeting.

![Fictional dashboard showing 92 passing and 8 nonpassing controls out of 100 assessed, 20 unassessed controls, and 3 critical unresolved findings.](./assets/2026-12-07-executive-compliance-dashboard.png)

[Open the full-size executive compliance dashboard chart](./assets/2026-12-07-executive-compliance-dashboard.png)

Ninety-two percent passed. There are 100 checks in the calculation and another 20 waiting to be assessed. I’d be interested to see how far into the meeting we get before somebody asks about the three critical findings.

Here’s my proposal for keeping the arithmetic attached to the sentence that makes it into the minutes.

```
interface ReportClaim {
  id: string;
  statement: string;

  metricIds: string[];
  calculationId: string;

  reportingPeriod: string;
  generatedAt: string;

  limitations: string[];
}
```

The people who publish the manual get a similar opportunity courtesy of [GitHub](https://blog.github.com/changelog/). Its new code coverage preview shows which parts of a program the tests exercised. I’d quite like a report on how many of the commands in our guide somebody ran this week. Even 60 percent would give me a useful list for Friday afternoon.

| Validation layer      | What it establishes                               |
| --------------------- | ------------------------------------------------- |
| Markdown linting      | Content conforms to formatting rules              |
| Link checking         | Referenced destinations respond as expected       |
| Type checking         | Supported code examples satisfy type constraints  |
| Integration testing   | Selected documented operations behave as expected |
| Dependency scanning   | Known dependency risks are identified             |
| Accessibility testing | Selected accessibility requirements are satisfied |
| Authorization testing | Protected resources reject unauthorized access    |

GitHub also added dependency and licence scans to Copilot review and announced changes to expiring user credentials for new apps and to authentication between servers. There’s plenty of software to keep an eye on behind a help page.

And plenty of people. Redocly fixed cases where a change to someone’s membership could be attributed to the person whose membership changed. It also corrected the credit on automated reviews and a curious case of a page looking reviewed in another project with the same branch name.

I imagine there are quite a few branches out there called update-authentication. Here’s how to give them a collision.

```
-- Insufficient scope
PRIMARY KEY (branch_name, page_id)
```

Here’s a much better mailing address for a checkmark. The [revision identifier](#margin-note-revision) is my favourite part.

```
PRIMARY KEY (
    repository_id,
    pull_request_id,
    revision_sha,
    page_id,
    reviewer_id
)
```

## A clock for the library

Amazon spent the week at its re:Invent conference showing off the machinery behind AI applications, including Bedrock Gateway, Greenlight and Ergo. I keep coming back to what I’d want to know about a single answer travelling through a setup that elaborate.

For a 90-minute experiment, I’d build a little observatory with four web pages and a record of each visit the library made to collect them.

![Knowledge sources contain observed revisions and undergo synchronization attempts. Revisions supply retrieval events. The model lists fields, keys, and cardinalities.](./assets/2026-12-07-knowledge-freshness-observatory-model.png)

[Open the full-size Knowledge Freshness Observatory data model](./assets/2026-12-07-knowledge-freshness-observatory-model.png)

First give each copy a [hash](#margin-note-hash). Here’s the function.

```
import { createHash } from "node:crypto";

function hashContent(content: string): string {
  return createHash("sha256")
    .update(content, "utf8")
    .digest("hex");
}
```

Now stop the clock five days after the lawyer’s edit. Try a failed download as well as a successful one. I want to know which of those events our dashboard can tell apart.

```
type FreshnessStatus =
  | "synchronized"
  | "revision-mismatch"
  | "sync-failed"
  | "unknown";

interface SourceState {
  sourceHash: string | null;
  retrievedHash: string | null;
  lastSyncSucceeded: boolean | null;
}

function evaluateFreshness(
  state: SourceState
): FreshnessStatus {
  if (state.lastSyncSucceeded === false) {
    return "sync-failed";
  }

  if (
    state.lastSyncSucceeded !== true ||
    !state.sourceHash ||
    !state.retrievedHash
  ) {
    return "unknown";
  }

  return state.sourceHash === state.retrievedHash
    ? "synchronized"
    : "revision-mismatch";
}
```

Finally, give a visitor and an agent a turn at the same question. Here’s how I’d count the trips to the library.

```
SELECT
    consumer_type,
    COUNT(*) AS retrieval_count
FROM retrieval_event
GROUP BY consumer_type
ORDER BY retrieval_count DESC;
```

![An authoritative source becomes a versioned representation and synchronized knowledge, which a consumer interprets before making a decision or operation with an observed outcome.](./assets/2026-12-07-consumption-chain.svg)

I’d keep one little piece of November’s dashboard exactly as it was. I’d like to be able to go back to the morning of December 1 and see what the site told the person who took that screenshot.

They might have a meeting about it.
