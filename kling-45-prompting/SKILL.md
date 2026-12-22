---
name: kling-45-prompting
description: "Write, audit, and repair Kling 4.5 Preview, 4.0, and Flash video prompts: T2V, I2V, Multi-image Reference / Reference Sheets, keyframes, 3-45s narratives, style locks, and audio. Trigger terms: Kling 4.5, Kling 4.5 Preview, Kling 4.0, Kling video prompt."
---

# Kling 4.5 Prompting

Turn a user brief and supplied reference assets into a concise, paste-ready Kling 4.5 Preview, Kling 4.0, or Kling 4.0 Flash prompt written in Kling's native caption dialect, with separately stated generation settings. Enforce scoped reference ownership, authority consistency, physical causality, 6-DoF camera separation, spatial/interaction consistency, art-style locking for stylized stills, and hard model budget checks before delivery.

Read [`references/capabilities.md`](references/capabilities.md) for audited Kling 4.0 vs. Flash specifications (Sep 28, 2026 primary release note + Nov 24, 2026 rollout check), [`references/kling-45-preview.md`](references/kling-45-preview.md) for verified Kling 4.5 Preview live capabilities, multi-image Reference Sheet setup, the zero-`"anime"` style-lock playbook, 45s one-take craft, and top-ranked 4.5 Preview Hottest-chart patterns (Dec 2026), and [`references/kling-architecture-research.md`](references/kling-architecture-research.md) for Kuaishou research (`arXiv:2611.04916`, `arXiv:2512.16776`, `arXiv:2603.03160`, `arXiv:2512.13313`, `arXiv:2506.19774`, `arXiv:2501.13918`, `arXiv:2503.19907`, `arXiv:2501.04698`, `arXiv:2503.11647`) and derived failure mitigations.

## 1. Model & Operation Decision Tree

### Step 1A: Verify Model Tier & Hard Budgets (`references/capabilities.md`, `references/kling-45-preview.md`)

| Dimension | Full Kling 4.0 (Documented) | Kling 4.0 Flash (Documented) | Kling 4.5 Preview (Live Verified Dec 2026) | Enforcement Rule |
| --- | --- | --- | --- | --- |
| **Modes** | T2V, I2V, First & Last Frames, Multi-keyframes, Omni Reference, Video Editing | T2V, I2V, Omni Reference | T2V, I2V (`first_image` + optional `tail_image`), Workspace Multi-image Reference beta (up to 9), MCP Reference Sheet (`kling-45-preview-multi-image-ref-video`) | Do not silently transfer Full 4.0 Omni video/audio/element slots to 4.5 Preview without checking live tool support; use `kling-video-v4_0` for video/voice/Element refs. |
| **Duration** | **3–30 seconds** per generation | **3–20 seconds** per generation | **3–45 seconds** (1s steps; MCP default `30s`) | Always pass explicit `duration` on 4.5 Preview to avoid default 30s billing. For high-energy creative-freedom action, prefer **15–20s**; on 30–45s, use variable shot pacing with a 4.5–5s terminal payoff. |
| **Resolution & Range** | 720p, 1080p, 4K (10-bit HDR staged / *coming soon*—verify live) | 720p, 8-bit SDR | **480p Draft** (1-click upgrade to **1080p** via `draft_to_final_video` within 14 days; `imageCount` `1`–`4` VIP) or **1080p** | Iterate in `480p` draft first (optionally `imageCount=2` for wild camera RNG); state resolution/HDR in external `Settings`, not as proof inside prompt prose. |
| **Aspect Ratio** | `21:9`, `16:9`, `1:1`, `9:16`, `Auto` | Surface-dependent | `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | Compose for the target frame; match Reference Sheet canvas ratio to output `aspect_ratio`. |
| **Prompt Cap** | Up to **8,000 tokens** | Unspecified in Flash table | Up to **16,000 tokens** | Treat token caps as ceilings, not verbosity targets—concise prompts outperform bloated lists on 4.5 Preview. |
| **Reference Caps** | <=**15 combined** (<=10 images, <=5 videos totaling <=30s, voice audio, <=7 elements including <=3 video elements) | Check live Flash surface | Workspace: up to **9 images** (`@characterN`); MCP: 1 watermark-free area-weighted stitched Reference Sheet (`first_image`, ≤`4096×4096`, `0.4–2.5` ratio, ≤`30MB`; can scale past 9 via hierarchical sub-boards, pair with real `tail_image`, or include a stacked color-script/beat-strip column) | Enforce per-surface caps. Give hero subjects larger canvas area (`8–10` vs `2–5`); never place labels/borders on sheets; inspect Frame 0 & trim any lingering sheet frames before delivery. |
| **Video Editing** | <=**5 input clips** (1 primary + up to 4 supporting), each 3–30s, **combined <=30s total** | Not in Flash table | Use Full 4.0 for multi-clip Video Editing | Include the primary video's duration inside the 30-second total editing budget. |

### Step 1B: Route to Exactly One Operation

| User Goal | Selected Operation | Controlling Input & Structural Rule |
| --- | --- | --- |
| Invent a scene or multi-shot sequence | **Text-to-Video** | One causal action chain or explicit `SHOT N start–end s` breakdown with opening state, physical change, and terminal hold. |
| Animate an existing still | **Image-to-Video** | Source image locks initial appearance/layout; spend prompt words on **what moves** (with explicit amplitude) vs. what stays fixed. |
| Bridge two exact compositions | **First & Last Frames** | Inspect both frames; write the physical locomotion, grip, lighting, and camera bridge connecting them. |
| Hit 3–10 ordered story states | **Multi-Keyframes** (up to 10 on Full 4.0) | Order keyframes chronologically; specify the physical transition or explicit `Hard cut` between each node to avoid flashes, freezes, or slideshows. |
| Combine identity, motion, camera, layout, or voice | **Omni Reference** | Apply the 3-part RGC Semantic Contract: **Scoped Binding**, **Authority Consistency**, and **Residual Sufficiency** (`arXiv:2611.04916`, `arXiv:2512.16776`, `arXiv:2503.19907`). |
| Reuse an ad/clip's pacing & camera with new product/cast | **Creative Recreation** | Separate inherited shot timing/camera from replacement identity/product geometry and adapted hand grip. |
| Modify a region, expression, style, or background in footage | **Video Editing** | Designate **one primary video**; state edited entity/region, interval, requested change, and explicitly preserved content. |
| Add footage after an existing clip's ending | **Continuation / Adjacent Clip Plan** | Native repeated extension (up to 2 min) remains staged / *coming soon*; unless verified live, write a standalone adjacent clip carrying forward the source's terminal pose, velocity, camera vector, and audio. |

## 2. Reference Ownership & Anti-Bleeding Protocol (`arXiv:2611.04916` §4)

1. **Inspect Accessible Media First**: Never diagnose an unseen render or infer motion from a single still.
2. **Enforce the 3-Part RGC Semantic Contract (`arXiv:2611.04916` §4.2, `Kling-Omni` `arXiv:2512.16776`, `FullDiT` `arXiv:2503.19907`)**:
   - **Scoped Binding**: Name the target entity, authorized attribute, and time span for every asset. Never write vague `"Use image 2"`. Exclude unwanted reference items **by name** (e.g., `the hat, coat, and jacket in the portrait are not referenced`) and state what replaces them.
     - **Identity / Multi-view sheet** -> Inherits face, body proportions, and chosen outfit; excludes reference background and static pose. Declare when multiple views depict **one single character** (`ConceptMaster`, `arXiv:2501.04698`).
     - **Performance / Action video** -> Inherits body/face/hand choreography and rhythm (`Kling-MotionControl`, `arXiv:2603.03160`); excludes reference performer's identity, costume, and room.
     - **White-model / Depth / Wireframe / Camera video** -> Inherits camera trajectory, obstacle spacing, and timing; explicitly replace all gray proxy/wireframe surfaces with finished scene materials (`FullDiT`, `arXiv:2503.19907`).
     - **Voice reference audio** -> Documented for **voice identity only**; bind to a named speaker across both `on camera` and `off screen` lines, and never promise music, SFX, or full-mix transfer from an audio upload.
   - **Authority Consistency**: Once a reference owns a trait (face geometry, voice timbre, intricate outfit, or driving motion), **do not re-describe that trait in text** unless declaring an explicit scoped override. Text re-description is lossy and creates competing conditions against the reference (`arXiv:2611.04916` §4.2).
   - **Residual Sufficiency**: Spend prompt tokens on everything references cannot supply—pose, facing direction (`back to camera`), spatial placement, action phases, cuts, timing, lighting, and audio. Never summarize with `"the two characters from the references talk in an office"`.
3. **Write Visible Positives Before Exclusions (`arXiv:2611.04916` §5.1, `NegBench` `arXiv:2501.09425`)**: Training captions describe what is visible, and vision-language encoders often miss negation. Translate exclusions into visible positive states first (`"an empty street with unobstructed pavement"` instead of `"no people"` alone), followed by at most one short exclusion clause.
4. **Use Real Surface Handles or Plain Prose**: Use actual attachment names when supplied; otherwise write clear prose (`the character portrait`, `the performance reference video`) plus an external upload map. Never invent fake Kling token syntax or import Seedance `@Image 1`, H3 `<Subject N>`, or Midjourney `--` flags into Kling prompt prose.

## 3. Prompt Compilation Formula & Caption Dialect (`arXiv:2611.04916` §3, §5)

Compile prompts in this deterministic 7-part sequence aligned to Kling's training caption distribution (`references/prompt-patterns.md`):

`[1. Reference Scope & Exclusions] -> [2. Opening Spatial State & Subject Cardinality] -> [3. Causal Action & Contact Chain (or Timed SHOT Blocks)] -> [4. 6-DoF Camera Trajectory] -> [5. Concrete Medium, Texture & Light] -> [6. Time-Anchored Stereo Audio, Dialogue & Verbatim Text] -> [7. Terminal State & Hard Constraints]`

### Imperative Drafting Rules
- **Write in Kling's Caption Dialect (`arXiv:2611.04916` §5.1)**: Use **declarative, present-tense, entity-explicit sentences** in caption field order (`Subject -> Action -> Scene -> Camera -> Lighting -> Audio`). Strip literary metaphors, motivational interiority (`"lost in distant memories"`), and non-executable buzzwords (`"breathtaking"`, `"cinematic"`). Replace adjectives with concrete physical, lighting, or camera techniques (1–2 non-redundant hits per axis; stacking synonyms fragments text-encoder embeddings, `§3.3`, `§5.2`).
- **Keep Entity Naming Persistent—Ban Ambiguous Pronouns (`§3.1`, `§4.2`)**: Repeat discriminative noun phrases (`the older detective`, `the courier in the red satchel`) across sentences and shots instead of bare `he`/`she`/`it`/`the other person`.
- **Use Monotonic Timestamps for Multi-Beat & Multi-Shot Clips (`§2.2`, `§3.1`)**: On 10–30s or multi-shot narratives, anchor cuts (`SHOT 1 0.0–4.0 s`, `SHOT 2 4.0–9.5 s`, explicit `Hard cut to...` vs. fade), timed camera moves (`slight tilt up, 10.9–13.4 s`), and dialogue/SFX intervals. Kling's audio tower uses explicit 5-second temporal anchors and frame-interleaved tokens—aligning audio cues to timestamps matches training supervision directly.
- **Physical Causality & Explicit Motion Amplitude (`Physics-IQ` `arXiv:2501.09038`, `VideoPhy` `arXiv:2406.03520`, `arXiv:2611.04916` §7.2)**: Establish footing, approach vector, both contact materials, contact point, and visible reaction before debris or sparks. Because artifact-penalizing RL pushes models toward safe stillness (`§7.2`), specify concrete motion amplitude, distance, and speed instead of `"subtle movement"`.
- **Direct Bold Shots Explicitly—Do Not Rely on Built-In Auto-Enhance (`§5.3`)**: Kuaishou reports that DiT-in-the-loop RL makes built-in prompt enhancement raise worst-case quality while **lowering peak vividness** by avoiding complex choreography, bold camera moves, and dense interactions. For ambitious scenes, write the complete caption-dialect prompt explicitly rather than leaving vague gaps for auto-enhancement.
- **Decouple Camera from Subject Motion (`arXiv:2503.11647`, `arXiv:2404.02101`)**: State starting framing, camera travel axis/direction, tracked target, and ending framing without crossing the 180° action axis or combining contradictory moves (`static` + `orbit`) in one shot.
- **Lock Stylized / Custom `--sref` Media Without Triggering Generic Anime or Donghua (Kling 4.5 Verified)**: When animating stylized 2D illustrations, watercolor/sketchbook art, painterly gouache, fisheye concept art, or flat retro cel stills, **ban style-magnet words** (`anime`, `sakuga`, `cel-shaded`, `TV-anime`, `wuxia`, `xianxia`, `donghua`), **never write `"outlines"` / `"ink-wash outlines"` on lineless hazy painterly stills**, and **avoid introducing unreferenced lighting** (`rain`, `steam`, `neon bokeh`, `bright glowing haze`) that snap Kling 4.5 back into glossy TV anime or hard-outlined Chinese donghua. Front-load the exact **physical drawing and optical mechanics** observed in the pixels in sentence 1–2 (lineless blurred brushwork vs. uneven ink line weight, flat matte vs. hazy backlit gouache washes, hard diagonal shadow cutouts, lens curvature/vignette/RGB chromatic aberration, paper/film grain, strict character proportions), draw VFX in that same physical medium, and add targeted exclusions (`zero clean TV-anime or donghua linework, zero black outlines [if lineless], zero soft airbrushing, zero glossy 3D`).
- **Balance Creative Freedom, `65%` Turn Runway & Dual Character Locking (Kling 4.5)**: For high-energy 15–20s action/chaos clips, prefer **one concise style-lock block + one open creative-freedom action paragraph (~120–160 words)** over rigid 3-second shot tables or duplicated `STORY:`/`CAMERA:`/`VFX:` summary blocks. Keep setup `≤2s`, hit the main twist/bridge by `~65%`, reserve `2–4s` for the closing payoff/orbit-to-front reveal, use concentric angles before shape-morphs and translucent wipes (never dark opaque wipes), and keep **dual visual-text character locks** strict. Never fight Frame 0's angle in I2V, and never pad wild text-only T2V with an invented static first frame.
- **4.5 Preview Prompt, Caption & Speech Hygiene**: Never put `#HEX` codes, mixed languages, `hard cut to black` (unless wanting a title card), flattening verbs (`calm`, `composed`, `never shout`), or copyrighted character/franchise/studio names in prompt prose. Append `no burned-in subtitles, clean frame` when captions are unrequested. Never write vague `"whispers a spell"` when silence is wanted (4.5 Preview may generate unrequested Mandarin speech); anchor raw foley + `no music, no dialogue` (or quote exact spoken words with language/delivery), and for strict silence keep generating on 4.5 Preview and strip audio losslessly (`ffmpeg -c:v copy -an`).
- **4.5 Preview High-Impact Action, Cadence & Lock Patterns (`references/kling-45-preview.md` §7)**: For scripted 10–45s action, race, or twist shorts, leverage native 4.5 Preview mechanics proven on top-ranked renders: standalone `0.4–0.5s` monochrome impact frames paired with color contact close-ups; explicit contact hang-time holds (*torso folds around the blow for a beat before launching*); traditional 2D cadence vocabulary (`animated on 1s` / `on twos and threes`, line boil, return on-model after peak smears); explicit `GEOGRAPHY LOCK`, exclusive trait ownership (preventing fighter/power bleed), and targeted `AVOID:` blocks; `0.0s` mid-fight openings (`no approach`); spoiler-holdback fences for twist endings; dramatic silence drops right before peak impacts; and desaturated base palettes with only 1–2 saturated power/character accents.
- **Dialogue & Two-Channel Stereo Audio (`§3.1`, `§4.4`)**:
  - Name the speaker, whether they are `on camera` or `off screen` (supporting J/L-cut audio bridges across cuts), language/accent, exact quoted words, and turn intervals (~2–3 words/s conversational estimate). Keep non-speaking listeners' mouths closed.
  - Place sound sources in screen-relative stereo space (`rolls from screen right to screen left`) and tie sounds to visible actions. Do not invent numerical pan values or stem exports.
  - Default to scene-appropriate ambience and foley with `No music` unless score is requested.
- **Visible Text & UI (`§3.1`)**: Quote exact verbatim strings, script/language, surface placement, orientation (including reversed glass text when seen from behind), fade/change timing, causal UI trigger, and readable hold duration. Never paraphrase or omit prominent visible text.

## 4. Verification & Repair Gate (`arXiv:2611.04916` §5.2, §7.2, §8)

Before outputting, verify every item in this checklist (and consult [`references/review-and-repair.md`](references/review-and-repair.md) when diagnosing a rendered clip under VBench-2.0 and Kuaishou's DRM 10-dimension taxonomy):
- [ ] **Model & Budget Compliance**: Duration (3–30s Full 4.0 / 3–20s Flash / 3–45s Kling 4.5 Preview), reference counts, and editing duration (<=30s including primary clip) fit documented bounds.
- [ ] **Stylized Medium & 4.5 Preview Hygiene**: No generic `"anime"`/`"sakuga"`/`"cel-shaded"` style magnets on custom indie/`--sref` stills; no unreferenced rain/steam/haze lighting drift; no `#HEX` codes, mixed languages, `hard cut to black`, flattening verbs, or copyrighted IP/studio names; `no burned-in subtitles, clean frame` when unrequested; explicit raw foley + `no music, no dialogue` (or exact quoted speech).
- [ ] **RGC Semantic Contract**: Every asset has a single scoped role; unwanted reference traits/clothes/proxies are excluded by name; reference-owned traits are not re-described in competing text; all residual facts (poses, camera, timing, audio) are written out; exact subject counts (`one of each`) are explicit.
- [ ] **Spatial Graph & Interaction Graph Audit (`§5.2`)**: Every sentence is physically consistent—props remain where placed (no teleported/duplicated objects), clothing/locations never shift silently, causal preconditions hold, and total beats fit the chosen duration.
- [ ] **Caption Dialect & Continuity**: Declarative present-tense prose, no ambiguous pronouns across cuts, explicit `Hard cut` or continuous bridge between keyframes, and continuations carry forward exact terminal pose/velocity.
- [ ] **Clean Prompt Boundary**: Settings (model, mode, duration, aspect ratio, resolution, HDR) and upload mappings sit outside the fenced prompt block.

## 5. Delivery Format & Hard Prohibitions

Lead directly with the copy-ready prompt block, followed by compact settings and reference bindings (omit wrapper text if the user asked for prompt-only output):

````text
Prompt:
```text
[paste-ready Kling 4.5 / 4 prompt only]
```

Settings & Reference Map:
- Model & Operation: [Kling 4.5 Preview | Full Kling 4.0 | Kling 4.0 Flash] — [Operation]
- Duration / Aspect Ratio / Resolution: ...
- Reference Bindings: [asset -> scoped role, inherited traits, named exclusions]
- Availability / Limit Note: [only if HDR, native extension, or Flash parity applies]
````

### Do Not
- Do not equate an ordered multi-keyframe sequence with an unordered identity reference set.
- Do not re-describe intricate facial, vocal, or reference-locked traits in prose when an uploaded reference already owns them.
- Do not promise music, SFX, or full-mix audio transfer from voice-only reference audio uploads.
- Do not invent Kling API endpoints, JSON payloads, model IDs, seeds, CFG scales, or negative-prompt fields not established in official docs.
- Do not present the forthcoming 2-minute repeated extension ceiling as a single 120-second generation call.
- Do not conflate prompt drafting, queue submission, rendering, frame inspection, and audio listening into a single "verified" state.

## 6. Resource Index

- [`references/capabilities.md`](references/capabilities.md): Audited Kling 4.0 vs. Flash specifications, Nov 2026 rollout addendum, reference accounting rules, language coverage, and availability boundaries.
- [`references/kling-45-preview.md`](references/kling-45-preview.md): Verified Kling 4.5 Preview live specs (3–45s, 480p Draft → 1080p `draft_to_final_video`, 16k tokens), Workspace vs. MCP Multi-image Reference Sheet workflow (`kling-45-preview-multi-image-ref-video`), opening-frame inspection & `ffmpeg` trimming, the zero-`"anime"` art-style lock + creative-freedom playbook, 45s one-take micro-object craft, and distilled patterns from top-ranked 4.5 Preview Hottest-chart prompts.
- [`references/kling-architecture-research.md`](references/kling-architecture-research.md): Kuaishou research (`arXiv:2611.04916` Behind Video Generation, `Kling-Omni`, `Kling-MotionControl`, `KlingAvatar 2.0`, `Kling-Foley`, `VideoReward/Flow-DPO`, `GRAN-TED`, `Semantic Routing`, `FullDiT`, `ConceptMaster`, `ReCamMaster`, `SynCamMaster`) plus evaluation and physics/camera/negation evidence (`MultiRef-Compass`, `KeyFrame-Compass`, `AVE-Compass`, `Physics-IQ`, `VideoPhy`/`VideoPhy-2`, `CameraCtrl`, `NegBench`, `VBench-2.0`), separating paper findings from derived prompt heuristics.
- [`references/prompt-patterns.md`](references/prompt-patterns.md): Production-ready prompt patterns across T2V, multi-shot timestamped narratives with audio bridges, I2V, First & Last Frames, Multi-keyframes, Omni Reference (single- and multi-speaker RGC), white-model/depth transfer, creative recreation, stereo dialogue, UI, editing, and continuation.
- [`references/review-and-repair.md`](references/review-and-repair.md): Pre-generation spatial/interaction graph audit, render inspection protocol (VBench-2.0 + Kuaishou DRM taxonomy), and failure-to-repair diagnostic table.
