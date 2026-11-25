---
name: kling-4-prompting
description: Write, optimize, audit, and repair Kling 4.0 and Kling 4.0 Flash video prompts using model-specific limits, Kuaishou's caption dialect, RGC reference ownership (scoped binding, authority consistency, residual sufficiency), spatial/interaction graph verification, and DiT/Omni conditioning rules. Invoke whenever the user requests a Kling 4 or Kling 4.0 Flash prompt for text-to-video, image animation, First & Last Frames, multi-keyframes (up to 10), multi-shot timestamped narratives, Omni Reference (up to 15 combined assets), white-model/depth/camera transfer, creative ad recreation, synchronized stereo dialogue, visible scene lettering/UI, targeted video editing, or multi-clip continuation plans.
---

# Kling 4 Prompting

Turn a user brief and supplied reference assets into a concise, paste-ready Kling 4.0 or Kling 4.0 Flash prompt written in Kling's native caption dialect, with separately stated generation settings. Enforce scoped reference ownership, authority consistency, physical causality, 6-DoF camera separation, spatial/interaction consistency, and hard model budget checks before delivery.

Read [`references/capabilities.md`](references/capabilities.md) for audited Kling 4.0 vs. Flash specifications (Sep 28, 2026 primary release note + Nov 24, 2026 rollout check) and [`references/kling-architecture-research.md`](references/kling-architecture-research.md) for Kuaishou research (`arXiv:2611.04916`, `arXiv:2512.16776`, `arXiv:2603.03160`, `arXiv:2512.13313`, `arXiv:2506.19774`, `arXiv:2501.13918`, `arXiv:2503.19907`, `arXiv:2501.04698`, `arXiv:2503.11647`) and derived failure mitigations.

## 1. Model & Operation Decision Tree

### Step 1A: Verify Model Tier & Hard Budgets (`references/capabilities.md`)

| Dimension | Full Kling 4.0 (Documented) | Kling 4.0 Flash (Documented) | Enforcement Rule |
| --- | --- | --- | --- |
| **Modes** | T2V, I2V, First & Last Frames, Multi-keyframes, Omni Reference, Video Editing | T2V, I2V, Omni Reference | Do not silently transfer Full 4.0 modes (e.g., 10 keyframes, editing) to Flash without flagging unconfirmed parity. |
| **Duration** | **3–30 seconds** per generation | **3–20 seconds** per generation | Fit all beats and speech inside the single-call cap; plan multi-clip sequences beyond 30s (or 20s on Flash). |
| **Resolution & Range** | 720p, 1080p, 4K (10-bit HDR staged / *coming soon*—verify live) | 720p, 8-bit SDR | State resolution/HDR in external `Settings`, not as proof inside prompt prose. |
| **Aspect Ratio** | `21:9`, `16:9`, `1:1`, `9:16`, `Auto` | Surface-dependent | Compose for the target frame; keep ratio in `Settings`. |
| **Prompt Cap** | Up to **8,000 tokens** | Unspecified in Flash table | Treat 8,000 tokens as ceiling capacity, not a verbosity target. |
| **Reference Caps (Full 4.0)** | <=**15 combined** (<=10 images, <=5 videos totaling <=30s, voice audio, <=7 elements including <=3 video elements) | Check live Flash surface | Enforce **both** per-type caps and the 15-item / 30s combined ceiling. Never silently drop required user assets. |
| **Video Editing** | <=**5 input clips** (1 primary + up to 4 supporting), each 3–30s, **combined <=30s total** | Not in Flash table | Include the primary video's duration inside the 30-second total editing budget. |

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
- **Preserve Stylized Media**: Do not overwrite requested anime, clay, felt, 2D illustration, or 3D cyber aesthetics with generic photorealistic lens buzzwords.
- **Dialogue & Two-Channel Stereo Audio (`§3.1`, `§4.4`)**:
  - Name the speaker, whether they are `on camera` or `off screen` (supporting J/L-cut audio bridges across cuts), language/accent, exact quoted words, and turn intervals (~2–3 words/s conversational estimate). Keep non-speaking listeners' mouths closed.
  - Place sound sources in screen-relative stereo space (`rolls from screen right to screen left`) and tie sounds to visible actions. Do not invent numerical pan values or stem exports.
  - Default to scene-appropriate ambience and foley with `No music` unless score is requested.
- **Visible Text & UI (`§3.1`)**: Quote exact verbatim strings, script/language, surface placement, orientation (including reversed glass text when seen from behind), fade/change timing, causal UI trigger, and readable hold duration. Never paraphrase or omit prominent visible text.

## 4. Verification & Repair Gate (`arXiv:2611.04916` §5.2, §7.2, §8)

Before outputting, verify every item in this checklist (and consult [`references/review-and-repair.md`](references/review-and-repair.md) when diagnosing a rendered clip under VBench-2.0 and Kuaishou's DRM 10-dimension taxonomy):
- [ ] **Model & Budget Compliance**: Duration (3–30s Full / 3–20s Flash), reference counts (<=15 total, <=10 images, <=5 videos <=30s), and editing duration (<=30s including primary clip) fit documented bounds.
- [ ] **RGC Semantic Contract**: Every asset has a single scoped role; unwanted reference traits/clothes/proxies are excluded by name; reference-owned traits are not re-described in competing text; all residual facts (poses, camera, timing, audio) are written out; exact subject counts (`one of each`) are explicit.
- [ ] **Spatial Graph & Interaction Graph Audit (`§5.2`)**: Every sentence is physically consistent—props remain where placed (no teleported/duplicated objects), clothing/locations never shift silently, causal preconditions hold, and total beats fit the chosen duration.
- [ ] **Caption Dialect & Continuity**: Declarative present-tense prose, no ambiguous pronouns across cuts, explicit `Hard cut` or continuous bridge between keyframes, and continuations carry forward exact terminal pose/velocity.
- [ ] **Clean Prompt Boundary**: Settings (model, mode, duration, aspect ratio, resolution, HDR) and upload mappings sit outside the fenced prompt block.

## 5. Delivery Format & Hard Prohibitions

Lead directly with the copy-ready prompt block, followed by compact settings and reference bindings (omit wrapper text if the user asked for prompt-only output):

````text
Prompt:
```text
[paste-ready Kling 4 prompt only]
```

Settings & Reference Map:
- Model & Operation: [Full Kling 4.0 | Kling 4.0 Flash] — [Operation]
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
- [`references/kling-architecture-research.md`](references/kling-architecture-research.md): Kuaishou research (`arXiv:2611.04916` Behind Video Generation, `Kling-Omni`, `Kling-MotionControl`, `KlingAvatar 2.0`, `Kling-Foley`, `VideoReward/Flow-DPO`, `GRAN-TED`, `Semantic Routing`, `FullDiT`, `ConceptMaster`, `ReCamMaster`, `SynCamMaster`) plus evaluation and physics/camera/negation evidence (`MultiRef-Compass`, `KeyFrame-Compass`, `AVE-Compass`, `Physics-IQ`, `VideoPhy`/`VideoPhy-2`, `CameraCtrl`, `NegBench`, `VBench-2.0`), separating paper findings from derived prompt heuristics.
- [`references/prompt-patterns.md`](references/prompt-patterns.md): Production-ready prompt patterns across T2V, multi-shot timestamped narratives with audio bridges, I2V, First & Last Frames, Multi-keyframes, Omni Reference (single- and multi-speaker RGC), white-model/depth transfer, creative recreation, stereo dialogue, UI, editing, and continuation.
- [`references/review-and-repair.md`](references/review-and-repair.md): Pre-generation spatial/interaction graph audit, render inspection protocol (VBench-2.0 + Kuaishou DRM taxonomy), and failure-to-repair diagnostic table.
