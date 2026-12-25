---
status: published
date: 2026-12-21
title: The file was too big. The screen said nothing had changed.
summary: A curious bug in a code review tool got fixed last week. It’s worth a closer look, especially now that AI agents are getting into the business of vouching for other people’s software.
tags: ["API Design", "Developer Portals", "Governance", "Security", "Verification"]
description: A curious bug in a code review tool got fixed last week. It’s worth a closer look, especially now that AI agents are getting into the business of vouching for other people’s software.
homepage_deck: A curious bug in a code review tool got fixed last week. It’s worth a closer look, especially now that AI agents are getting into the business of vouching for other people’s software.
homepage_jumps: {"the-quarterly-ritual": "The audit", "the-90-minute-build": "Evidence Registry lab", "reading-desk": "Reading desk"}
homepage_feature: the-90-minute-build
---

Somewhere in the upper reaches of Redocly’s display limit, a peculiar thing used to happen to a document. All the edits would disappear.

You could still open the file. Whatever you’d written was in there. But the window where a colleague would ordinarily see what you’d added in green and what you’d cut in red came up blank. As far as anyone looking at that window could tell, you’d done absolutely nothing to the place.

You’d actually done quite a lot. Quite possibly several thousand lines’ worth.

On Friday, [Redocly](https://redocly.com/docs/platform/changelog) fixed the bug. The company makes tools for teams that publish instructions for developers. Now the window tells you the comparison is too big to display.

I went looking through the rest of the week’s software releases with that little window in the back of my mind. By then I’d spent some time reading about a pair of AI agents that Drata had just turned loose on the paperwork companies collect for security audits. One of the agents comes back with a percentage.

I got very interested in what was going to go next to that number.

## The quarterly ritual

Every three months, somebody at a software company gets a list of people who can do consequential things to the company’s computers. They go through the names and check whether everyone on the list still needs the access they’ve got.

In an ideal world, this is when somebody discovers that a contractor who finished up in August can still get into production in December.

The person doing the review gets the account closed. They record what happened, sign off on the review, and put the paperwork somewhere sensible.

Then a customer sends over a security questionnaire.

Does the company regularly review who has privileged access to its systems? Would it mind providing evidence? The people working on the company’s SOC 2 audit are interested in much the same thing. So is the team looking after ISO 27001, an international standard for managing information security. Somewhere in the sales department, there may be a signed contract spelling out exactly how often one particularly large customer expects this to happen.

That quarterly review is about to have a very busy life.

Drata makes software for companies that have to answer questions like these. On December 16, it opened [two AI tools](https://drata.com/updates/drata-ai-for-compliance-is-now-in-open-beta) to public beta. Give the first one a set of rules and it goes looking through the company’s existing security procedures for a match. It explains why it picked each one, gives the match a confidence score, and leaves it for a person to accept or reject.

The second agent goes digging through connected services like GitHub and Amazon Web Services for records an auditor might want to see. It checks whether the material looks relevant and flags anything that’s gone stale.

Say the first agent comes back 95 percent confident that our quarterly review matches a requirement in the customer’s contract.

I’d love to sit in on the design meeting where somebody has to decide how much room to give that result on a dashboard. There’s a perfectly good reason to make the label quite long.

> How confident are we that this procedure matches the rule? **95%**

Shorten it to “Compliance” and suddenly we’ve got some excellent news for the sales department.

We also have no idea whether anybody closed the contractor’s account.

There’s a lovely bit of database design that comes in handy here. That one access review can do duty for half a dozen rules. Each rule might take several different procedures to satisfy. Draw a line between every pair that belongs together and pretty soon you’ve got a knitting project.

![A framework contains requirements, control mappings connect requirements to controls, and controls produce evidence](./assets/2026-12-21-framework-to-control-mapping.png)

In a relational database, you can give each of those lines a row of its own. This is how programmers handle what’s called a [many-to-many relationship](#margin-note-many-to-many). What I like about the arrangement is how much room there is on a line once you get it into a table.

```sql
CREATE TABLE control_framework_mappings (
  mapping_id         UUID PRIMARY KEY,
  framework_rule_id  TEXT NOT NULL,
  control_id         TEXT NOT NULL,
  framework_version  TEXT NOT NULL,
  approved_by        TEXT NOT NULL,
  rationale          TEXT NOT NULL,
  evidence_url       TEXT NOT NULL,
  reviewed_at        TIMESTAMP NOT NULL
);
```

Take the line connecting our access review to that customer’s contract. We can put the exact version of the contract there. We can keep the name of the person who read it, the reason they decided the review covered it, and a link to the signed record showing which accounts got closed.

Now suppose the customer renegotiates in January. They want privileged accounts reviewed once a month.

Somebody’s going to have to go back and look at that line.

## A sunset over Lake Ontario

I have a photo I’d like to send to a server.

For the purposes of this experiment, it’s a sunset over Lake Ontario. I’ve given it a caption and tagged it “oshawa” and “lake.” It’s a PNG.

Here’s the [class](#margin-note-oop-class) in our imaginary photo app that keeps all of that together. The app is written in TypeScript, which lets us spell out the kinds of values we’ll accept.

```typescript
class PhotoSubmission {
  constructor(
    public readonly caption: string,
    public readonly tags: string[],
    public readonly imageBytes: Uint8Array,
    public readonly mimeType: "image/jpeg" | "image/png"
  ) {}

  toMultipartParts(): [object, Uint8Array] {
    return [
      { caption: this.caption, tags: this.tags },
      this.imageBytes
    ];
  }
}
```

Every photo gets its own [instance](#margin-note-instance) of PhotoSubmission. Mine has a few million bytes of Lake Ontario in it. Yours might have a dog. We both get to use the same little piece of code at the bottom that puts the caption and tags in one pile and the image bytes in another.

My photo passes every type check in that class.

The server is going to turn it down.

To see why, we have to catch the photo at a particularly interesting point in its travels. It’s just left the comfortable surroundings of the application that knows what a PhotoSubmission is. It’s about to arrive at a machine that’s never heard of one.

![An application object is serialized into an HTTP request body that the server parses into validated application data](./assets/2026-12-21-http-request-serialization.png)

Here’s the [wire format](#margin-note-wire-format) of a successful upload to our fictional service. I’ve spared you the actual contents of the photo.

```http
POST /photos HTTP/1.1
Content-Type: multipart/form-data; boundary=---amypark

-----amypark
Content-Disposition: form-data; name="metadata"
Content-Type: application/json

{"caption":"Sunset over Lake Ontario","tags":["oshawa","lake"]}
-----amypark
Content-Disposition: form-data; name="file"; filename="sunset.jpg"
Content-Type: image/jpeg

<binary image bytes>
-----amypark--
```

That’s somebody else’s sunset.

Look at the filename. Look at the line underneath it. This particular service expects a JPEG.

Our class is quite happy to take either kind of picture. And that little method at the bottom hands back exactly the bytes it received. At no point in our program has anyone volunteered to turn a PNG into a JPEG.

You could change the filename to sunset.jpg and spend another half hour wondering why the upload still fails. The opening bytes of a PNG give the game away.

The work of getting an object into a form that can travel over a network is called [serialization](#margin-note-serialization). In this case, the app and its HTTP library have to turn the caption and tags into JSON, label the two parts of the upload, put a dividing line between them, and send the whole arrangement off to the server.

The [boundaries and headers](#margin-note-multipart-labels) do a fair bit of work for a handful of lines. Take away the blank line after the first set of headers and even the whereabouts of the caption become a matter of some debate.

On December 17, [Redocly](https://redocly.com/docs/platform/changelog) shipped an update to its developer portal software with expanded support for [OpenAPI 3.2](https://learn.openapis.org/specification/media-types.html). OpenAPI gives the people running a service a way to write down what it expects in enough detail that a program can read the instructions too.

One of the fields goes by the deeply unpromising name of prefixEncoding. It lets the person writing the specification describe each [part by position](#margin-note-part-order). Its companion, itemEncoding, lets them describe a rule to apply to each item in a sequence.

Our photo service finally has somewhere to put “JSON first, JPEG second” where the tools building and testing the upload can find it.

```yaml
requestBody:
  content:
    multipart/form-data:
      schema:
        type: array
        prefixItems:
          - type: object
          - type: string
            format: binary
      prefixEncoding:
        - contentType: application/json
        - contentType: image/jpeg
```

I’d put that little piece of the [specification](https://spec.openapis.org/oas/latest.html) beside the example in the [upload guide](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects). I’d quite like the next person who comes along with a PNG to get home in time for dinner.

Thanks to another addition in the same release, those tools have somewhere to go looking for the instructions. On a portal using Redocly’s new catalog, a program can start at this address.

```text
/.well-known/api-catalog
```

There’s an internet standard for that [discovery address](#margin-note-api-discovery). It’s called [RFC 9727](https://www.rfc-editor.org/rfc/rfc9727.html). Among the things a program can find in a catalog are links to a service’s technical specification, its health check, and the documentation written for the rest of us. Here’s a listing with the first two.

```json
{
  "linkset": [
    {
      "anchor": "https://developer.example.com/apis/foo_api",
      "service-desc": [
        {
          "href": "https://developer.example.com/apis/foo_api/spec",
          "type": "application/yaml"
        }
      ],
      "status": [
        {
          "href": "https://developer.example.com/apis/foo_api/status",
          "type": "application/json"
        }
      ]
    }
  ]
}
```

I particularly like what happens if three people visit the same address. Here’s one way a company could arrange the listings.

| API | Public developer | Enterprise customer | Internal engineer |
| :--- | :--- | :--- | :--- |
| Authentication | Visible | Visible | Visible |
| Enterprise reporting | Hidden | Visible | Visible |
| Internal diagnostics | Hidden | Hidden | Visible |

The services themselves still check credentials at the door. People do, after all, pass links around.

## The person who added the diagram

Let’s give our beleaguered photo app a troubleshooting page.

Somebody’s figured out why the uploads keep failing. They’ve drawn a diagram of the request, found a lovely piece of software that lets readers zoom in on it, and pasted in the command they used to get a successful response from the server.

In the process, they’ve added a collection of third-party software packages to the company website and published the key to their account.

I think about this every time I hear someone describe a change to a repository as “just docs.”

GitHub is where a great many software teams keep their code and look over each other’s work. On December 15, the company made three checks generally available in [Copilot code review](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/), its AI-assisted second pair of eyes.

One looks for credentials people have accidentally left in their work. It uses more than 500 recognizable patterns along with AI detection for the stranger-looking stuff. Another looks up new and updated software packages in GitHub’s database of known vulnerabilities. It can even tell you which version first shipped a fix. The third checks software licences.

All three are off by default.

Switch them on under **Settings → Copilot → Code review** and Copilot can leave a comment on the proposed change. There’s still a small matter to settle before everybody goes home for the evening. Can the person who added the diagram publish the page while that comment is sitting there?

The answer lives elsewhere in the repository settings. That’s where the people who run the site decide which checks have to pass before a change can go through. Here’s how I’d sketch out the house rules for our photo guide.

```yaml
publication_policy:
  exposed_credentials:
    detector: secret_protection_ai_scan
    decision: block
  critical_dependency_vulnerability:
    detector: github_advisory_database
    decision: block
  unrecognized_dependency_license:
    detector: license_compliance
    decision: require_review
  formatting_violation:
    detector: linter
    decision: require_correction
```

Things get even more interesting when the person who added the diagram is a scheduled job.

On Friday, [GitHub](https://blog.github.com/changelog/) announced a way for GitHub Apps to accept proof of identity from an Actions workflow. Actions is the part of GitHub that runs jobs on a team’s behalf. Picture the job that might publish an edition of this newsletter. Once a week it wakes up, puts a Markdown file in a particular repository, and gets the website to rebuild.

You could give that job a copy of a writer’s long-lived access token. Now you’ve got a second copy of a fairly valuable secret to look after. And depending on the permissions attached to it, you may have given the newsletter the run of several other projects.

With [workload-based authentication](#margin-note-workload-authentication), the job can identify itself when it wakes up. The service can check which workflow is calling and issue permission to do a particular piece of work for a limited time.

I find it enormously appealing that a newsletter could have its own set of keys to the office. I’d be inclined to try them in a few doors before I went on holiday.

## A very bad time to be vague

Last week brought a particularly good example of what happens when the instructions for updating software need an update.

Redis is a database that keeps data close at hand in memory. Plenty of sites use it to save themselves a trip to a slower database every time somebody asks for the same information.

On December 17, [App Developer Magazine](https://appdevelopermagazine.com/redis-security-incident-prompts-key-rotation/) reported that Redis had replaced a package signing key following a security incident. People who’d installed Redis Open Source through the affected package repository needed to replace the old APT or RPM key before subsequent updates.

That key is one of the things a Linux [package manager](#margin-note-package-manager) relies on to decide whether it can trust the software it’s about to install.

So imagine being the administrator who’s just read that there’s been a security incident. You go to get the latest software. The program in charge of fetching it has questions about the credentials of the people sending it over.

Quite reasonable under the circumstances.

The first thing I’d want to know from Redis is how to tell whether I’m in the group that needs to do something about the key. I might have installed the software a different way entirely. Then I’d want the current instructions for my installation and a way to check that the package manager trusts the right key when I’m finished.

That’s a lot of important information to fit between the words “update” and “Redis.”

It’s also why I’d send anyone dealing with an actual installation straight to Redis’s current advisory. An incident team can learn a fair bit between the time a weekly newsletter goes to press and the time somebody finds it through a search engine.

## Show me what you ran

Two more things arrived in preview at GitHub last week. One lets people inspect [artifacts attached to a pull request](https://blog.github.com/changelog/). The other brings [interactive apps](https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/) into Copilot through the Model Context Protocol, which gives AI applications a common way to work with other tools and services.

I have a fairly specific request for the AI agent that gets assigned our photo upload guide.

Send the PNG.

I’d like to see the request that went out, the response that came back, and what happened when the agent tried again with a JPEG. I’d also quite like a look at the finished page on a phone. That diagram was expensive.

A documentation team can already arrange for much of this to happen every time somebody proposes an edit. The same automated process that builds the website can run the examples, check the links, and attach the results to the proposed change. Developers call that series of jobs a [continuous integration pipeline](#margin-note-ci-pipeline).

There’s a small pleasure in opening a piece of technical writing for review and finding the results of an experiment waiting for you alongside it. You can disagree with the author’s interpretation and get straight down to the enjoyable business of figuring out what happened.

Which brings me back to that blank window.

## Where the edits went

Redocly calls the comparison between two versions of a file a [diff](#margin-note-empty-diff). Here’s a way to keep one in React, the library a lot of developers use to build the moving parts of a web page.

```
const [diff, setDiff] = useState("");
```

The pair of quotation marks gives the review window an empty string to start with while it waits for the server.

Now the request fails. What’s in the string?

Still nothing.

The request succeeds and the files are identical. Same string. The server reports that the comparison is too big to send. Unless somebody has made arrangements to store that information elsewhere, same string again.

This is an experiment. Redocly’s changelog describes the bug and the fix. It leaves the company’s code out of it.

By the time a writer gets around to deciding what the message on the screen should say, the information they need may already be gone.

Here’s one way to keep it in TypeScript.

```
type DiffState =
  | { status: "loading" }
  | { status: "unchanged" }
  | { status: "available"; content: string }
  | { status: "too-large" }
  | { status: "error"; message: string };
```

It’s called a [discriminated union](#margin-note-discriminated-union). Each possible answer comes with its own little inventory of what the program has to work with. Here’s the [React component](https://react.dev/learn/conditional-rendering) opening the mail.

```
function DiffViewer({ state }: { state: DiffState }) {
  switch (state.status) {
    case "loading":
      return <p role="status">Loading changes...</p>;
    case "unchanged":
      return <p>No changes detected.</p>;
    case "available":
      return <pre>{state.content}</pre>;
    case "too-large":
      return <p>Diff exceeds the display limit.</p>;
    case "error":
      return <p role="alert">{state.message}</p>;
  }
}
```

A distinction that might once have lived in a technical writer’s style guide now lives in the programming language. [TypeScript](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) can even catch a developer trying to read the contents of a comparison the application says it never received.

I’d like to try that trick on a sentence in a manual.

## The 90-minute build

Somebody has deleted a workspace.

The manual says they can get it back.

When was the last time anyone tried?

I’ve been thinking about what it would take to put the answer within a click of that sentence. I’m calling the project the Evidence Registry. For a first pass, I’d give it four fictional claims about a piece of software and whatever paperwork we can scrounge up for each one.

Here’s the state of affairs on Monday morning.

| Claim                                   | Supporting evidence                | Status          |
| --------------------------------------- | ---------------------------------- | --------------- |
| Privileged access is reviewed quarterly | Approved access-review record      | Current         |
| Production backups are encrypted        | Infrastructure configuration       | Review required |
| Deleted workspaces can be restored      | No supporting record               | Unverified      |
| API tokens expire after 90 days         | Configuration and integration test | Current         |

Put all four sentences on the same page and try to decide whether you’d give the page a green checkmark. A single [Boolean](#margin-note-boolean) has a lot of explaining to do.

I’d like to give each sentence its own little patch of real estate in a PostgreSQL database. The evidence gets a table too. Then we get to borrow that trick from the people doing the security audit and give the connections between the two a table of their own. A fourth table keeps track of who reviewed those connections and what they decided.

![Evidence Registry schema linking claims and evidence through claim-evidence mappings that undergo review](./assets/2026-12-21-evidence-registry-data-model.png)

On Tuesday morning, an engineer comes through with a report from a successful workspace recovery. Things are looking up.

We open the report. The team got all the files back. Nobody checked the comments or the sharing permissions.

Now we’ve got a pretty good record to attach to a sentence about recovering files. We’ve also got an interesting editorial decision to make about what a customer might reasonably expect to find inside a restored workspace.

I’d put the reviewer’s reasoning on the [record that connects the report to the sentence](#margin-note-evidence-mapping). I suspect the next person to work on that page will be glad of it.

There’s one part of the review I’m quite happy to hand over to the computer. Here’s the TypeScript for it.

```
type EvidenceStatus =
  | "unverified"
  | "expired"
  | "review-required"
  | "current";

interface EvidenceRecord {
  expiresAt: string;
  approved: boolean;
}

function evaluateEvidence(
  evidence: EvidenceRecord | null,
  now: Date
): EvidenceStatus {
  if (!evidence) return "unverified";

  const expiry = Date.parse(evidence.expiresAt);

  if (!Number.isFinite(expiry)) {
    return "unverified";
  }

  if (expiry <= now.getTime()) {
    return "expired";
  }

  return evidence.approved
    ? "current"
    : "review-required";
}
```

My favourite test for this function takes place over lunch.

Give it an approved record that expires at noon. At 11:59, the record comes back current. Run the same test at 12 and it comes back expired.

Nobody edited the page. Nobody pushed a software update. The writer could be halfway through a sandwich.

Here’s how I’d spend the 90 minutes.

| Time       | Action                                                                    |
| ---------- | ------------------------------------------------------------------------- |
| 15 minutes | Create the four PostgreSQL tables.                                        |
| 10 minutes | Insert four fictional technical claims.                                   |
| 15 minutes | Associate claims with evidence records.                                   |
| 15 minutes | Implement and test the evidence-status function.                          |
| 25 minutes | Build a React table showing claims and their evidence status.             |
| 10 minutes | Write the README explaining the application's guarantees and limitations. |

I’d spend most of those last 10 minutes on the word “current.” In this little application it means someone approved the record and its expiry date is still ahead of us. The question of what came back when the engineer restored that workspace is still very much open.

Later, we could give an AI agent a crack at finding the records. I’d be curious to see what it makes of the missing comments.

## Reading desk

I’d start with the upload in the OpenAPI example and keep an eye on the order of those two parts. For the mystery of the 95 percent, I’d go straight to Drata’s description of what a reviewer gets to approve.

| Priority | Resource                                                                                                                                                                         | What to investigate                                             |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| 1        | [Drata AI for Compliance](https://drata.com/updates/drata-ai-for-compliance-is-now-in-open-beta)                                                          | Framework mapping, evidence collection, human review            |
| 2        | [RFC 9727](https://www.rfc-editor.org/rfc/rfc9727.html)                                                                                                   | Standardized API discovery                                      |
| 3        | [Redocly changelog](https://redocly.com/docs/platform/changelog)                                                                                          | OpenAPI 3.2, permission-aware catalogs, frontend state defects  |
| 4        | [GitHub security review announcement](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/) | Detection versus policy enforcement                             |
| 5        | [TypeScript narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)                                                                     | Modelling mutually exclusive application states                 |
| 6        | [Drataverse NEXT recap](https://drata.com/blog/drataverse-next-announcements)                                                                             | Continuous governance and agent-accessible trust infrastructure |

## Wednesday morning

There’s one more thing I’d like to try with the manual.

Imagine the team has filled in the gaps in the recovery test. They’ve checked the files, the comments, and the permissions. Every night at 2 am, a machine deletes a test workspace, brings it back, and goes through the contents to see how it did.

For six months, it gets everything back.

Then one Wednesday morning the files come back and the comments are gone.

At 9, a customer opens the manual. They’ve just deleted a workspace their team has been using for a year. There are decisions in those comment threads that nobody thought to write down anywhere else.

The last person to edit the page went on holiday two weeks ago.

What does it say?
