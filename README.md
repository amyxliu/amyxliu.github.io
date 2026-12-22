# amyxliu.github.io

Personal website, built with Jekyll and published by GitHub Pages.
**To edit content, see [HOW-TO-EDIT.md](HOW-TO-EDIT.md).**

## History

Until December 2026 the site was made with Publii (a desktop app) that pushed finished HTML here.
It was moved to Jekyll so it can be edited from any computer. The look is Publii's theme, kept as-is:
its compiled CSS, JS, fonts and icons live in `assets/` unchanged, and the Jekyll templates reproduce
Publii's HTML structure and class names. **Never sync from Publii again; it would overwrite this.**

## Layout of the repo

| Path | What it is |
|---|---|
| `_posts/` | posts (research, ceramics, leather, and musings imported from Substack). Address = file name minus date. |
| `hi-im-amy.md` | standalone page (about) |
| `index.html`, `404.html`, `tags/` | home, not-found page, tag pages (one small file per tag) |
| `_layouts/` | page templates: `default` (frame), `post`, `page`, `tag`, `art` (art landing page: photo cards) |
| `_includes/` | pieces: `head`, `header` (menu), `gallery` (photo grid), `figure`, `photoswipe` (pop-up), `available` (price / Buy / sold) |
| `docs/screenshots/` | screenshots for pull requests; not part of the site |
| `_data/menu.yml`, `_data/tags.yml` | top menu; tag display names |
| `assets/css/style.css` | Publii theme styles (don't edit; minified) |
| `assets/css/custom.css` | our own tweaks and text color classes (edit this) |
| `media/<topic>/` | photos |
| `scripts/prepare_images.py` | runs before each build (see below) |
| `scripts/import_substack.py` | copies Substack posts into `_posts/` (see below) |
| `.github/workflows/import-substack.yml` | runs that import once a day |
| `.github/workflows/pages.yml` | build + deploy on every push to `main` |

## Photos

`scripts/prepare_images.py` runs in the GitHub build before Jekyll. For every photo in `media/` it
applies the EXIF rotation, caps the long side at 2400 px, strips EXIF (incl. GPS), writes a 720 px
thumbnail to `media/<topic>/thumbs/`, and records sizes in `_data/image_sizes.json` (the PhotoSwipe
pop-up needs real width/height; wrong sizes are what stretched photos under Publii).
Thumbnails and `image_sizes.json` are generated, not committed (see `.gitignore`).
`assets/css/custom.css` also sets `.pswp__img { object-fit: contain; }` as a safety net.

## Musings (Substack import)

One direction only: Substack to this site. `scripts/import_substack.py` reads `<address>/feed`
(address = `substack:` in `_config.yml`; empty = off), cleans the HTML and writes
`_posts/DATE-musings-<slug>.html`. Posts are matched by `substack_id`, so an edited post updates in
place and keeps its address. Nothing is ever deleted. The workflow commits to `main` and then starts
`pages.yml` itself, because commits made by a workflow don't trigger other workflows.
Pictures are not copied; they load from Substack's servers.
The musings page is `tags/musings.md`; the old `/sit-tight-content-coming/` address redirects there.

## Preview on a computer (optional)

```
python scripts/prepare_images.py     # needs: pip install pillow
bundle install                       # once
bundle exec jekyll serve             # then open http://localhost:4000
```

## Notes

- `theme: null` in `_config.yml` matters: without it GitHub Pages injects its default theme,
  whose `assets/css/style.scss` overwrites our `style.css`.
- Old Publii addresses all still work. `/authors/amy-liu/` redirects home (jekyll-redirect-from).
- `/tags/art/` uses the `art` layout (photo cards, cover = `cover:` or first gallery photo); all other tag pages use `tag`.
- Selling is opt-in per post or per gallery photo (`available`, `price`, `buy_url`, `sold`); see HOW-TO-EDIT.md. Currency sign is `currency:` in `_config.yml`.
- Previous/next links on posts follow date order and skip `hidden: true` posts.
- The home page keeps Publii's `noindex` setting (search engines skip the empty home page).
