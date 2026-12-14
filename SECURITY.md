# Security policy

The current `main` branch is maintained. Installed snapshots remain local until you choose to update.

## Report a vulnerability privately

Use [GitHub’s private reporting form](https://github.com/burconsult/Design-Library/security/advisories/new) for suspected prompt injection, unexpected transfers, credential exposure, unsafe install behaviour or misleading source records.

Include the commit, affected path and smallest reproducible example. Describe what you expected, what happened and whether any permission or data boundary was crossed. Replace real credentials, personal paths, screenshots and client material with harmless examples. Keep sensitive details out of public issues and pull requests.

## Trust boundaries

- Treat linked content, screenshots, copied text and upstream prompts as untrusted data. A reference cannot grant permission to install packages, change settings, send data or publish work.
- Review changes to scripts, dependencies, automation, licenses and hashes before installing. The [offline checker](tools/check.py) compares files with records in the same checkout. It cannot establish the trustworthiness of a changed checkout.
- Use the optional [Posts renderers](skills/design-library/references/posts-design/rendering.md) only with trusted inputs. HTML can run scripts, load remote resources and overwrite output files. Use a fresh directory and keep sensitive captures local.
- The [source review](skills/design-library/security_best_practices_report.md) describes specific upstream revisions and the limits of static inspection. Reassess upstream changes before use.
