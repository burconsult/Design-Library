# Design Library

**One Codex skill for 44 design tasks.** Ask for a concrete change, keep the project's existing design system, and check the result where people will use it.

[Browse the guides](skills/design-library/catalog.md) · [Install](#install) · [Review the sources](skills/design-library/security_best_practices_report.md) · [See the checks](https://github.com/burconsult/Design-Library/actions/workflows/check.yml)

![Two versions of a mountain trail card. The underlined link has 6.36 to 1 contrast on paper and 4.86 to 1 on black.](docs/reading-modes.svg)

> Use `$design-library` to design a reading card for light and dark mode. Keep our type scale. Choose a background, text and link colour from Flexoki. Show the link contrast for each mode.

The [Flexoki guide](skills/design-library/references/curated/flexoki/guide.md) pairs each colour with its role. The example above uses `#205EA6` on `#FFFCF0` and `#4385BE` on `#100F0F`. An underline keeps the link recognizable in both modes. The [palette](skills/design-library/references/curated/flexoki/palette.json) is available locally.

## Find a starting point

| You want to… | Start with | Check the result |
| --- | --- | --- |
| Fit checkout controls on a phone | [UI Layouts](skills/design-library/references/curated/ui-layouts/guide.md) · [SmoothUI](skills/design-library/references/curated/smoothui/guide.md) | Try a long label, an error and keyboard navigation. |
| Set type for a product interface | [Mona Sans](skills/design-library/references/curated/mona-sans/guide.md) · [Maple Mono](skills/design-library/references/curated/maple-mono/guide.md) | Check ambiguous digits and zoomed labels. |
| Explain a mechanism as the reader scrolls | [Scroll Craft](skills/design-library/references/curated/scroll-craft/guide.md) | Scrub backwards, check the joints and test reduced motion. |
| Let people inspect a 3D object | [Orbit inspection](skills/design-library/references/meng-to/3d-orbit-inspect-demo/guide.md) | Return to the same camera pose and restore keyboard focus. |
| Launch an app | [Store screenshots](skills/design-library/references/curated/app-store-screenshots/guide.md) · [Device frames](skills/design-library/references/posts-design/get-device-frames/guide.md) | Read the headline at thumbnail size and inspect the crop. |

Each short guide has a **Try it** example and a **Check** section. The [skill](skills/design-library/SKILL.md) starts with the closest match in the [catalog](skills/design-library/catalog.md) and opens more material when a separate decision calls for it. You can also read individual guides directly on GitHub.

## Install

Use a full Git clone and Python 3.10+ on macOS or Linux. The main skill needs no extra Python packages, Node.js, API keys or model settings.

```sh
git clone https://github.com/burconsult/Design-Library.git
cd Design-Library
python3 -B tools/check.py
python3 -B tools/install.py
```

The installer copies the committed skill to `~/.codex/skills/design-library` or to `$CODEX_HOME/skills/design-library` if configured. It leaves your project directories alone. Open a fresh Codex session in any project and try a small request.

> Use `$design-library` to review this checkout at 360 px. Preserve the approved copy. Give me the two changes most likely to help a keyboard user and explain how to verify them.

For a scrolling scene, try a more specific brief.

> Use `$design-library` to fix the point where the lamp arm crosses the caption. Keep native scroll and the current renderer. Check the hinge going forward and backward, then check the reduced-motion view.

**Optional rendering.** The three [posts.design helpers](skills/design-library/references/posts-design/rendering.md) prepare temporary workspaces using a POSIX shell, Node.js 20+, cached npm packages and Chromium or Chrome. The offline setup disables install scripts. Rendering a URL or HTML with remote assets can still contact a server.

### Update or remove

From the full clone, review incoming changes before installing a new snapshot.

```sh
git fetch origin
git diff HEAD..origin/main
git merge --ff-only origin/main
python3 -B tools/check.py
python3 -B tools/install.py
```

There is no automatic updater. Reinstalling an identical copy is safe. If the installer finds unfamiliar files or local changes, it stops. Back up that directory outside the skills folder and compare it with the checkout before retrying. A shallow clone can lack the history needed to recognize an older installation.

To uninstall, move the installed `design-library` directory outside the skills folder. The Git clone and your projects stay intact.

## How the library was built

- **21 Meng To guides** cover interface design, spatial scenes, animation and character work.
- **3 posts.design guides** cover reference measurement, device framing and coordinated social images.
- **20 new guides** distil techniques from reviewed sources. They include 119 Flexoki colours and an index of 1,595 Fluent Emoji names and Unicode sequences. Fonts, emoji artwork, third-party extensions and new executable skills are excluded.

The instructions follow [OpenAI’s GPT-6.3 Astra prompting guidance](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices). A brief names the desired result, the constraints to preserve and what to verify. In [four matched planning tasks](evals/briefs.md), the revised library could check colour choices locally and gave more specific camera and scroll checks. The comparison covered written plans only.

## Safety and maintenance

External examples are reference material. They cannot authorize uploads, change permissions or add unrelated instructions to the final answer. The [source review](skills/design-library/security_best_practices_report.md) explains which workflows were excluded and where the static scan stops. [Pinned revisions](skills/design-library/reviewed-sources.json) and [import hashes](skills/design-library/sources.lock.json) make updates reviewable.

Read [Contributing](CONTRIBUTING.md) for the offline tests and guide format. Use [private security reporting](SECURITY.md) for a potential vulnerability.

## Credits and licenses

The included source notices cover [Meng To](skills/design-library/licenses/MengTo-LICENSE.txt), [posts.design](skills/design-library/licenses/posts-design-LICENSE.txt), [Steph Ango’s Flexoki](skills/design-library/licenses/Flexoki-LICENSE.txt) and [Microsoft Fluent Emoji](skills/design-library/licenses/Fluent-Emoji-LICENSE.txt). Check the terms of linked tools, fonts and assets separately.

The original guides and repository tools have no separate license at present.
