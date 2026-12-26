# Publish an Idea

Create one folder per post. Its name becomes the permanent URL. For example, `rain-at-dusk/article.md` appears at `https://amypark.dev/ideas/rain-at-dusk/`. Use lowercase letters, digits and single hyphens. Keep drafts and private photos on your computer. This repository is public.

## Upload from your browser

1. Create a folder called `rain-at-dusk` on your computer. Save the template below as plain text named `article.md` inside it. Replace the example date, title, summary and text.
2. For a photo, add a folder named `assets` inside `rain-at-dusk` and put `window.jpg` in it. Replace the caption and filename in the template. Repeat the image line for each picture. Delete the image line for text alone.
3. Sign into GitHub and [open the Ideas uploader](https://github.com/sixswordstudio/amypark-dev/upload/main/content/ideas). Drag in the entire `rain-at-dusk` folder. Check that GitHub shows `rain-at-dusk/article.md` and `rain-at-dusk/assets/window.jpg`. Keep the post folder in the path.
4. Commit to `main` when ready to publish. Follow [Publish AmyPark.dev](https://github.com/sixswordstudio/amypark-dev/actions) and check [Ideas](https://amypark.dev/ideas/) when the run succeeds. The newest date appears first. The date orders entries. A future date publishes immediately.

## Copy this template

```markdown
---
status: published
date: 2026-12-25
title: Rain at dusk
summary: A short description for the Ideas listing.
---

Write your first paragraph here.

![Raindrops on the window at dusk](assets/window.jpg)

Leave a blank line between paragraphs.
```

Each image on its own line uses the text in brackets as both the caption and accessible description. Use simple filenames such as `window.jpg`, `night.png` or `sky.webp`. Match capitalization exactly. Use `## Heading`, `*italics*`, `**bold**` and `[link text](https://example.org/)` in the body.

## Edit or unpublish

Open [content/ideas](https://github.com/sixswordstudio/amypark-dev/tree/main/content/ideas), choose the post folder, open `article.md` and click the pencil. Save with **Commit changes**. Keep the folder name to preserve links. To add another image, upload it inside the post’s `assets` folder, then edit the article to reference it.

Change `status: published` to `status: draft` to remove the page and its images from the next site build. The files and Git history remain publicly readable on GitHub.
