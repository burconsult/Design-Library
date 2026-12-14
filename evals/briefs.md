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
