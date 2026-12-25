---
status: published
date: 2026-12-14
title: Congratulations. You tested the wrong login.
summary: Two sign-in buttons, one green light and a small mystery for the machines that have volunteered to keep the help pages up to date.
tags: ["AI Agents", "Docs as Code", "Verification"]
description: Two sign-in buttons, one green light and a small mystery for the machines that have volunteered to keep the help pages up to date.
---

Imagine you’re in charge of getting a few thousand customers into a new website before Monday morning. You’ve got the company login working. You set up the customer login, select it, and click Test Connection.

Success.

I’d be feeling pretty good about the weekend.

On December 10, [Redocly](https://redocly.com/docs/platform/changelog) fixed a bug in the part of its developer portal where administrators set up single sign-on. Under certain circumstances the test ran against the first entry on the list. You could spend all afternoon making increasingly desperate adjustments to the second entry and getting excellent news about the first.

I’ve been thinking about what would happen if you gave an AI assistant a copy of the test results and asked it to update the setup guide.

## Two perfectly good names

An [identity provider](#margin-note-identity-provider) will often have a friendly name for the benefit of the people running the site and a rather less friendly one for the benefit of the database. Let’s call ours Corporate and Customer. Behind the scenes they’re idp_001 and idp_002.

Here’s an experiment in React, the library that lets a developer give each row of a settings page its own working button. Watch the name on the button and the address that gets the request when you press it.

```
interface IdentityProvider {
  id: string;
  name: string;
}

function ProviderTest({
  provider
}: {
  provider: IdentityProvider;
}) {
  async function testConnection() {
    await fetch(
      `/api/providers/${provider.id}/test`,
      { method: "POST" }
    );
  }

  return (
    <button onClick={testConnection}>
      Test {provider.name}
    </button>
  );
}
```

Both come from the same little bundle of information about the provider. Change the selection and the two travel together.

Now for a particularly satisfying line to put in the test suite.

```
expect(testConnection)
  .toHaveBeenCalledWith("idp_002");
```

That last digit would be very easy to leave out of a story about a successful connection. It’s also the entire reason we’re here.

## A Tuesday sort of feature

On the day that fix appeared, a company called Mintlify had some news for the people who write those setup guides. Mintlify builds the sites where developers go to figure out how to use other people’s software. Its [rebuilt platform](https://www.mintlify.com/blog/mintlify-v2) came with nine revamped themes, improvements to search and navigation, and a reported 34 percent improvement in loading speed. There’s a [visual tour here](https://recent.design/i/me1vq8t-mintlify).

I’m curious about what happens on a Tuesday afternoon when a developer quietly moves a button.

[Autopilot](https://www.mintlify.com/blog/autopilot-generally-available), now generally available on paid plans, can go looking for product changes on its own. It digs through connected sources, drafts an edit, and gets feedback from the proposals people accept or turn down.

![Traditional writer-led maintenance and proactive agent-led maintenance, with editorial feedback after publication](./assets/2026-12-14-reactive-vs-proactive.svg)

Suppose the developers finish the new button on Monday. On Tuesday they put it in production behind a [feature flag](#margin-note-feature-flag). On Wednesday the enterprise customers get it. Everybody else has to wait until January.

When would you like that screenshot to go up?

I’d be quite happy to have a draft waiting on Monday. Support will want their copy by Tuesday. Putting the picture in the public getting-started guide on Wednesday could keep the help desk busy for the rest of the year.

Here’s how I’d keep the dates straight. The first few lines give us a vocabulary for the stops along the way. The list of eligible plans tells us who’s along for the ride.

```
type FeatureState =
  | "in-development"
  | "merged"
  | "internal-preview"
  | "private-beta"
  | "public-beta"
  | "generally-available";

interface Feature {
  id: string;
  name: string;
  state: FeatureState;
  eligiblePlans: string[];
  documentationRequired: boolean;
}
```

There’s a little room for editorial judgement even in a rather punctual shop. Here’s my proposed timetable for the queue.

| Change category                 | Illustrative documentation target |
| ------------------------------- | --------------------------------- |
| Breaking API change             | Before release                    |
| Security advisory               | Coordinated with disclosure       |
| New generally available feature | At release                        |
| Minor interface adjustment      | Within five business days         |
| Low-risk editorial improvement  | Ordinary maintenance queue        |

In Mintlify’s [survey of 329 people](https://www.mintlify.com/state-of-knowledge/2026), 74 percent said AI drafted updates and people reviewed them. Another 9 percent let AI publish automatically. I’d love to know how many of those teams have a way to tell when the very last customer gets the button.

The same report describes how Sarah Deaton looks after the instructions for Claude Code, Anthropic’s coding assistant. Automation helps gather complaints, sort them, and get proposed fixes underway. One intriguing destination for a complaint is the product itself. Fix a sufficiently baffling error message and you can retire a whole troubleshooting article.

## A search with a body count of one

“Can I restore a deleted workspace?”

I’ve invented the question. The interesting part is what you’d do if it turned up a hundred times in your search logs. You’d probably want to know whether anyone had ever managed to restore one before you assigned somebody to write the instructions.

On December 7, Redocly expanded the reports it offers people running an MCP server. That’s a way for assistants to ask a site questions on a reader’s behalf. You can now separate out individual agents, look at unanswered searches alongside the pages and operations they consulted, and take a filtered spreadsheet away to investigate.

I’d keep the original wording. “How do I rotate my key?” and “Where did Rotate Key go?” could easily land in the same category. The second person sounds like they’ve been here before.

```
interface KnowledgeQuery {
  id: string;
  query: string;
  consumerType: "human" | "agent";
  productArea: string;
  retrievedDocumentIds: string[];
  outcome:
    | "answered"
    | "partially-answered"
    | "unanswered"
    | "unknown";
  occurredAt: string;
}
```

Here’s how I’d follow a group of those questions through an investigation. The questions get to keep their individual histories even if one change fixes the lot.

![A knowledge gap explains query events and receives proposed fixes, which undergo validation](./assets/2026-12-14-knowledge-gap-relationships.png)

## Six chances to get the example wrong

The people building these sites have some wonderful toys. [Mermaid](https://mermaid.ai/docs/getting-started/what-is-mermaid) draws a diagram from text. [Storybook](https://storybook.js.org/docs/get-started/browse-stories) lets you visit a working interface in different conditions. [Fern](https://buildwithfern.com/learn/docs/api-references/http-snippets) lets a reader pick the language for a sample request right there in the [API reference](https://images.openai.com/static-rsc-4/BU3njrH5u16BKSZMoew9GhVOsjc3uE1Qqe4iTo_ilDlT2v_FBxCKju5AGfswTJ84X8evsrGFyKh30TutrRM4GDDU8GX2RIpWGmBE6tw700P40JRyONm3dp_iJuT0q4TCMOmm41uwhLNsGUT8AtU7sYaWS6Nl1V3lvkxByYLcYh0?purpose=inline).

Give a visitor a choice of two ways to sign in and three programming languages and you’ve got six little programs to look after. I’d put the part that writes the examples somewhere I could run all six before opening a browser. [React](https://react.dev/learn/thinking-in-react) gets the menus.

```
type Authentication = "bearer" | "api-key";
type Language = "curl" | "javascript" | "python";

interface ExampleOptions {
  authentication: Authentication;
  language: Language;
}

function generateExample(
  options: ExampleOptions
): string {
  // Generate the appropriate code sample.
}
```

There’s one more place worth looking for that sample key. The machine building the guide may have printed it in the log when an example failed.

![The repository leads to build, API specification retrieval, example tests, and deployment. Build, retrieval, tests, and deployment each feed workflow logs.](./assets/2026-12-14-publishing-pipeline.png)

On December 8, [GitHub](https://blog.github.com/changelog/) made scanning those logs for leaked [credentials](#margin-note-credentials) generally available. A project can have an immaculate set of public pages and a remarkably indiscreet record of how it built them.

| Boundary               | Security concern                             |
| ---------------------- | -------------------------------------------- |
| Source repository      | Unauthorized changes                         |
| Build environment      | Dependency and execution risks               |
| Workflow logs          | Accidental credential exposure               |
| Search index           | Restricted information becoming discoverable |
| AI retrieval interface | Unauthorized access to private knowledge     |
| Deployment service     | Excessive publishing permissions             |

Two days later GitHub introduced programmatic tool calling in Copilot, its coding assistant. Here’s a job I’d give it. Have a short program collect every address in the examples and compare the list with the current specification. Give the assistant the dozen oddities left over and see if it can work out which ones belong to an older edition of the product.

![An agent interprets the task, a program extracts endpoints and identifies mismatches, and the agent investigates the discrepancies](./assets/2026-12-14-hybrid-tool-calling.svg)

## The documentation observatory

For a weekend project I’d keep the search questions, the fixes, and a diary of what happened in between. I’d start by finding out how long the oldest unanswered question has been waiting.

![Observatory data model linking knowledge gaps to feedback events and status events](./assets/2026-12-14-observatory-data-model.png)

There’s a particularly interesting decision in this little [state machine](#margin-note-state-machine). What can the next reader do if a fix has gone through review and they’re still stuck?

```
type Status =
  | "open"
  | "investigating"
  | "in-review"
  | "resolved";

const transitions: Record<Status, Status[]> = {
  open: ["investigating"],
  investigating: ["open", "in-review"],
  "in-review": ["investigating", "resolved"],
  resolved: ["open"]
};

function canTransition(
  current: Status,
  proposed: Status
): boolean {
  return transitions[current].includes(proposed);
}
```

I’d try it out with a few weeks of fictional questions, then ask PostgreSQL to count them by category.

```
SELECT
    category,
    COUNT(*) AS total_gaps
FROM knowledge_gap
GROUP BY category
ORDER BY total_gaps DESC;
```

![Documentation maintenance loop from observation through diagnosis, proposal, validation, publication, and measurement](./assets/2026-12-14-closed-loop.svg)

The first ticket I’d put through it is the one about the customer login.

I’d move Customer to the top of the list, run the test again, and then move it back to second place. For good measure I’d add a third provider above them both.

I want to see that little 2 turn up three times.
