# Kling Image 4.0 Capability & Live UI Ledger

Primary sources audited directly in the user's live Chrome session on **2026-11-24**:
1. Official release note: [`Kling Image 4.0 Is Here!`](https://kling.ai/release-note/release-notes/Kling_Image_4?type=dialog) (listed on `kling.ai/release-note/release-history` as **2026-11-17**, Major release; full 362-node accessibility text extracted directly).
2. Live workspace UI: `kling.ai/app?ac=1` (`Image Generation` -> `Kling Image 4.0`, Default Mode popover, Series Mode popover, Model picker, `Skill` dropdown, `Style Library` modal, and `Font` modal).

These are vendor claims and live UI observations from the logged-in web surface on 2026-11-24, not independent output quality benchmarks. Embedded showcase galleries were not independently audited for post-editing or cherry-picking.

## 1. Official Specification Table (`Kling Image 4.0 Is Here!`, 2026-11-17)

| Capability | Official Specification | Prompting / Workflow Consequence |
| --- | --- | --- |
| **Text-to-Image** | Supported | Full structured briefs supported natively. |
| **Multi-Image Reference** | Up to **10 reference images** per input | Bind each image to one scoped role; use `@` in the live UI to insert reference tags. |
| **Text Input Length** | Up to **15,000 tokens** per input | Ample room for 10-frame storyboards, detailed character casting, and multi-section web/product briefs; still avoid bloat and contradictions. |
| **Output Resolution** | Native **2K**, **4K**, **8K** generation (`2K HD`, `4K UHD [VIP]`, `8K UHD [VIP]` in live UI) | 4K and 8K carry `[VIP]` tier badges in the live UI. Draft composition/text at 2K/4K before committing credits to 8K. |
| **Text Generation** | Up to **2,000 characters** of rendered text in a single image | Separate from the 15,000-token prompt cap. Quote exact strings inside structured layout zones. |
| **Language Support** | Simplified Chinese, Traditional Chinese, English, Japanese, Korean, Spanish, Portuguese | For single-language UI/pages (especially English), add an explicit no-Chinese/target-language-only lock to prevent stray bilingual labels. |
| **Series Mode** | Up to **10 consecutive images** in a single generation (`Auto` or `2–10`, default `6` in live UI) | Plans director/e-commerce/presenter intent across all frames. Maps 1:1 to Kling 4.0 Video's 10-keyframe ceiling. |
| **Font Library** | **70+ commercially licensed fonts** (**76** counted in live UI `Official Selection (76)`); also supports specifying a font or uploading a font reference image (`My Fonts` + `+ Create Font`) | Pick a preset font or upload a font reference image in Default Mode rather than guessing obscure font adjectives. |
| **Layer Editing** | Splits long images into editable layers so individual text and image elements can be edited and regenerated | Design long-form product/web layouts with clean section separation and breathing room so layer edits stay crisp. |
| **Aspect Ratios** | `Auto`, `3:4`, `4:3`, `9:16`, `16:9`, `2:3`, `3:2`, `21:9`, `1:1` | Set ratio in the UI popover; keep aspect ratio out of prompt prose unless explaining layout geometry. |
| **Color Grading & Palette** | **110+ preset color grading styles**, literal **HEX/RGB** values, and reference-image color/tone extraction (contrast, black levels, saturation, color temp) | Reuse extracted palettes across Image Sets and storyboards; use `#RRGGBB` / `HEX#RRGGBB` directly in prompts for exact brand/object colors. |

## 2. Live UI Control Matrix (`kling.ai/app?ac=1`, Audited 2026-11-24)

### Model Picker
- **Kling Image 4.0 [New]**: *"Designed for professional creation, with upgrades to realism, text rendering, and consistency."* (Unified model—no separate "Flash" or "Omni" split under Image 4.0 as of 2026-11-24; `Kling Image 3.0` and `Kling Image 3.0 Omni` remain selectable below it.)

### Prompt Box Guidance (Verbatim UI Placeholder)
> *"Describe the scene or upload reference images to guide generation. Use `@` to quickly add reference assets. For better results, enclose any text to appear in the image in quotation marks. To generate a series of images, use Series Mode. Content will be AI-generated."*

### Default Mode vs. Series Mode UI Differences (Critical)
| Control | Default Mode | Series Mode |
| --- | --- | --- |
| **Output Count** | `1`, `2`, `3`, `4` (default), `5`, `6`, `7`, `8`, `9` | `Auto`, `2`, `3`, `4`, `5`, `6` (default), `7`, `8`, `9`, `10` |
| **Resolution** | `2K HD`, `4K UHD [VIP]`, `8K UHD [VIP]` | `2K HD`, `4K UHD [VIP]`, `8K UHD [VIP]` |
| **Ratio** | `Auto`, `9:16`, `2:3`, `3:4`, `1:1`, `4:3`, `3:2`, `16:9`, `21:9` | `Auto`, `9:16`, `2:3`, `3:4`, `1:1`, `4:3`, `3:2`, `16:9`, `21:9` |
| **Style Library Icon** | Available (`All`, `For Text-to-Image`, `For Image-to-Image`; tabs: `3D Style`, `2D Style`, `Material Craft`, `Photography Style`, `Favorites`) | Available |
| **Globe Icon** | Available | **Hidden / Unavailable in Series Mode** |
| **Font (`TT`) Icon** | Available (`Official Selection (76)`, `All Languages`, `Font Style`: `Handwritten`, `Cute Cartoon`, `Standard`, `Traditional Chinese`, `Retro`, `Pixel`, etc., plus `My Fonts` and `+ Create Font`) | **Hidden / Unavailable in Series Mode** |

### Built-In `Skill` Dropdown (Live UI)
- **`Product Detail Page`**: *"Enhanced visuals with multi-layer editing"* (long-form vertical e-commerce layouts).
- **`Web Design`**: *"High-quality prototypes with multi-layer editing"* (long-form brand/e-commerce website layouts).

### Adjacent Workspace Tools Observed on `kling.ai/app`
- `Element Library` (save character designs for repeated use in Image Sets and Kling 4.0 Video)
- `Storyboard Preview` (*Generate Continuous Storyboards*), `View Control` (*Freely set camera angles*), `Smart Lighting` (*Smartly recreate texture, lighting, and atmosphere*), `Restyle`, `Image Enhancing`, `AI Portraits`, `Character Design`, and `Canvas` (node/agent workspace).

## 3. Live Kling MCP `v1.3.7` Addendum (`kling-image-v4_0`, Verified 2027-01-01)
- **Tools & Parameters (`text_to_image` / `image_to_image`):** `prompt` (≤15,000 tokens; server estimator: `EN words * 0.3 + non-EN chars * 0.7`), `img_resolution` (`2k` default, `4k`, `8k`), `aspect_ratio` (`auto`, `9:16`, `2:3`, `3:4`, `1:1`, `4:3`, `3:2`, `16:9`, `21:9`), `imageCount` (`1`–`9`), and `story_mode` (`"false"` default / `"true"` for a related series of `1–9` images; Long-Image Skill is not supported on MCP).
- **MCP Reference & Element Caps (`image_to_image`):** Up to **10 combined** across `image_1..image_10` (referenced in prompt as `图片1..图片10`) and `elements` (JSON array of `{id, bindName}`, referenced in prompt as `<<<id>>>`; each Element counts toward the 10-item cap). Hard per-image media constraints: `300–65535 px` width/height, aspect ratio `0.4`–`2.5`, file size **≤ 45 MB** (`47,185,920` bytes).

## 4. Unspecified / Surface-Dependent Items
The official release note does **not** specify exact pixel dimensions for every ratio at 2K/4K/8K (press coverage reports up to `10,880 x 6,144` for 16:9 8K), per-tier credit costs, seed/CFG parameters, or standalone public REST API schemas beyond MCP. Verify those on the active web UI or developer console before promising exact numbers.
