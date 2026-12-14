# Rendering launch graphics locally

Use a fresh directory for each job. From the design-library folder, choose one name and run the following in a shell. Set `kind` to `copy-post-style`, `get-device-frames` or `x-strips`.

```sh
kind=copy-post-style
work=$(sh scripts/prepare-posts.sh "$kind") && cd "$work" && pwd
```

[prepare-posts.sh](../../scripts/prepare-posts.sh) copies only the selected helpers and the license to a private temporary folder. It unpacks Playwright 1.65.2 and its core package from the existing npm cache with lifecycle scripts disabled. This setup uses Node 20 or newer. It leaves dependencies out of the library and product repositories.

Use the cached Chromium build. If unavailable, an installed Chrome can be selected with `CHROME=chrome` for the render command. If the cache is missing, check for an existing compatible local environment or seek approval for the specific downloads needed. Planning, reference analysis and briefs can proceed independently.

Copy inputs into the new folder or use absolute file paths. Use trusted, locally authored HTML. Escape text taken from outside sources, especially in the strip template, which inserts HTML directly. Keep private images local. Use an authorized URL only when a live capture is needed. Output paths can be overwritten.

## One social image

Use [copy-post-style](copy-post-style/guide.md) to turn the measurements into a style card. Build `card.html` with the project's own assets, choosing the size for the destination. For a 1200 × 630 example, run these in the prepared directory.

```sh
node measure.mjs image reference.png measurements
node measure.mjs render card.html card.png --size 1200x630
node measure.mjs compare reference.png card.png compare.png
```

Check the comparison at phone size. Resolve any font or clipping warnings. Distinguish measured values from estimates.

## One framed screenshot

Follow [get-device-frames](get-device-frames/guide.md). For a phone example, run the following with the original screenshot.

```sh
node frame.mjs screenshot.png framed.png --device phone --width 900
```

The local helper calculates scale from the rounded viewport width to preserve the requested pixel width. Its screen can crop an image with different proportions. When the complete UI must remain visible, use a matching capture or fit the original onto a padded canvas at the screen ratio before framing. Inspect the dimensions, four corners and any crop near the camera or bottom edge. Report hidden page elements and simulated browser or device details.

## A strip set

Follow [x-strips](x-strips/guide.md). The prepared `strips.html` is an editable copy of the [template](x-strips/template.html) with the Google Fonts link removed. Supply local fonts if the exact face matters. Replace the example data and placeholder image paths in `SET` with real inputs, removing unused optional icons.

```sh
node render.mjs strips.html out/
```

Check all numbered 638 × 3996 PNGs, `feed.png` and `row.png`. Treat overflow messages, visible red outlines and broken images as failures even when the process succeeds.

## Finish the job

Transfer the requested assets, editable sources and required local dependencies to the agreed output location before discarding temporary work. Exclude `node_modules` and private references from shared deliverables. Publishing is a separate action.

