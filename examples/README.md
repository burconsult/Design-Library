# Try the designs

Open any example’s `index.html` in a browser from the [repository clone](../README.md#install). Keep its neighbouring files together. All three run offline without a build, a local server or a Codex installation. GitHub displays the source and the screenshots.

## Pelagic

Open [pelagic/index.html](pelagic/index.html). Tab to **Next plate** and press Enter. The link changes the URL fragment, so the browser’s Back button returns to the first bird. Each plate has its own heading, image description and measurements.

| Atlantic Puffin · 390 px | Northern Gannet · 390 px |
| --- | --- |
| ![Puffin page with the name above the entire illustration and the three measurements below it.](../docs/puffin-phone.jpg) | ![Gannet page with the long bill clear of the heading and the previous plate link below the measurements.](../docs/gannet-phone.jpg) |

Narrow the [wide layout](../docs/pelagic.jpg). The measurements first move below the two columns. On a phone the title, portrait, figures and link form a single column. Try doubling the default text size. Each number should stay with its unit. The [stylesheet](pelagic/plates.css) uses the available width of the guide, so it can also fit inside a wider page.

The two illustrations were generated for this example with OpenAI ImageGen. The wordmark, rules, navigation and text are HTML, SVG and CSS. Scientific names and measurements come from The Wildlife Trusts’ [puffin](https://www.wildlifetrusts.org/wildlife-explorer/birds/seabirds/puffin) and [northern gannet](https://www.wildlifetrusts.org/wildlife-explorer/birds/seabirds/northern-gannet) accounts. The portraits have independent scales.

## Courtyard

Open [courtyard/index.html](courtyard/index.html). Choose **Direct**, **Split** or **Bounce**, or drag across the image. Tab to the slider and use the arrow keys for small changes. Home shows the full bounced frame and End shows the full direct frame.

[![The divider cuts between two vessels, with the same plinth running through both views.](../docs/courtyard.jpg)](courtyard/index.html)

Watch the edge of the plinth while moving the divider. Both images occupy the same rectangle. The [CSS](courtyard/study.css) clips the top image without changing its size. The [script](courtyard/study.js) moves the divider and hides a label when it can no longer fit on its own side. With JavaScript disabled, the two frames remain visible in a fixed split.

The [3D Library exercise](https://github.com/burconsult/3D-Library/blob/cb3d7b7e9a724c509a6e85381ad7cfb89336fdfe/evals/briefs.md) explains how to rebuild the scene. The local WebP files are lossless copies of its [zero-bounce](https://github.com/burconsult/3D-Library/blob/cb3d7b7e9a724c509a6e85381ad7cfb89336fdfe/docs/direct.png) and [up-to-four-bounce](https://github.com/burconsult/3D-Library/blob/cb3d7b7e9a724c509a6e85381ad7cfb89336fdfe/docs/bounce.png) renders.

## Night Garden

Open [night-garden/index.html](night-garden/index.html) in a current browser. Try 20:00, 21:00 and 22:00 by touch or with the arrow keys. The same bud casts three different silhouettes. The printed caption follows the selected hour. This is a fictional poster study. No booking is made.

**Show proportions** marks the golden section inside the side margins. At desktop width the left column holds the title and times while the right gives the shadow room to open. On a phone the guide is still available for comparison, but the design stacks so neither column has to squeeze. Try **Greyscale** to check the relative weight of the red title, dark flower, selected time and warm ground. The underline keeps the choice visible without colour.

The original illustration uses inline SVG. [CSS](night-garden/print.css) uses `:has()` and container queries to show the selected state and change the layout. No images, fonts or scripts are downloaded.

## Browser checks

The optional [check script](../tools/check-examples.cjs) uses Node.js, a locally resolvable `playwright` package and full Chromium. From the repository root, run the first command to check all three examples. Run the second only to replace the five JPEG captures in `docs/`.

```sh
node tools/check-examples.cjs
node tools/check-examples.cjs --capture
```

The checks cover eight widths from 320 to 1,500 CSS pixels, plus 320 px with a doubled root font size. They exercise links, history, keyboard input, emulated taps, presets, dragging, all three flower states, the guide ratio and greyscale. Check the captures visually as well. System fonts can change line lengths across platforms.
