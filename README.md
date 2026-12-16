# Design Library

**One Codex skill for 47 design tasks.** Shape a page, tune typography, choreograph motion or design the controls around a 3D scene. Each guide gives you a small example and a way to check the result.

[Browse the guides](skills/design-library/catalog.md) · [Choose a library](#choose-a-library) · [Install](#install) · [Run the examples](examples/README.md) · [See the checks](https://github.com/burconsult/Design-Library/actions/workflows/check.yml)

## Pelagic · a field guide that fits a phone

[![Pelagic’s first plate pairs the title Atlantic Puffin and three measurements with an engraved bird in front of a vermilion sun.](docs/pelagic.jpg)](examples/README.md#pelagic)

[Both phone layouts](examples/README.md#pelagic) · [HTML](examples/pelagic/index.html) · [CSS](examples/pelagic/plates.css) · [Illustrated pages guide](skills/design-library/references/meng-to/design-neoclassical-pages/guide.md)

Turn the page from the puffin to the [northern gannet](docs/gannet-phone.jpg) and watch the tip of its long bill. To keep both portraits intact, the title moves above the bird on a phone and the measurements sit below. The text stays selectable and the plate links work without JavaScript.

> Use `$design-library` to turn these two prints into a field guide. Keep the entire bill in view. Let me turn the page with the keyboard and check the longest name at 320 px.

## Courtyard · two libraries, one light study

[![A movable divider crosses a ceramics gallery. The left wall is in deep shade and reflected light warms the right side.](docs/courtyard.jpg)](examples/README.md#courtyard)

[Comparison controls](examples/courtyard/index.html) · [Slider logic](examples/courtyard/study.js) · [Aligned images guide](skills/design-library/references/meng-to/reveal-ink-on-hover/guide.md) · [Blender scene](https://github.com/burconsult/3D-Library/blob/main/skills/3d-library/scripts/courtyard.py)

[3D Library](https://github.com/burconsult/3D-Library) supplies two renders from the same camera. Design Library turns them into a comparison you can operate with a pointer or keyboard. In the [local demo](examples/README.md#courtyard), drag the divider across the bowl. Its glaze brightens while the rim stays put.

> Use `$3d-library` to render the same room with zero and up to four light bounces. Use `$design-library` to compare the two frames on a phone. Keep the crop fixed and make each view available with one tap.

## Reading modes · check the link colour

![Two versions of a mountain trail card. The underlined link has 6.36 to 1 contrast on paper and 4.86 to 1 on black.](docs/reading-modes.svg)

> Use `$design-library` to design a reading card for light and dark mode. Keep our type scale. Choose a background, text and link colour from Flexoki. Show the link contrast for each mode.

The [Flexoki guide](skills/design-library/references/curated/flexoki/guide.md) pairs each colour with its role. The example above uses `#205EA6` on `#FFFCF0` and `#4385BE` on `#100F0F`. An underline keeps the link recognizable in both modes. The [palette](skills/design-library/references/curated/flexoki/palette.json) is available locally.

## How far can the idea go?

Tell the skill in your own words. “Keep the structure and add a little spice” might change a single gesture. “Rethink how people browse” opens up the layout. “Go totally nuts, you decide” gives it room to invent the experience. You can also open up one part and protect another. If the difference matters and the brief leaves it unresolved, the skill asks one concrete question.

Try **Night Garden**. What if the shadow of a flower opened before the flower did? Pick an hour in the [offline poster](examples/night-garden/index.html). The bud stays closed. The shadow unfurls. Switch on **Show proportions** or **Greyscale** to see how the composition holds together.

[![Night Garden poster with a closed scarlet bud beside a fully open violet shadow at 22:00.](docs/night-garden.jpg)](examples/README.md#night-garden)

[Creative direction](skills/design-library/references/foundations/creative-direction/guide.md) helps find a premise specific to your project. [Composition and colour](skills/design-library/references/foundations/composition/guide.md) tests the result against the content, from white space and type to colour contrast and the golden mean.

## Find a starting point

| You want to… | Start with | Check the result |
| --- | --- | --- |
| Fit checkout controls on a phone | [Design-first UI](skills/design-library/references/meng-to/design-first-ui-prompting/guide.md) · [SmoothUI](skills/design-library/references/curated/smoothui/guide.md) | Try a long label, an error and keyboard navigation. |
| Build a cinematic landing page or write a builder prompt | [MotionSites](skills/design-library/references/curated/motionsites/guide.md) | Follow the subject through the entire crop. Try the main action before playback and with media blocked. |
| Browse a row of projects | [UI Layouts](skills/design-library/references/curated/ui-layouts/guide.md) | Tab to the final project and check its action is fully visible. |
| Set type for a product interface | [Mona Sans](skills/design-library/references/curated/mona-sans/guide.md) · [Maple Mono](skills/design-library/references/curated/maple-mono/guide.md) | Check ambiguous digits and zoomed labels. |
| Explain a mechanism as the reader scrolls | [Scroll Craft](skills/design-library/references/curated/scroll-craft/guide.md) | Scrub backwards, check the joints and test reduced motion. |
| Let people inspect a 3D object | [Orbit inspection](skills/design-library/references/meng-to/3d-orbit-inspect-demo/guide.md) | Return to the same camera pose and restore keyboard focus. |
| Launch an app | [Store screenshots](skills/design-library/references/curated/app-store-screenshots/guide.md) · [Device frames](skills/design-library/references/posts-design/get-device-frames/guide.md) | Read the headline at thumbnail size and inspect the crop. |

Each short guide has a **Try it** example and a **Check** section. The [skill](skills/design-library/SKILL.md) starts with the closest match in the [catalog](skills/design-library/catalog.md) and opens more material when a separate decision calls for it. You can also read individual guides directly on GitHub.

## Choose a library

Each skill works on its own. Start with what needs to change. The same launch film can involve three different jobs.

| Request | Start with | Check |
| --- | --- | --- |
| Fit the finished film into the page without obscuring the booking link. | [`$design-library`](skills/design-library/SKILL.md) | The link works at phone width with playback blocked. |
| Fix a handle that separates from a mug as it turns. | [`$3d-library`](https://github.com/burconsult/3D-Library) | Both ends of the handle stay attached throughout the turn. |
| Cut the reveal to a line of dialogue and add captions. | [`$video-library`](https://github.com/burconsult/Video-Library) | The saved cut holds sync and the captions clear the product. |

For a combined brief, agree on the crop and room for text before rendering the shot. Use the edit’s frame rate, cut points and audio cues. Check the final movie again inside the real page.

## Install

Use a full Git clone and Python 3.10+ on macOS or Linux. The main skill needs no extra Python packages, Node.js, API keys or model settings.

```sh
git clone https://github.com/burconsult/Design-Library.git &&
cd Design-Library &&
python3 -B tools/check.py &&
python3 -B tools/install.py
```

The installer copies the committed skill to `~/.codex/skills/design-library`. If you set `CODEX_HOME`, use an absolute path. The skill then goes in `$CODEX_HOME/skills/design-library`. The examples and browser checks stay in the clone. Open a fresh Codex session in any project and try a small request.

> Use `$design-library` to review this checkout at 360 px. Preserve the approved copy. Give me the two changes most likely to help a keyboard user and explain how to verify them.

For a scrolling scene, try a more specific brief.

> Use `$design-library` to fix the point where the lamp arm crosses the caption. Keep native scroll and the current renderer. Check the hinge going forward and backward, then check the reduced-motion view.

For a prompt you can paste into another builder, name the tool and the parts of the page that must stay intact.

> Use `$design-library` and the MotionSites guide. Write only a v0 prompt for our cinema homepage hero. Use the supplied trailer and still. Keep the existing showtimes picker usable on a phone even when playback is blocked.

**Optional rendering.** The three [posts.design helpers](skills/design-library/references/posts-design/rendering.md) prepare temporary workspaces using a POSIX shell, Node.js 20+, cached npm packages and Chromium or Chrome. The offline setup disables install scripts. Rendering a URL or HTML with remote assets can still contact a server.

### Update or remove

From the full clone, review incoming changes before installing a new snapshot.

```sh
git fetch origin && git diff HEAD..origin/main
```

After reviewing the diff, fast-forward your local `main` and install the checked version.

```sh
git merge --ff-only origin/main &&
python3 -B tools/check.py &&
python3 -B tools/install.py
```

There is no automatic updater. Reinstalling an identical copy is safe. If the installer finds an unfamiliar or edited installation, compare it with the checkout and move the old directory outside the skills folder before retrying. A shallow clone can lack the history needed to recognize an older installation.

To uninstall, move the installed `design-library` directory outside the skills folder. The Git clone and your projects stay intact.

## How the library was built

- **2 original guides** connect creative freedom with the foundations of composition.
- **21 Meng To guides** cover interface design, spatial scenes, animation and character work.
- **3 posts.design guides** cover reference measurement, device framing and coordinated social images.
- **21 curated guides** distil techniques from reviewed sources. They include 119 Flexoki colours and an index of 1,595 Fluent Emoji names and Unicode sequences. Fonts, emoji artwork, third-party extensions and new executable skills are excluded.

The instructions follow [OpenAI’s GPT-6.3 Astra prompting guidance](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices). A brief names the desired result, the constraints to preserve and what to verify. In [four matched planning tasks](evals/briefs.md), the revised library could check colour choices locally and gave more specific camera and scroll checks. The comparison covered written plans only.

## Safety and maintenance

External examples are reference material. They cannot authorize uploads, change permissions or add unrelated instructions to the final answer. The [source review](skills/design-library/security_best_practices_report.md) explains which workflows were excluded and where the static scan stops. [Pinned revisions](skills/design-library/reviewed-sources.json) and [import hashes](skills/design-library/sources.lock.json) make updates reviewable.

Read [Contributing](CONTRIBUTING.md) for the offline tests and guide format. Use [private security reporting](SECURITY.md) for a potential vulnerability.

## Credits and licenses

The included source notices cover [Meng To](skills/design-library/licenses/MengTo-LICENSE.txt), [posts.design](skills/design-library/licenses/posts-design-LICENSE.txt), [Steph Ango’s Flexoki](skills/design-library/licenses/Flexoki-LICENSE.txt) and [Microsoft Fluent Emoji](skills/design-library/licenses/Fluent-Emoji-LICENSE.txt). Check the terms of linked tools, fonts and assets separately.

The original guides and repository tools have no separate license at present.
