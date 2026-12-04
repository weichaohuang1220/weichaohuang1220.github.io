# Personal project website

A static portfolio with project walkthroughs, a visitor map and spring-inspired pixel artwork.

## Edit and preview

- `dist/index.html`: page content and animation steps.
- `dist/styles.css`: layout, visual design and responsive styles.
- `dist/script.js`: navigation, animation playback, visitor-map sizing and music controls.

Run `python3 -m http.server 4187 --bind 127.0.0.1` from `dist/` for a local preview.
Run `python3 scripts/check-public-content.py` before committing. The deployment workflow also runs this check.
For a fresh clone, set `git config core.hooksPath .githooks` and configure the generic commit identity below.
GitHub Actions publishes `dist/` from `main`.

## Content and privacy

Keep private contact details, education records, source documents, original camera files and local backups out of this repository. Use the generic `Site maintainer` / `noreply@localhost` commit identity. Review generated files and image metadata before publishing.

## Walkthroughs

The four-step video-app example is fictional and uses schematic screens with no patient data or clinical measurements. The eight-step language-model diagram explains training with authored examples, not recorded checkpoint outputs. The six-step agent diagram illustrates search, feedback and a refined query; the final loop illustrates offline retrieval evaluation, and File System remains disabled. These are explanatory animations, not live backend sessions.

All walkthroughs are directly visible, use distinct numbered colors, support manual selection and replay, pause offscreen, and respect reduced-motion preferences.

## Artwork and services

Pixel artwork is original and inspired by Stardew Valley by ConcernedApe. The site credits that visual inspiration. Spring music uses ConcernedApe’s SoundCloud player at low volume; browser autoplay rules apply. Visitor locations and counts come from MapMyVisitors and are approximate.
