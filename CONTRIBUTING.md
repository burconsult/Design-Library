# Contributing to Design Library

Start with a real request the [catalog](skills/design-library/catalog.md) handles poorly. An improvement to an existing guide is usually easier to use than a second guide for the same decision.

## Change one design decision

1. Give the guide a short opening that says when it helps. Put a concrete example under **Try it**, then describe an observable result under **Check**. Include an awkward case such as a narrow viewport, failed input or a reversed animation.
2. For a new source, pin a commit and review its instructions, helper scripts, dependency installation, network calls, permission changes, licensing and asset requirements. Document the decision and limits in the [review](skills/design-library/security_best_practices_report.md) and [inventory](skills/design-library/reviewed-sources.json).
3. Put guides based on reviewed sources under `skills/design-library/references/curated/<name>/guide.md`. Use `references/foundations/<name>/guide.md` for original design principles that span tasks. Link each one once in the catalog. Keep the existing root `SKILL.md` as the single entry point.
4. Retain upstream notices and record source revisions and local hashes for imported data. Explain any changed hash in the pull request. Keep third-party instructions, binaries, personal examples and credentials out of new guides.
5. Update counts where needed. Run the checks below and try the closest [sample brief](evals/briefs.md) plus one unfamiliar case.

## Check a change

Run these commands from the repository root with Python 3.10+ and Git. Both work offline. The installation tests use temporary Git repositories and a temporary Codex home.

```sh
python3 -B tools/check.py
python3 -B -m unittest discover -s tests -v
```

The first command checks the skill structure, catalog, local file links, imported data and source hashes. The tests cover repository documentation, repeat installs, upgrades, unexpected edits and recovery. Neither command runs the optional Posts renderers.

For changes to the README demos, follow the [browser checks](examples/README.md#browser-checks) and inspect the desktop and phone captures. Keep demo assets outside the installed skill.

In your pull request, include the brief, the decision that changed and what you verified. Separate observed results from checks that still require a browser or device. Use synthetic fixtures or material cleared for publication. Report sensitive issues through the [security policy](SECURITY.md).
