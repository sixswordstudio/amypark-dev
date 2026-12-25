---
status: published
date: 2026-07-06
title: Two readers walk into a manual
summary: One has the afternoon. The other has a job to do before the cursor stops blinking. Welcome to the first edition of The Dev Brief.
tags: ["AI Agents", "Docs as Code"]
description: One has the afternoon. The other has a job to do before the cursor stops blinking. Welcome to the first edition of The Dev Brief.
---

There’s a very particular way I read the instructions for putting a piece of furniture together. I find the drawing of the finished bookcase. I count the shelves. I go looking for the bag of peculiar little metal things that will shortly be rolling under the fridge.

Somewhere around step nine I turn the booklet upside down and have a really good look at the drawing again.

I’m fascinated by the prospect of having a second reader in the room who comes in at step nine, gets a very good look at the page, and leaves with the electric drill.

## In through the side door

Welcome to the first Monday edition of The Dev Brief. I want to spend a little time each week following a piece of writing into a working piece of software to see what happens to it along the way.

For our first outing I’d like to take a trip through a developer website. A person comes in looking for a way to add a picture to a project. They poke around the examples, get distracted by the gallery, open three tabs and eventually find the paragraph that explains which files they can send.

Someone working in Cursor, an editor with an AI assistant built in, can give the same errand to a program. Coding assistants like Claude Code and Codex can go looking for instructions and use what they find to write the lines that send the picture.

[Researchers following these visitors](https://arxiv.org/abs/2604.02544) have a small accounting problem on their hands. One quick trip to the manual can look pretty dismal by the old standards of pages per visit and minutes spent reading. I’d love to see the next line in the log. Did the picture arrive?

## Meanwhile, around the back

A growing number of writers keep the manual in the same place the developers keep the software. Git is the filing system that lets everyone keep a copy, make changes and bring the results back to compare.

I’m quite partial to the moment a writer opens a [pull request](#margin-note-pull-request). A temporary edition of the site can spring up with the edit in place. A machine can take a lap through the links, test a few sample programs and report back by the time a colleague has made coffee.

Now look who’s holding the pencil. A [study of nearly 2,000 proposed documentation changes](https://arxiv.org/abs/2601.20171) found AI agents contributing edits that often underwent very little further revision by people.

I have a small test in mind for that temporary website. Put a perfectly good picture in the examples folder. Pick a format the software has never accepted. See how far the picture gets on the strength of the new instructions.

## The page that earns its keep

I’d give the two visitors a place to meet. For an experiment, build a small developer portal for our imaginary photo service.

First put up a page of directions in Markdown. It’s a pleasant way to write a page with a few marks for headings and links. Give the service a reference page where a programmer can look up the exact names of the things they need to send. Then add a changelog so somebody coming back after six months can find out why their old example has packed up.

Now for the fun part. [React](#margin-note-react) is a library that lets a web developer build a working piece of a page and use it in several places. I’d give the reader a file chooser, a little window showing the request that would go out, and a choice of which edition of the service to try. MDX lets a writer tuck that experiment right between two paragraphs.

If the exercise works, I’d have the website put itself together again every time we accept an edit. GitHub Actions can take the night shift. I’d like a search box, a way to take the lights down in the evening, and a regular appointment to read the questions that got people nowhere.

## An unexpected visitor

Eventually somebody from a company considering buying our photo service is going to drop in with a very good question. Where do the pictures go after we delete them?

A lot of companies keep a trust centre for visitors like this. It’s where they explain the precautions they take with customer information and make records like audit reports available to prospective buyers. You’ll find names like SOC 2 and ISO 27001 here. Behind each one are people who’ve spent a considerable amount of time asking for proof.

I’d like to give our visitor a tour of the trip a photograph makes through the service. Where do the little preview pictures live? How long does the backup stick around? When the visitor leaves I’d like to know which answers we had to go downstairs and ask somebody for.

That’s the bit of the job I want to follow in this newsletter. Somewhere between the writing desk and the room where the software runs, a person gets to decide how we’ll find out whether the directions still work. You’ll sometimes see the job advertised under documentation engineer.

Next Monday I’ve got a small programming problem for us. There are 30 albums in a collection and room for ten on the screen.

I’d like to know what happened to the first ten.
