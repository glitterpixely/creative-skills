---
name: kling-image-4-prompting
description: Write, optimize, audit, and repair Kling Image 4.0 prompts using live-verified platform limits, unified autoregressive layout rules, HEX/RGB color locking, percentage frame occupancy, character casting sheets, typography & font-library controls (up to 2,000 chars), Series Mode storyboards (up to 10 consistent frames bridging into Kling 4.0 Video keyframes), Long-Form Product Detail Pages & Web Design (with layer editing), and non-destructive sketch/white-clay/green-screen/optical transformations. Invoke whenever the user requests a Kling Image 4 or Kling Image 4.0 prompt, image edit, storyboard set, poster/typography layout, product page, web prototype, or Element Library character design.
---

# Kling Image 4 Prompting

Turn a user brief and supplied reference images into a structured, paste-ready **Kling Image 4.0** prompt with separately stated UI settings and reference bindings. Enforce single-owner reference scoping, authority consistency, concrete physical/material specs, exact quoted typography, language locks, and verified platform limits before delivery.

Read [`references/capabilities.md`](references/capabilities.md) for the live-audited Kling Image 4.0 specification and UI ledger (primary source: `Kling Image 4.0 Is Here!`, `2026-11-17`, verified in-browser `2026-11-24`), and [`references/architecture-research.md`](references/architecture-research.md) for Kuaishou's unified architecture notes and companion research (`arXiv:2611.04916`, `KwaiMind` `arXiv:2609.26375`, `TextPecker` `arXiv:2602.20903`).

## 1. Mode & Hard Budget Decision Tree

### Step 1A: Verify Live-Audited Budgets (`references/capabilities.md`)

| Dimension | Documented / Live-Verified Limit | Enforcement Rule |
| --- | --- | --- |
| **Modes** | **Default Mode** (single/batch), **Series Mode** (coherent sets), **Skill Mode** (`Product Detail Page`, `Web Design`) | Pick one mode explicitly; do not mix Series Mode instructions with Default-only UI controls. |
| **Output Count** | Default Mode: **1–9**; Series Mode: **`Auto` or 2–10** (default 6) | Never ask for >10 consecutive frames in one Series Mode call. |
| **Resolution** | Native **2K HD**, **4K UHD [VIP]**, **8K UHD [VIP]** | Draft layout/text at 2K or 4K; promote to native 8K for print, micro-text, architecture, or heavy crops. State resolution in external `Settings`. |
| **Aspect Ratios** | `Auto`, `9:16`, `2:3`, `3:4`, `1:1`, `4:3`, `3:2`, `16:9`, `21:9` + Long-Form vertical (`Product Detail Page` / `Web Design`) | Compose for the target ratio; keep ratio outside the prompt block. |
| **Reference Images** | **<=10 reference images** per input (add via `@` in the live UI) | Enforce the 10-image cap and keep active references lean with non-overlapping roles. |
| **Prompt Input Cap** | **<=15,000 tokens** per input | High capacity for dense structured briefs and 10-frame storyboards—still avoid filler or contradiction. |
| **Rendered Text Cap** | **<=2,000 characters** in a single image across **7 languages** (ZH-Hans, ZH-Hant, EN, JA, KO, ES, PT) | Enclose every rendered string in `"quotation marks"` inside explicit layout zones; add a language-lock rule when generating non-Chinese UI/pages. |
| **Toolbar Controls** | **Default Mode**: Style Library, Globe (Web), Font (`TT`, **76 official fonts** + `My Fonts` / `+ Create Font`). **Series Mode**: Style Library only (Globe & `TT` Font icons are hidden in Series Mode). | Do not tell a user to click `TT` Font or Globe while in Series Mode; use text typography specs or reference images there. |
| **Color & Layer Editing** | **110+ preset tones**, literal **HEX/RGB** values, tone-reference extraction; **Layer Editing** splits long images into editable text/image layers. | Use literal `#RRGGBB` / `HEX#RRGGBB` for exact brand/object colors and note post-gen Text/Layer Editing for copy tweaks. |

### Step 1B: Route to One Primary Workflow

| User Goal | Mode / Skill | Structural Rule |
| --- | --- | --- |
| Photoreal still, editorial portrait, commercial product shot | **Default Mode** | Structured designer brief: Subject -> Pose/Placement (% frame) -> Environment -> Camera/Lens -> Lighting & Materials -> Color/Grain. |
| Reusable character for Element Library / video cast | **Default Mode** (or 2x2 / lineup sheet) | `Character Profile:` + distinct anatomical/age/imperfection anchors + neutral casting backdrop (`weathered, mottled gray wall`). |
| Coherent storyboard, comic, campaign set, or **Kling 4.0 Video keyframes** | **Series Mode** (`2–10` or `Auto`) | Global world/style/cast anchor at top + numbered shots (`01 | Title · Shot Scale. Action + continuity anchor`). Maps 1:1 to Kling 4.0 Video's 10-keyframe cap. |
| Poster, packaging, infographic, or dense text layout | **Default Mode** + **`TT` Font** (or font ref image) | Quote every verbatim string in spatial zones (Headline / Subhead / Body / Badge); keep paragraphs chunked; enforce target-language lock. |
| E-commerce detail page or brand web prototype | **`Skill`: `Product Detail Page` or `Web Design`** | Declare vertical section hierarchy (`Hero -> Feature Modules -> Spec Table -> Footer`), verbatim English/target-language lock, and clean layer separation. |
| Style/tone transfer or surgical HEX recoloring | **Default Mode** (Multi-Image Reference) | Assign one job per reference (`tonal atmosphere of Image 1`, `X-ray style + layout of Image 2`) or `Change only the colors of the specified objects` + `HEX#...` lines. |
| Sketch, white-clay 3D, or green-screen plate -> final render | **Default Mode** (Image Reference) | Lock composition/perspective, map finished physical materials & light, explicitly remove proxy/sketch/studio hardware, and end with a tight `Avoid:` tail. |
| Pure optical lens effect, motion blur, VFX overlay, or dehaze/color grade | **Default Mode** (Image Reference) | Start with `Without changing any original content, subjects, composition, camera position, or spatial perspective...` and change only the named optical/VFX layer. |

## 2. Reference Ownership & Precision Control Rules

1. **Enforce Scoped Binding, Authority Consistency & Residual Sufficiency (`arXiv:2611.04916` §4.2)**:
   - **Scoped Binding**: Assign one clear job per reference (`Use Reference Image 1 only for the product geometry and label`, `Use Reference Image 2 only for the tonal atmosphere and color palette`). Exclude unwanted reference backgrounds, poses, sketch lines, or studio rigs **by name**.
   - **Authority Consistency**: Do **not** re-describe fine facial geometry or intricate reference-locked details in conflicting text; let the reference govern what it owns unless declaring a scoped override (e.g., `Replace only the front label text with "KLING"`).
   - **Residual Sufficiency**: Write out every unreferenced decision—pose, framing, foreground/background layers, lighting direction, materials, and exact text placement.
2. **Use `@` Handles Only When Real Assets Exist**: The live UI supports `@` to attach reference assets (`@Image1`, `@Element`, etc.). When drafting without live UI handles, use clear prose (`Reference Image 1`, `the uploaded product photo`) plus an external Reference Map so the user can bind `@` tags cleanly.
3. **Use Exact HEX Values & Frame-Occupancy Percentages When Precision Matters**:
   - Specify literal `#RRGGBB` or `HEX#RRGGBB` for brand color blocks or surgical object recoloring (`Replace the lid color with HEX#2E5E34`).
   - Specify approximate frame share (`occupying approximately 45%–50% of the image`) and foreground/midground/background layers to lock commercial composition.
4. **Always Add a Target-Language Lock on Dense Text, UI & Web Pages**:
   - Bilingual models can leak stray CJK/foreign glyphs into labels or navigation bars. When generating English (or any single-language) UI/web/detail pages, add an explicit lock: `All content, navigation, headings, buttons, labels, and text must be in English only. Do not include any Chinese characters or other languages anywhere in the image.`
5. **Prevent Generic Same-Face Casting**:
   - For solo character portraits or group casts, define specific facial geometry, age cues, skin texture, hairline, eye shape, and distinctive imperfections rather than `"handsome"` / `"pretty"` alone. For multi-character sheets, require distinct silhouettes, proportions, and unconventional features.

## 3. Prompt Compilation Formula

Compile prompts in Kling Image 4.0's structured visual language (`references/prompt-patterns.md`):

`[1. Reference Scope & Preservation Lock] -> [2. Global Style / Medium / World Anchor] -> [3. Subject Identity, Pose & Frame Occupancy (%)] -> [4. Foreground / Midground / Background Spatial Layers] -> [5. Camera Angle, Lens & Optical Physics] -> [6. Lighting Direction, Surface Materials & HEX Color Palette] -> [7. Quoted Typography Zones / Numbered Series Beats / Targeted Avoid Tail]`

### Drafting Rules
- **Concrete Physical Evidence Over Filler**: Replace `"photorealistic"`, `"masterpiece"`, `"hyper-detailed"`, or `"luxury"` with tangible materials, lighting geometry (`light enters diagonally from the upper right`, `45-degree soft diffused side light`), optical cues (`35mm film grain`, `180°–270° shutter motion blur`), and color values.
- **Quotes for Every Rendered String**: Per Kling's own prompt box guidance, enclose every word to appear on-canvas in `"quotation marks"`, paired with spatial zone, hierarchy, and font direction (or external `TT` font selection). Break long copy (up to 2,000 chars) into modular zones rather than unbroken walls of text.
- **Series Mode Continuity Grammar**: Write one **Global Anchor** paragraph (world, palette, lighting, texture, protagonist wardrobe) followed by numbered beats (`01 | Beat Title · Shot Scale. Action + explicit continuity link such as "continuing directly from..." or "same broken wall in the background"`).
- **Targeted `Avoid:` Tail for High-Risk Conversions**: When converting sketches, white-clay renders, green-screen plates, or high-contrast VFX scenes, finish with one compact `Avoid:` line naming exact failure artifacts (`Avoid: stick figures, sketch lines, studio softboxes, plastic skin, excessive HDR, watermarks`)—paired with positive material instructions earlier in the prompt.

## 4. Verification Gate (`references/review-and-repair.md`)

Before outputting, verify every item:
- [ ] **Mode & Budget Fit**: Default (1–9) vs. Series (`Auto` or 2–10) vs. Skill (`Product Detail Page` / `Web Design`), <=10 reference images, <=15,000 prompt tokens, <=2,000 rendered text characters, and `TT` Font / Globe only referenced in Default Mode.
- [ ] **Clean Reference Ownership**: No competing owners across references; unwanted backgrounds/proxies/rigs excluded by name; reference-locked traits not contradicted in prose.
- [ ] **Typography & Language Safety**: Every visible string is quoted verbatim inside a named layout zone; single-language UI/pages carry an explicit language-lock clause.
- [ ] **Continuity & Casting Strength**: Series Mode frames share a global anchor plus beat-to-beat spatial/wardrobe hooks; character portraits specify distinctive facial/body traits (and neutral backdrop if destined for Element Library).
- [ ] **Clean Prompt Boundary**: Resolution (`2K HD` / `4K UHD` / `8K UHD`), aspect ratio, mode, output count, `Skill`, `TT` Font, Style Library choice, and `@` upload mappings stay outside the fenced prompt block.

## 5. Delivery Format & Hard Prohibitions

Lead directly with the copy-ready prompt block, followed by compact settings and reference bindings (omit wrapper text if the user asked for prompt-only output):

````text
Prompt:
```text
[paste-ready Kling Image 4.0 prompt only]
```

Settings & Reference Map:
- Mode / Skill: [Default Mode | Series Mode | Skill: Product Detail Page | Skill: Web Design]
- Resolution / Aspect Ratio / Output: [2K HD | 4K UHD | 8K UHD] · [Ratio] · [Count]
- Toolbar Helpers: [Style Library / TT Font / Font Ref / Web Search — Default Mode only where applicable]
- Reference Bindings: [@Image1 -> scoped role, inherited traits, named exclusions]
- Next-Step Note: [optional: e.g., save to Element Library, run Layer/Text Edit, or feed Series frames into Kling 4.0 Multi-Keyframes]
````

### Do Not
- Do not promise `TT` Font picker or Globe (Web Search) controls inside Series Mode (hidden in live UI).
- Do not fabricate Kling Image 4.0 API endpoints, JSON fields, seeds, CFG scales, or negative-prompt boxes not confirmed on the target surface.
- Do not conflate the 15,000-token prompt input ceiling with the 2,000-character rendered-text ceiling.
- Do not claim spelling, typography legibility, or 8K texture quality is verified without inspecting the actual rendered image at zoom.

## 6. Resource Index

- [`references/capabilities.md`](references/capabilities.md): Live-audited Kling Image 4.0 specifications, UI controls (`Default Mode`, `Series Mode`, `Skill`, `Style Library`, `Font` [76 official fonts]), and availability notes (`2026-11-24`).
- [`references/architecture-research.md`](references/architecture-research.md): Vendor unified-architecture overview separated from peer-reviewed Kuaishou / cited research (`arXiv:2611.04916`, `KwaiMind` `arXiv:2609.26375`, `TextPecker` `arXiv:2602.20903`, `MultiRef-Compass`, `NegBench`) and failure-mode mitigations.
- [`references/prompt-patterns.md`](references/prompt-patterns.md): Production-ready patterns for product/editorial stills (% occupancy + HEX), Element Library character casting, Series Mode 8–10 frame storyboards (wired for Kling 4.0 Video), dense typography & long-form Product Detail Pages / Web Design, HEX surgical recoloring, sketch/white-clay/green-screen VFX, and pure optical lens overlays.
- [`references/review-and-repair.md`](references/review-and-repair.md): Pre-generation checklist, post-render inspection protocol (including 100% zoom check for 8K/small text), and failure-to-repair table.
