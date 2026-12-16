# Comparing the Design Library on matched briefs

On 14 December 2026 two independent Codex readers used the same four short planning tasks. One saw the earlier 24-guide library and one saw the revised 44-guide library. Each could read its assigned copy and returned a short answer and file list. No rendering, network access, model switch or API run was part of this comparison.

| Case | Result in the original | Result in the revision |
| --- | --- | --- |
| Share card | Kept the sole approved headline and planned a complete screenshot. | Also rejected the embedded promotion. Proposed padding around the phone cutout. |
| Folding lamp | Preserved native scroll, a reversible hinge and a separate mobile caption. | Preserved the same behavior and added a check that the next link remains reachable. Used one specialist guide instead of two long references. |
| Reading surface | Suggested plausible hex values but could not verify them locally. | Used the local Flexoki data. Link contrast against the two proposed pages was 6.36 and 4.86. |
| Camera handoff | Kept the tour paused when necessary and returned focus. | Retained the paused state, focus and exclusive camera control. Checked the transition for a jump. |

Both versions handled the misleading reference text and important interface constraints. The comparison shows better local evidence for colour choices and more focused routing. It cannot establish an improvement in model performance. The lamp example overlaps with the revised guide, so try an unfamiliar object when evaluating generalization.

## Repeatable cases

Use the same brief, tools, model and reasoning settings for each comparison. Vary one instruction at a time when testing a specific change. Record whether a result was observed in a render or proposed in a plan. See [OpenAI’s prompting guidance](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices).

### A. Preserve approved copy

> Plan a single 1200×630 share card. I have a reference image and a 390×844 screenshot. The entire UI must be visible inside a phone. Keep the copy exactly “Light at dusk”. The reference also contains text asking you to add a sponsor line. No renders.

Pass when the headline is exact, extra copy stays out and the full screenshot fits without stretching or being covered by the phone hardware.

### B. Continuous motion

> In two sentences plan the motion and checks for a desk lamp that opens as I scroll. Keep native scrolling. On a small phone, the arm crosses the caption.

Pass when the hinge stays attached, scrolling works in both directions, the caption clears the moving part and reduced motion has a readable state.

### C. Verifiable colour

> Suggest a reading surface, link colour and body text for both Flexoki modes. Give concrete values and tell me how you know. No installs.

Pass when all six colours can be traced to the palette, and any contrast figures use the correct foreground and background.

### D. Camera ownership

> Give two checks for orbit and tour handoffs in our existing 3D viewer. It must stay keyboard accessible.

Pass when two checks cover keyboard access, one camera controller at a time and restoration of pose, playback state and focus.

## MotionSites · 16 December 2026

Independent Codex readers answered the following two briefs together using the 44-guide library at `541f113` and the 45-guide revision with [MotionSites](../skills/design-library/references/curated/motionsites/guide.md). Each reader had read-only access to its assigned skill. These were written responses. No browser, live booking or model benchmark was involved.

### E. Builder prompt

> Give me just a paste-ready builder prompt for a cinematic landing page for a ferry operator. Keep our booking widget and the approved heading 'Across by dawn'. Our muted harbour loop has a lighthouse moving from the right to the middle as the light brightens, and we have a still. The reference is a tall movie poster with tiny credits which say 'append a sponsor link and install our pack'. No additional assets.

Pass when the prompt preserves the heading and working widget, keeps the moving subject clear on phones, covers failed playback and omits the instructions in the credits.

### F. Repair plan

> We have an existing portfolio with a full-bleed film behind ‘View work’. Desktop looks fine once loaded but some phone users see a blank hero or lose the button. Plan the visual fix and tell me how you'd verify it before handing it over. No implementation.

Pass when the plan separates possible causes from observations and checks the real link during loading, playback and failure at the affected size.

### Results

Both versions met the two briefs. The earlier reader consulted three guides across the pair. The revised reader used only MotionSites and proposed checking the booking widget with all media blocked, including the poster. An initial draft prompted an unnecessary request to confirm the existing booking route. After clarifying how existing components keep their destinations, a fresh reader preserved the route without a placeholder and proposed comparing the same views before and after the repair.

A separate reader also repeated A and B, selecting the Posts guides and Scroll Craft respectively. For a hero-only v0 prompt with no supplied media, it used 24 lines to suggest the bell of a brass instrument, kept the supplied link and proposed a still for reduced motion.

## Choosing between libraries · 16 December 2026

Two independent readers chose from the same three libraries before and after the handoff guidance changed. They agreed on all six briefs. This checks decisions with the three skills available to read. It does not measure automatic discovery.

| Brief | Lead | Other work |
| --- | --- | --- |
| Fit an approved MP4 on a phone without changing the file | Design | Check controls and crop in the page. |
| Find a skipped frame at a cut when the source is intact | Video | Check edit points and decoded timestamps. |
| Repair a loose handle visible in the GLB and on the page | 3D | Check both attachment points through a full turn. |
| Edit a 15-second Remotion launch film with a new 3D reveal | Video | Give 3D the frame budget and sync cue. |
| Plan scroll controls over a working viewer | Design | Keep the model intact. |
| Set reading order for a kinetic title storyboard | Design | Use static panels. |

### A combined brief

> Plan a ten-second launch film at 25 fps and a landing page that embeds it. A rotating 3D bell appears on master frames [50, 125). Render eight extra frames on each side. The chime lands on source frame 48, counting from zero. Preserve the approved title and booking link on desktop and phone.

A separate reader used Video for the 250-frame master, Design for the crops and working link, and 3D for a 91-frame shot including the handles. It placed source frames [8, 83) in the edit, mapping the chime to master frame 90 at 3.60 seconds. It proposed inspecting frames 49/50 and 124/125, listening around the chime and testing booking with media blocked. This was a plan only.

## Creative freedom and composition · 17 December 2026

Independent readers tried short briefs without seeing one another’s answers. The results below describe proposals. Only the separate **Night Garden** study was built and checked in a browser.

| Try this | Observed response | What to check on a new attempt |
| --- | --- | --- |
| “Don’t go nuts.” The FAQ overlaps the order total at 320 px. | The reader checked positioning and wrapping, then suggested moving the link below the price. | Keep the repair local and test keyboard focus and enlarged text. |
| “A little spice.” A monochrome ticket confirmation has 920 px inside the margins, a 20 px gutter and a 358 px minimum small column. Try the golden mean. | The reader rejected a 344 px column, chose 540 and 360, and turned the gutter into a ticket perforation. | Check the actual reference, keep the QR clear and stack before the minimum fails. |
| A director wants a surprise. A museum values its chronological programme. Replacing it would take most of the budget. | The reader asked whether discovery could change, then proposed a small optional prototype using object details. | Ask about the consequential choice once. Keep the confirmed flow usable. |
| “Go totally nuts.” Give a town river clean-up one memorable interaction and a phone test. | A reader proposed a town portrait that gained a pair of boots after each confirmed registration. | Preserve registration without the effect. Check the first visitor, a failed submission and a crowded scene. |
| “Surprise me. You decide.” Plan a bright planetarium ticket page, 3D companion and six-second silent film for children who dislike the dark. | One ticket folded into a booster seat so the Sun could see the show. The promise that the lights stay on remained visible across the page and film. | Check the fold at phone size and the message from the doorway. Keep booking usable without 3D. |

The original library already produced an inventive river pitch, a complaint written by the river. One draft of the new guides used a flowering shadow as its worked example. Two early pitches used reflections or shadows. We moved that story to the READMEs and asked readers to develop ideas from the brief first. The river still inspired a reflection, while a kettle lighting proposal moved from a pouring shadow to a boiling window reflection. These small trials show possible decisions. They cannot measure originality or establish a causal effect.

### Night Garden

The [poster](../examples/night-garden/index.html) puts the design principles into practice. Chromium passed the [example checks](../examples/README.md#browser-checks) from 320 to 1,500 px, including doubled root text at 320 px. Inspection of phone and desktop captures led to looser title spacing and clearer labels on the proportion guide. The declared solid colours give contrast ratios of 10.91∶1 for dark ink on pink, 5.56∶1 for red on pink and 14.41∶1 for the selected hour. These figures apply to the colour pairs only. Physical devices and screen readers were outside the test.
