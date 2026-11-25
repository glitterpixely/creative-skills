# Kling Image 4.0 Review & Repair

Audit the user's rendered image(s) against the exact brief, reference bindings, and live platform settings. Never claim text legibility, spelling accuracy, or native 8K sharpness is verified from a low-res thumbnail alone—inspect full-resolution crops for dense typography, faces, and fine textures.

## 1. Pre-Generation Checklist

- **Mode & Toolbar Alignment**: Confirm whether the task belongs in **Default Mode** (1–9 outputs; Style Library + Globe + `TT` Font), **Series Mode** (`Auto` or 2–10 outputs; Style Library only—no `TT` Font or Globe), or **`Skill` Mode** (`Product Detail Page` / `Web Design` with Layer Editing).
- **Hard Caps**: <=10 reference images, <=15,000 prompt tokens, <=2,000 rendered text characters, supported language among the 7 official languages (ZH-Hans, ZH-Hant, EN, JA, KO, ES, PT).
- **RGC Reference Contract (`arXiv:2611.04916` §4.2)**: Every reference image has one scoped role; unwanted reference clothes, poses, backgrounds, sketch lines, or studio rigs are excluded **by name**; reference-owned traits are not contradicted in prose; all residual facts (pose, framing, lighting, materials) are explicit.
- **Typography & Language Lock**: Every on-canvas word is inside `"quotation marks"` within a named spatial zone; single-language UI/web/detail pages include an explicit target-language-only lock (no stray Chinese/foreign labels).
- **Resolution Economy**: Draft complex layouts and dense copy at `2K HD` or `4K UHD` before burning credits on `8K UHD [VIP]`.

## 2. Post-Generation Inspection Protocol

Inspect at **full resolution (100% zoom)** across five checkpoints:
1. **Typography & Script Purity (`TextPecker` lens)**: Check every character for spelling, stroke distortion, kerning collapse, duplicated words, or stray non-target characters. Remember: minor copy fixes can be repaired via Kling's built-in **Edit Text** / **Layer Editing** without regenerating the entire composition.
2. **Reference Fidelity & Integration (`MultiRef-Compass` lens)**: Verify identity/product geometry matches the reference *and* that lighting, color bounce, and contact shadows match the new scene (no stiff cutout/paste look).
3. **Color & Optical Accuracy**: Verify HEX-specified regions hit the right hues without bleeding onto adjacent objects, and check for green-screen spill, sketch residue, or over-sharpened HDR halos.
4. **Anatomical & Casting Individuality**: Inspect hands, eyes, teeth, jewelry, and (in group/series renders) whether characters stay distinct instead of collapsing into same-face clones.
5. **Cross-Frame Series Continuity**: Compare all frames side by side for wardrobe, prop custody, lighting direction, palette, and architecture continuity—especially before loading frames into **Kling 4.0 Video Multi-Keyframes**.

## 3. Failure-to-Repair Diagnostic Table

| Observed Mismatch | Smallest Targeted Revision |
| --- | --- |
| **Stray Chinese or wrong-language text on English UI/poster** | Add explicit language-lock clause (`All headings, buttons, labels, and text must be in English only. Do not include any Chinese characters anywhere.`) or fix the single label with **Edit Text** / **Layer Editing**. |
| **Small text garbles or paragraphs crowd the grid** | Split unbroken copy into explicitly named spatial zones (`Top Banner`, `Left Column`, `Spec Table`), trim redundant words well under 2,000 chars, select one of the **76 `TT` official fonts** (or upload a font ref in Default Mode), and bump to `4K UHD` or `8K UHD`. |
| **Product/face drifts or hybridizes across multiple references** | Reduce reference count to only necessary assets, declare one non-overlapping role per `@Image`, exclude unwanted reference backgrounds/clothes **by name**, and delete competing text descriptions of reference-locked geometry. |
| **Reference looks pasted-in / flatly lit** | Specify exact light direction, ambient color bounce on skin/materials, contact shadows on the supporting surface, and matching lens depth of field. |
| **Group portrait or cast sheet suffers from same-face syndrome** | Rewrite with explicit per-character anatomical contrast (face shape, nose bridge, eye shape, age lines, hairline, build) and add `"distinct silhouettes, proportions, and unconventional features"`. |
| **Series Mode frames drift in wardrobe, lighting, or setting** | Move shared world/lighting/palette/wardrobe specs into one top **Global Anchor** paragraph, use persistent entity names across every numbered beat, and add explicit continuity hooks (`same doorway`, `continuing directly from 03`). |
| **Sketch lines, white-clay shading, or green-screen rigs leak into final** | Explicitly name every proxy/studio object to remove (`Do not retain sketch lines, white paper, green screen, metal trusses, or white softboxes`), define physical surface materials, and add a compact `Avoid:` tail. |
| **HEX recolor bleeds onto other objects or alters composition** | Prepend `Change only the colors of the specified objects. Preserve original composition, lighting, and reflections.` and list one `Replace the [object] color with HEX#...` line per target. |
| **Optical / VFX edit regenerates the subject or moves the camera** | Prepend `Without changing any original content, subjects, composition, camera position, or spatial perspective... Do not add, remove, or reposition any elements.` and restrict instructions solely to the optical/VFX effect. |
| **Long-form Product Detail Page / Web Design bands collide** | Explicitly separate top-to-bottom bands (`Band 1`..`Band 4`) with breathing room/margins and use the dedicated **`Skill: Product Detail Page`** or **`Skill: Web Design`** mode so Layer Editing splits sections cleanly. |
