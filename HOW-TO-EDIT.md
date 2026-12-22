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
| musings | write on Substack (see **Musings** below) |
| ceramics | `_posts/2026-06-22-ceramics.md` |
| leather | `_posts/2026-06-22-leather.md` |
| art landing page (photo cards) | `tags/art.md` (fills itself in) |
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

## Musings (from Substack)

Write and edit musings on Substack, not here. Once a day the site copies them over.

- **Set up (once):** in `_config.yml`, put your address on the `substack:` line,
  e.g. `substack: yourname.substack.com`.
- **Don't want to wait a day?** **Actions** tab → **Import from Substack** → **Run workflow**.
- **Edited a post?** Recent posts update on the next import. Substack's feed only lists recent
  posts, so for an old one, edit its file in `_posts` too.
- **Don't edit a recent imported file here:** the next import overwrites it.
- **Deleted a post on Substack?** Also delete its file (`…-musings-…html`) from `_posts`.
- **Paid posts:** only the free preview is copied.
- **Pictures** load from Substack, so they'd disappear if you ever deleted your Substack.
- **Import stopped?** GitHub pauses daily jobs after about 60 days with no changes to this repo.
  Open **Actions** → **Import from Substack** → **Enable workflow**.

## Add a new art post (new medium or body of work)

The **art** page (`amyxliu.github.io/tags/art/`) shows one photo card for every post tagged `art`.
A new art post appears there on its own; you don't edit the art page.

1. Upload the photos first (see **Add photos** below), e.g. into a new folder `media/prints/`.
2. Go to the `_posts` folder → **Add file** → **Create new file**, named like `2027-03-01-prints.md`.
3. Paste this, change the words and photo names, then **Commit changes**:

```
---
title: prints
date: 2027-03-01
tags: [art]
description: One short line for the card on the art page.
cover: /media/prints/best-photo.jpg
gallery:
  - /media/prints/photo1.jpg
  - /media/prints/photo2.jpg
---

A few sentences about this work.
```

- **cover** is the photo on the card. Leave the `cover:` line out to use the first gallery photo.
- The card crops photos to a tall rectangle, centred. If the crop cuts off the important part,
  add `cover_position: top` (or `bottom`, `left`, `right`).
- **description** is the line under the card title. Leave it out and the card shows just the photo and title.
- Newest posts come first on the art page. To move a post, change its `date:`.
- Optional: to also list it in the **art** dropdown menu, add it to `_data/menu.yml` under `art`
  (copy the `ceramics` lines and change both words).

## Sell something (optional, switched off for now)

Nothing on the site is for sale until you add these settings. You need a link to pay on,
such as a Ko-fi shop item (on Ko-fi: create the item, then copy its page address).
Ceramics are gallery only: never add these to the ceramics post.

**A whole post** (e.g. a print series or commissions): add these lines to the top section of the post:

```
available: true
price: 40
buy_url: https://ko-fi.com/s/your-item
```

The post then shows **$40** and a **BUY** button (above the photos), and its card on the art
page gets an **available** label.

**One photo in a gallery** (one journal, one charm): change that photo's line in `gallery:`
from the short form to the long form. Keep the spaces exactly as shown:

```
gallery:
  - /media/leather/IMG_0145.jpeg
  - src: /media/leather/IMG_0639.jpeg
    title: red journal
    available: true
    price: 45
    buy_url: https://ko-fi.com/s/your-item
```

The title, price and button then show under that photo and in the pop-up viewer.
A photo can also have just a `title:` (a caption), without selling anything.

| Setting | What it does |
|---|---|
| `available: true` | shows the price and Buy button |
| `price: 45` | a plain number gets a $ in front; words like `from $30` show as typed |
| `buy_url: …` | where the button goes (opens in a new tab). Without it, an **available** label shows instead of a button |
| `buy_label: request a commission` | changes the words on the button (default: buy) |
| `sold: true` | shows a gray **sold** label instead of the price and button |
| `title: …` | (one photo only) words under the photo |

To take something off sale, delete its `available: true` line, or change it to `sold: true`.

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
| `description: …` | the short summary shown on tag pages, art cards and in link previews |
| `cover: /media/…` | (art posts) the photo on the art page card and in link previews |

## New tag

1. Add a line to `_data/tags.yml`, e.g. `shop: shop`.
2. Copy any file in `tags/` (e.g. `tags/art.md`), name it `tags/shop.md`, and change `art` to `shop` inside.

## If something breaks

- Open **Actions**, click the red X run to see the error, or paste it into a Claude session.
- Every past version is kept. On a file page, **History** shows earlier versions to copy back.

## Rules

- **Never sync from Publii again.** It would overwrite this whole site.
