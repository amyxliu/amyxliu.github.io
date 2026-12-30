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
| `_posts/` | posts (research, ceramics, leather). Address = file name minus date. |
| `hi-im-amy.md`, `sit-tight-content-coming.md` | standalone pages (about, musings) |
| `index.html`, `404.html`, `tags/` | home, not-found page, tag pages (one small file per tag) |
| `_layouts/` | page templates: `default` (frame), `post`, `page`, `tag`, `art` (art landing page: photo cards) |
| `_includes/` | pieces: `head`, `header` (menu), `gallery` (photo grid), `figure`, `photoswipe` (pop-up), `available` (price / Buy / sold) |
| `docs/screenshots/` | screenshots for pull requests; not part of the site |
| `_data/menu.yml`, `_data/tags.yml` | top menu; tag display names |
| `assets/css/style.css` | Publii theme styles (don't edit; minified) |
| `assets/css/custom.css` | our own tweaks and text color classes (edit this) |
| `media/<topic>/` | photos |
| `scripts/prepare_images.py` | runs before each build (see below) |
| `.github/workflows/pages.yml` | build + deploy on every push to `main` |

## Photos

`scripts/prepare_images.py` runs in the GitHub build before Jekyll. For every photo in `media/` it
applies the EXIF rotation, caps the long side at 2400 px, strips EXIF (incl. GPS), writes a 720 px
thumbnail to `media/<topic>/thumbs/`, and records sizes in `_data/image_sizes.json` (the PhotoSwipe
pop-up needs real width/height; wrong sizes are what stretched photos under Publii).
Thumbnails and `image_sizes.json` are generated, not committed (see `.gitignore`).
`assets/css/custom.css` also sets `.pswp__img { object-fit: contain; }` as a safety net.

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
- Visitor stats: GoatCounter, off until `goatcounter:` in `_config.yml` has a code. Script loads only in production builds (GitHub sets `JEKYLL_ENV=production`), so local previews don't count. Click events (`buy:`, `photo:`, `link:`) are in `assets/js/stats.js`. `game/index.html` has front matter (`layout: null`) only so Liquid can pass it the code. It counts wrong passwords, games opened (password or remembered) and a `5 min played` event per 5 visible minutes, by injecting a small tracker into the decrypted game (`tracker()` there). It never sends passwords or game titles.
- Previous/next links on posts follow date order and skip `hidden: true` posts.
- The home page keeps Publii's `noindex` setting (search engines skip the empty home page).
