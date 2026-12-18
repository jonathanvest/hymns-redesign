# Hymns for the Church website

Redesign of lukehillhymns.com for Luke Hill.

- `site/` is the live website. Netlify publishes this folder (see `netlify.toml`).
- `site/index.html` is the home page, `site/contact.html` the contact page, and `site/music/` has one page per release.
- `site/style.css` holds the look for every page.

## Making changes

Edit any file in `site/` on GitHub (pencil icon), then commit. Netlify updates the live site in about a minute.

## Rebuilding every page at once

`tools/build.py` generates all pages from the release list inside it. Use it for changes that touch every page (like the menu or footer):

    python3 tools/build.py site tools/base.css

This overwrites the files in `site/`, so make one-off page edits in the script too, or they will be replaced.

## Still to do

- About section: replace "[Insert bio here]" on the home page.
- Contact form: uses Netlify Forms. Turn on form detection in Netlify (Forms page), then set up email notifications so messages reach Luke.
- Lead sheets and chord charts: add PDFs and link them on each release page.
