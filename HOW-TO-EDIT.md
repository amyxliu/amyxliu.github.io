# How to edit this website

Everything happens on github.com in your browser, from any laptop. No app to install.
After you save a change, GitHub rebuilds the site in about 1–2 minutes.
You can watch it under the **Actions** tab (green check = live, red X = something broke).

---

## Change words on an existing page

1. Open the file on github.com (list below), click the **pencil icon** (top right of the file).
2. Edit the text. Click **Commit changes…** → **Commit changes**.

| Page | File |
|---|---|
| about | `hi-im-amy.md` |
| musings | `sit-tight-content-coming.md` |
| ceramics | `_posts/2026-06-22-ceramics.md` |
| leather | `_posts/2026-06-22-leather.md` |
| research posts | the other files in `_posts/` |
| top menu | `_data/menu.yml` |

## Write a new post

1. Go to the `_posts` folder → **Add file** → **Create new file**.
2. Name it `YEAR-MONTH-DAY-short-name.md`, e.g. `2027-01-15-glaze-tests.md`.
   The web address becomes `amyxliu.github.io/glaze-tests/`.
3. Paste this at the top and fill it in:

```
---
title: glaze tests
date: 2027-01-15
tags: [art]
---

Your writing here. Leave a blank line between paragraphs.
```

## Add photos

1. Go to the `media` folder and open the folder the photos belong in, such as `media/ceramics/`.
   For a new folder: on your computer, put the photos in a folder with the name you want, then in
   `media` choose **Add file** → **Upload files** and drag the whole folder in.
2. **Add file** → **Upload files** → drag photos in → **Commit changes**.
   Large phone photos are fine: they are shrunk, turned upright and stripped of location data
   automatically. Use JPEG or PNG; iPhone HEIC photos won't show (on iPhone: Settings → Camera →
   Formats → Most Compatible, or export as JPEG).
3. Show them on a post as a gallery grid (photos open in the pop-up viewer when clicked),
   by adding a list to the top section of the post:

```
gallery:
  - /media/ceramics/photo1.jpg
  - /media/ceramics/photo2.jpg
```

   Or put one picture inside the text:

```
{% include figure.html src="/media/ceramics/photo1.jpg" caption="Words under the picture" %}
```

## Writing cheat sheet (Markdown)

| You type | You get |
|---|---|
| `*italic*` | *italic* |
| `**bold**` | **bold** |
| `[link text](https://example.com)` | a link |
| `- item` at the start of a line | a bullet list |
| `CO<sub>2</sub>` | CO₂ |
| `<span class="accent">words</span>` | green words |
| `{: .muted}` on the line right under a paragraph or list | makes it gray |

Colors available: `accent` (green), `muted` (gray), `lilac` (purple).

## Other settings you can put at the top of a post

| Setting | What it does |
|---|---|
| `show_date: false` | hides the date on the post |
| `updated: 2027-02-01` | shows "This article was updated on …" |
| `hidden: true` | post works by its address but isn't listed anywhere |
| `description: …` | the short summary shown on tag pages and in link previews |

## New tag

1. Add a line to `_data/tags.yml`, e.g. `shop: shop`.
2. Copy any file in `tags/` (e.g. `tags/art.md`), name it `tags/shop.md`, and change `art` to `shop` inside.

## If something breaks

- Open **Actions**, click the red X run to see the error, or paste it into a Claude session.
- Every past version is kept. On a file page, **History** shows earlier versions to copy back.

## Rules

- **Never sync from Publii again.** It would overwrite this whole site.
