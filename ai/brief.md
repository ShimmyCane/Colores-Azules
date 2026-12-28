# Colores Azules: brief

Track B (studio design). Owner: Jimmy. Status: build 37 (2026-12-28), a swipe-through palette builder; blues first, with panels for six more colour families.

## What it is
- Shows blues in rounds (16 at a time), swipe view, batches of 64, tournaments, and a palette of kept colours with names and hex codes.
- Pure colours as ROYGBIV families (12 shades each), blends of every pair, and palettes from seven harmony rules and four styles, scored and calibrated (20 palettes).
- Hearts (tap the lower-left corner of a tile), history, heat map, anchor policy (10% revisit, 90% explore).
- Settings (gear) holds the version log, export and sign-in.

## Decisions so far
- Owner only. Sign-in is to the Architecture Supabase project (`xabgankckrcuhcgdolrg`). Tables `ca_batches`, `ca_choices`, `ca_duels`, `ca_taste` (prefix `ca_`), owner-only via `platform_is_owner()`. Migration in `supabase/001_ca_tables.sql`, live.
- The page saves on the device first and syncs when signed in. Local storage keys all start `colores-azules-`.
- Photos are linked (Wikimedia search), not copied into the repo.
- Desktop: arrow keys and buttons as well as swipe and drag.
- Data files load with a version query (`?v=`) so a cached copy cannot hide a new file.

- Colour panels (build 30): `FAMILIES` in `index.html` sets each panel's hue, saturation and lightness ranges. Each panel has its own batch, tournament, palette, history and taste; blue keeps its original storage keys. Events carry `family` (a panel name, or pure, mixed, palette). The colour is chosen in settings under Spectrum, not on the main screen (owner preference). Pure colours, blends and palettes of five are Spectrum tiles beside the colours (no sub panel, no checkboxes); they sit with the blues. Every tap on a tile deals a new batch of unseen colours (owner preference), so the 8 repeat blues and their repeat check no longer happen.

- Kept means the batch in hand (owner decision, build 35): a new batch empties it, including "My palette". Hearts and tournament history are the lasting record. Nothing is deleted from the database; `KEPT_RESET` and local "since" times hide older keeps.

- Palettes of five (build 36) are learned in the page from the owner's events (`learnedPalettes`), so no taste data is committed. They replace the blue-anchor policy. Findings in `ai/palette_taste.md`; `tools/palette_taste.py` rebuilds the private log.

- Colour genome (build 37): `traits` in `index.html` turns a colour into lightness, strength and hue traits, also by time of day and weekend; `trainGenome` fits weights to every single-colour choice. Yay or nay and the guess tournament log events with family `genome`, kept apart from the colour panels.

## Open
- Learned taste for panels other than blue stays on the device (`ca_taste` holds blue only). Choices, winners and hearts sync for every panel.
- `tools/taste_analysis.py` does not split its readout by panel yet.
- Photo licences: which sources to start with (Wikimedia Commons, Unsplash, Instagram accounts).
- Tournament rules: how many winners per batch.
- Palette questions in convo v0.3 (anchor, styles, size, dominance, calibration, merge) are not yet answered.

## Graduation
- Checklist in `04 AI/graduations.md`. Target: repo `ShimmyCane/Colores-Azules` (default name, not yet confirmed), home section Architecture.
