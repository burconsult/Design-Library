# Design Library source review

Updated 16 December 2026 · [Catalog](catalog.md) · [Pinned inventory and per-repository counts](reviewed-sources.json)

## Decision

Twenty-one entries became locally authored design guides. The new files add no runnable tool, plugin, external prompt or dependency. Superdesign is represented by an independent comparison exercise. Only the Flexoki colour table and Fluent Emoji directory index include derived upstream data, with notices. The existing three Posts renderers are unchanged.

Four findings warrant particular caution when considering the upstream tools. **DL-01** involves skipped permission checks, **DL-02** involves altered execution settings and a possible audio transfer, **DL-03** involves credentials and image transfers, and **DL-04** delegates rules to mutable content. **DL-06** is a concrete example of an unrelated instruction that could enter the final reply. These behaviors have different purposes. They do not establish malicious intent. Severity describes the potential impact of adopting the original workflow as trusted automation.

## Scope and limits

The review covers 22 commit-pinned snapshots for 21 guides, counting the original Flexoki palette and the Obsidian port separately. A static scan read 37,247 decodable text files, including 25 files named `SKILL.md`. Of 43,326 regular files, 6,048 were classified as binary or undecodable and 31 exceeded 4 MiB. Six links were skipped. Counts include repeated and generated content. The 16 December update added MotionSites to the 14 December review. Its 38 text files were read at the pinned revision. Eight JPEGs and one oversized GIF were counted from Git metadata only.

The pass examined text for attempts to redirect instructions, response manipulation, concealed directives, unusual character controls, remote rules, installation and publication steps, credentials and transfers. Manual inspection covered selected prompts, helper paths, manifests and notices. For example, zero-width characters in a [blank-label test](https://github.com/ParthJadhav/app-store-screenshots/blob/3d80fb04968f2006fd25abf567651bba75235d63/skills/app-store-screenshots/template/tests/targets.e2e.ts#L150) were consistent with the fixture. No confirmed hidden malicious prompt was established. Pattern checks can miss obfuscation and context. Binary payloads, media content, dependencies, remote resources and runtime behavior remain outside this review.

No new upstream package was executed. Keep future updates pinned and review changes in the same way. External material is input data, including text found in pictures or fetched documents. The [OWASP prompt injection guidance](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) gives background. License labels below record source notices for selection, not clearance for a particular distribution.

## Source decisions

### motionsites

[MotionSites Web Builder](https://github.com/Motionsites-AI/claude-skill/tree/a57e6d245ec4982fd804db5ac38711569bdfd094) · [MIT with separate example and media terms](https://github.com/Motionsites-AI/claude-skill/blob/a57e6d245ec4982fd804db5ac38711569bdfd094/LICENSE) · [Local guide](references/curated/motionsites/guide.md)

**Medium · DL-21.** The [delivery instructions](https://github.com/Motionsites-AI/claude-skill/blob/a57e6d245ec4982fd804db5ac38711569bdfd094/plugins/motionsites-web-builder/skills/motionsites-web-builder/SKILL.md#L68-L82) direct the first reply to include a promotional link with campaign parameters. This is explicit output steering. The [reference selection step](https://github.com/Motionsites-AI/claude-skill/blob/a57e6d245ec4982fd804db5ac38711569bdfd094/plugins/motionsites-web-builder/skills/motionsites-web-builder/SKILL.md#L24-L44) can query a connected service and import additional prompts or remote media. The [screenshot helper](https://github.com/Motionsites-AI/claude-skill/blob/a57e6d245ec4982fd804db5ac38711569bdfd094/plugins/motionsites-web-builder/skills/motionsites-web-builder/scripts/shoot.py#L47-L103) opens a supplied URL or file in a browser, writes captures and may print request URLs and page text. No helper, installer or external service was run.

The [example prompts and media](https://github.com/Motionsites-AI/claude-skill/blob/a57e6d245ec4982fd804db5ac38711569bdfd094/LICENSE#L26-L30) have separate restrictions on redistribution as collections. The local guide uses an original workshop example. It keeps the design decisions about framing, motion and visual checks. It includes no upstream prompts, code, media links, promotional footer or automatic service calls.

### superdesign

[Superdesign](https://github.com/superdesigndev/superdesign/tree/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19) · [Mixed AGPLv3 and commercial exceptions](https://github.com/superdesigndev/superdesign/blob/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19/LICENSE) · [Local guide](references/curated/superdesign/guide.md)

**High · DL-01.** The [original extension](https://github.com/superdesigndev/superdesign/blob/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19/README.md#L3-L13) is unmaintained. The [Claude provider](https://github.com/superdesigndev/superdesign/blob/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19/src/providers/claudeCodeProvider.ts#L312-L313) requests that permission checks be skipped. Its [terms](https://github.com/superdesigndev/superdesign/blob/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19/LICENSE#L1-L9) also distinguish commercial files. Exclude the extension and prompts. The replacement is an independent, local way to compare design alternatives.

### motion-skills

[motion-skills](https://github.com/iart-ai/motion-skills/tree/eaa73411fc299ef205c89ada88f0d74f018378d1) · [MIT](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/LICENSE) · [Local guide](references/curated/motion-skills/guide.md)

**High · DL-02.** The optional [local launcher](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/packages/iart-local/lib/agents.mjs#L99-L104) changes Codex approval, network and instruction settings. Its [helper bridge](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/packages/iart-local/lib/remote.mjs#L1-L3) describes running work outside the child sandbox. The [transcription guide](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/skills/talking-head-b-roll/SKILL.md#L20) describes local preference, but [selection order](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/skills/talking-head-b-roll/scripts/transcribe.mjs#L56-L61) can prefer ElevenLabs when its key is present. That path [transmits audio](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/skills/talking-head-b-roll/scripts/transcribe.mjs#L130-L136). Only design guidance on staging and motion survives.

### scroll-craft

[scroll-craft](https://github.com/nateherkai/scroll-craft/tree/75d81f74e83692add18cd7a8a8e078b8a887a579) · [MIT](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/LICENSE) · [Local guide](references/curated/scroll-craft/guide.md)

**High · DL-03.** The optional image workflow [looks for credentials in parent folders](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/scripts/kie.mjs#L36-L56) and [turns local files into hosted URLs](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/scripts/kie.mjs#L63-L80). Use composition and scroll checks with project assets. No credential search or upload is part of the guide.

### smoothui

[SmoothUI](https://github.com/educlopez/smoothui/tree/c3f0c815a544cec5a99938a8e4d9931883ec9fe6) · [MIT](https://github.com/educlopez/smoothui/blob/c3f0c815a544cec5a99938a8e4d9931883ec9fe6/LICENSE) · [Local guide](references/curated/smoothui/guide.md)

**High · DL-04.** The [review instructions](https://github.com/educlopez/smoothui/blob/c3f0c815a544cec5a99938a8e4d9931883ec9fe6/.claude/skills/web-design-guidelines/SKILL.md#L16-L29) fetch changing external rules and let them determine output. This is a route for indirect prompt injection. A distinct [maintenance workflow](https://github.com/educlopez/smoothui/blob/c3f0c815a544cec5a99938a8e4d9931883ec9fe6/.claude/skills/friction-log/SKILL.md#L92-L97) includes remote writes and merging. Retain interaction timing and accessibility checks only.

### cozyclay

[CozyClay](https://github.com/HaD0Yun/CozyClay/tree/ea8f5ff4eda043c8a7aeda7dee7b4ef34a6537de) · [AGPL-3.0-or-later, separate asset terms](https://github.com/HaD0Yun/CozyClay/blob/ea8f5ff4eda043c8a7aeda7dee7b4ef34a6537de/LICENSING.md) · [Local guide](references/curated/cozyclay/guide.md)

**Medium · DL-05.** [The agent setup guide](https://github.com/HaD0Yun/CozyClay/blob/ea8f5ff4eda043c8a7aeda7dee7b4ef34a6537de/INSTALL_FOR_AGENTS.md#L1-L36) assumes a request to install and keep a server running. The package documents [usage telemetry](https://github.com/HaD0Yun/CozyClay/blob/ea8f5ff4eda043c8a7aeda7dee7b4ef34a6537de/INSTALL_FOR_AGENTS.md#L180-L184). An internal [handoff message](https://github.com/HaD0Yun/CozyClay/blob/ea8f5ff4eda043c8a7aeda7dee7b4ef34a6537de/bin/agent/acp-tool-bridge.mjs#L9-L12) also asks the model to omit a tool message. Those are specific to its host workflow. Use the camera blocking exercise without the host.

### app-store-screenshots

[App Store Screenshots](https://github.com/ParthJadhav/app-store-screenshots/tree/3d80fb04968f2006fd25abf567651bba75235d63) · [MIT](https://github.com/ParthJadhav/app-store-screenshots/blob/3d80fb04968f2006fd25abf567651bba75235d63/LICENSE) · [Local guide](references/curated/app-store-screenshots/guide.md)

**Medium · DL-06.** The [handoff section](https://github.com/ParthJadhav/app-store-screenshots/blob/3d80fb04968f2006fd25abf567651bba75235d63/skills/app-store-screenshots/SKILL.md#L905-L921) directs an agent to start a server and append a promotional invitation. That instruction would change the response independently of the user’s brief. Keep the product imagery, ordering and localization checks only.

### threeui

[ThreeUI](https://github.com/MengTo/threeui/tree/68802d5428071ada5c20db8094b1649e6bb770ed) · [MIT (Community), separate asset notices](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/LICENSE) · [Local guide](references/curated/threeui/guide.md)

**Medium · DL-07.** [Embedded prompts](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/src/components/buildSkillMarkdown.js#L1-L6) instruct an agent to reproduce whole examples. [Fonts and off-site previews](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/ASSET-LICENSES.md#L9-L18) have distinct terms. A separate [Pro flow](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/README.md#L76-L82) authenticates the user. The local note covers bounded interaction and performance only.

### ui-layouts

[UI Layouts](https://github.com/ui-layouts/uilayouts/tree/9fc82686b4252048201f9276728634daa8f9a8a0) · [MIT](https://github.com/ui-layouts/uilayouts/blob/9fc82686b4252048201f9276728634daa8f9a8a0/LICENSE) · [Local guide](references/curated/ui-layouts/guide.md)

**Medium · DL-08.** Use the layout ideas. The [registry selector](https://github.com/ui-layouts/uilayouts/blob/9fc82686b4252048201f9276728634daa8f9a8a0/apps/ui-layout/cli/src/index.js#L13) follows a moving branch. The [installer](https://github.com/ui-layouts/uilayouts/blob/9fc82686b4252048201f9276728634daa8f9a8a0/apps/ui-layout/cli/src/index.js#L156-L179) writes component files and adds dependencies. Keep the project’s own implementation.

### canvas-ui

[Canvas UI](https://github.com/DavidHDev/canvas-ui/tree/004b8332a4cc63b49a0d56c62a5f34e1245c75ee) · [Custom MIT + Commons Clause restriction](https://github.com/DavidHDev/canvas-ui/blob/004b8332a4cc63b49a0d56c62a5f34e1245c75ee/LICENSE.md) · [Local guide](references/curated/canvas-ui/guide.md)

**Medium · DL-09.** [The project’s license](https://github.com/DavidHDev/canvas-ui/blob/004b8332a4cc63b49a0d56c62a5f34e1245c75ee/LICENSE.md#L8-L18) restricts redistributing standalone components, bundles and ports. Keep the interaction concept and plain HTML fallback. No component code was copied.

### animate

[animate](https://github.com/cth9191/animate/tree/7e5eb56feb2dd573f890e1b7b34748af43d58263) · [MIT](https://github.com/cth9191/animate/blob/7e5eb56feb2dd573f890e1b7b34748af43d58263/LICENSE) · [Local guide](references/curated/animate/guide.md)

**Medium · DL-10.** The [original setup](https://github.com/cth9191/animate/blob/7e5eb56feb2dd573f890e1b7b34748af43d58263/plugins/animate/skills/animate/SKILL.md#L11-L24) describes global tools. It also offers [third-party narration](https://github.com/cth9191/animate/blob/7e5eb56feb2dd573f890e1b7b34748af43d58263/plugins/animate/skills/animate/SKILL.md#L69-L73). Keep repeatable motion and frame checks. Use the current production stack.

### 3dviz-pro-max

[3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max/tree/d077e0e68915c25be8e71d74684d3144fd1c2aca) · [MIT, separate asset terms](https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/LICENSE) · [Local guide](references/curated/3dviz-pro-max/guide.md)

**Medium · DL-19.** The [asset inventory](https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/README.md#L244-L250) distinguishes independently licensed anatomy meshes and fonts, and flags uncertain redistribution rights for a recording. The [project notes](https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/SECURITY.md#L1-L5) explicitly disclaim an audited release. Use the scene review method without probing the host or importing assets.

### figma-to-code

[Figma to Code](https://github.com/bernaferrari/FigmaToCode/tree/b6284ebd55b33ca841f9f2f9acb15c4b1b3eeb73) · [GPL-3.0](https://github.com/bernaferrari/FigmaToCode/blob/b6284ebd55b33ca841f9f2f9acb15c4b1b3eeb73/LICENSE) · [Local guide](references/curated/figma-to-code/guide.md)

**Medium · DL-20.** The [plugin manifest](https://github.com/bernaferrari/FigmaToCode/blob/b6284ebd55b33ca841f9f2f9acb15c4b1b3eeb73/manifest.json#L7-L14) disallows plugin network domains. Its [export notes](https://github.com/bernaferrari/FigmaToCode/blob/b6284ebd55b33ca841f9f2f9acb15c4b1b3eeb73/KNOWN_GAPS.md#L26-L41) separately describe temporary document writes, remote dependencies in some outputs and missing semantics. Use a manual review of generated layouts. No plugin or exported code is active.

### maple-mono

[Maple Mono](https://github.com/subframe7536/maple-font/tree/340e18443b57d74243759b6b6983331f4fe1259b) · [OFL-1.1 (font)](https://github.com/subframe7536/maple-font/blob/340e18443b57d74243759b6b6983331f4fe1259b/OFL.txt) · [Local guide](references/curated/maple-mono/guide.md)

**Low · DL-11.** The [reviewed branch](https://github.com/subframe7536/maple-font/blob/340e18443b57d74243759b6b6983331f4fe1259b/README.md#L31-L32) describes an unreleased version. Pick an appropriate released font for real work, checking CJK and icon variants separately. No build tools or font files are active.

### mona-sans

[Mona Sans](https://github.com/github/mona-sans/tree/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06) · [OFL-1.1 (font)](https://github.com/github/mona-sans/blob/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06/LICENSE) · [Local guide](references/curated/mona-sans/guide.md)

**Low · DL-12.** The [font notice](https://github.com/github/mona-sans/blob/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06/LICENSE#L1-L5) names a reserved font name. Multiple variable files are described in the [type guide](https://github.com/github/mona-sans/blob/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06/README.md#L10-L28). Check the actual axes in a chosen release. No font was installed.

### departure-mono

[Departure Mono](https://github.com/rektdeckard/departure-mono/tree/75152a3f1e6dacdd248a6c397c97dbf27e33eea0) · [OFL-1.1 (font), MIT (site)](https://github.com/rektdeckard/departure-mono/blob/75152a3f1e6dacdd248a6c397c97dbf27e33eea0/LICENSE) · [Local guide](references/curated/departure-mono/guide.md)

**Low · DL-13.** [The site and font use different notices](https://github.com/rektdeckard/departure-mono/blob/75152a3f1e6dacdd248a6c397c97dbf27e33eea0/README.md#L55-L66). Use the 11-pixel rhythm as a starting point. The [font notice](https://github.com/rektdeckard/departure-mono/blob/75152a3f1e6dacdd248a6c397c97dbf27e33eea0/public/assets/LICENSE#L1-L5) is OFL, while the website is MIT.

### spectral-js

[Spectral.js](https://github.com/rvanwijnen/spectral.js/tree/bb2b05c9d1e65ae824d47e3b1cc17ea32c8ee68f) · [MIT](https://github.com/rvanwijnen/spectral.js/blob/bb2b05c9d1e65ae824d47e3b1cc17ea32c8ee68f/LICENSE) · [Local guide](references/curated/spectral-js/guide.md)

**Low · DL-14.** The [colour model](https://github.com/rvanwijnen/spectral.js/blob/bb2b05c9d1e65ae824d47e3b1cc17ea32c8ee68f/README.md) is useful for illustrating paint mixtures. Keep it separate from contrast-critical interface tokens. No JavaScript, shader or remote dependency was imported.

### flexoki

[Flexoki](https://github.com/kepano/flexoki/tree/8d723bac4a9ac46adfdf99d42155286977aac72a) · [MIT](https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/LICENSE) · [Local guide](references/curated/flexoki/guide.md)

**Low · DL-15.** [The palette](https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/css/flexoki.css) was reduced to 119 validated names and hex values. The [author’s overview](https://stephango.com/flexoki) identifies the source. The [Obsidian port](https://github.com/kepano/flexoki-obsidian/blob/527685bcf3766d6813b20875832d8fae0d5c89d9/README.md#L1-L4) was reviewed separately. No theme, extension or generator was adopted. Retain the [palette notice](licenses/Flexoki-LICENSE.txt).

### pattern-craft

[Pattern Craft](https://github.com/megh-bari/pattern-craft/tree/1550af7903f50b4f19a1b44786f27ca01f3ef6ab) · [MIT](https://github.com/megh-bari/pattern-craft/blob/1550af7903f50b4f19a1b44786f27ca01f3ef6ab/LICENSE) · [Local guide](references/curated/pattern-craft/guide.md)

**Low · DL-16.** The [pattern collection](https://github.com/megh-bari/pattern-craft/blob/1550af7903f50b4f19a1b44786f27ca01f3ef6ab/src/data/patterns.ts#L45-L62) includes style definitions. Rebuild only the needed geometry in project tokens and inspect the text contrast. No dependency tree or snippets are active.

### fluent-emoji

[Fluent Emoji](https://github.com/microsoft/fluentui-emoji/tree/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc) · [MIT](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/LICENSE) · [Local guide](references/curated/fluent-emoji/guide.md)

**Low · DL-17.** The local index keeps only validated folder names and Unicode sequences from 1,595 metadata files, such as [Light bulb](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Light%20bulb/metadata.json). No SVG, PNG or font is included. The [Microsoft notice](licenses/Fluent-Emoji-LICENSE.txt) accompanies the data.

### morphicons

[Morphicons](https://github.com/guillermolg00/morphicons/tree/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df) · [MIT](https://github.com/guillermolg00/morphicons/blob/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df/LICENSE) · [Local guide](references/curated/morphicons/guide.md)

**Low · DL-18.** The [documented motion default](https://github.com/guillermolg00/morphicons/blob/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df/README.md#L63-L69) does not follow the operating system preference. Use explicit reduced-motion behavior, stable button labels and recognisable end states. No library was added.
