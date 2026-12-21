# Kling 4.5 Preview: Capabilities, Multi-Image Reference & Style-Lock Playbook

Verified live via Kling MCP (`who_am_i`, `skill_catalog`, and live generation/inspection runs) on **2026-12-19 – 2026-12-21**.

## 1. Live Specification Table (`kling-video-v4_5_preview`)

| Dimension | Live Spec | Operational Rule |
| --- | --- | --- |
| **Model ID** | `kling-video-v4_5_preview` (`image_to_video` / `text_to_video`) | Check `who_am_i` for current tier defaults. Not listed under `omni_ref_video` as of Dec 2026 (use `kling-video-v4_0` for reference videos, voice audio, or Kling Elements). |
| **Duration** | `3`–`45` seconds (1-second steps; MCP default `30`) | **Always pass `duration` explicitly** to avoid unexpected 30s billing. Use `15`–`20s` for wall-to-wall action/creative freedom; use variable shot lengths (not rigid 15×3s) when scripting `30`–`45s`. |
| **Resolution & Draft Upgrade** | `480p` (draft preview) or `1080p` | Iterate in `480p` draft first (~2 credits/s). Approved drafts (`canUpscaleFinal: true`) upgrade 1-click to `1080p` via `draft_to_final_video` using `workRef` within **14 days**. |
| **Aspect Ratio** | `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | Pass explicitly. For MCP Reference Sheets, canvas aspect ratio must equal output `aspect_ratio` (and stay within `0.4`–`2.5`). |
| **Prompt Cap** | Up to `16,000` tokens | Ceiling, not a target—concise 120–160 word creative-freedom prompts often outperform over-scripted shot lists. |
| **Audio** | Native stereo audio controlled in-prompt | No separate audio toggle parameter. Always state allowed raw foley + `no music, no dialogue` (or quote exact spoken lines with language/delivery) to prevent stock EDM or unrequested Mandarin speech. |

---

## 2. Multi-Image Reference Workflows (Workspace vs. MCP)

### A. Kling Workspace (`Multi-image Reference beta`)
- Switch from *First Frame* to *Multi-image Reference beta* and upload **up to 9 images**.
- Bind each image explicitly using Workspace `@character1` / `@character2` chips, stating **what to keep** (silhouette, mask/horns/hair/outfit/proportions) and **what to ignore** (`ignore both static poses and backgrounds`).

### B. Kling MCP (`kling-45-preview-multi-image-ref-video`)
Because `kling-video-v4_5_preview` in `image_to_video` accepts `first_image` (required) and optional `tail_image`, Kling's official MCP skill (`skill_catalog(id="kling-45-preview-multi-image-ref-video")`) uses a 4-step pipeline:
1. **Stitch a watermark-free Reference Sheet (`first_image`)**:
   - Combine 2–9 images onto a clean black RGB canvas matching the target output `aspect_ratio` (e.g., `1080×1920` for `9:16`, `1920×1080` for `16:9`), `≤4096×4096`, `≤30MB`, short side `≥300px`, each sub-image short side `≥256px`.
   - **Never draw labels, letters, numbers, or borders** onto the sheet—they leak into generated frames.
2. **Prepend the official Reference Sheet prefix + Dual-Locked `Panel Map`**:
   ```text
   REFERENCE SHEET. The first frame is not part of the film: it is a reference sheet. The sheet is silent and is not shown: the film begins on the very next frame with a hard cut to shot 1, full frame, and never shows the sheet or its panels again. The panels are design reference only. People, creatures, and places look exactly like their panels. Poses, framing and action come only from the text. All timings count from the cut.
   Panel Map: The left panel is [...explicit visual silhouette/outfit/proportion locks...]; the right panel is [...explicit visual silhouette/outfit/proportion locks...].
   ```
   - **Dual visual-text locking is mandatory** even in creative-freedom prompts: omitting key silhouette details (e.g., mask, horns, hair, `"no hat"`) lets weapon/genre words (e.g., `"black katana"`) mutate the character into a generic trope (e.g., straw-hat ronin).
3. **Submit with tracking**: Pass top-level `workflowSource: "kling-45-preview-multi-image-ref-video"` (not inside `arguments[]`) and reuse one RFC 4122 UUIDv7 `taskTraceId` across `file_upload` → `image_to_video` → `query_tasks`.
4. **Mandatory opening-frame inspection & `ffmpeg` trim**:
   - Kling 4.5 Preview frequently lingers on or zooms out of the Reference Sheet for **2–24 opening frames** (`0.08s`–`1.0s` at 24 fps). Never hardcode a fixed trim.
   - Extract the first 12–30 frames (`trim=start_frame=0:end_frame=30`), visually verify the exact first 100% clean full-frame index `X`, trim with frame-accurate `ffmpeg` (`select='gte(n,X)',setpts=PTS-STARTPTS` + `atrim=start=<X/fps>,asetpts=PTS-STARTPTS`), and visually verify Frame 1 of the trimmed file before delivery.

---

## 3. Zero-`"Anime"` Physical-Medium Art-Style Lock (4-for-4 Verified)

When animating distinctive Midjourney `--sref` or stylized 2D illustrations (flat matte 90s cel, chunky storybook ink, loose painterly fisheye gouache, pencil-and-watercolor sketchbooks), Kling 4.5 Preview will aggressively normalize the footage into generic broadcast TV anime unless you lock the physical medium:

### Banned Style-Drift Triggers
- **Do not write** `"anime"`, `"2D sakuga anime"`, `"cel-shaded"`, `"anime impact frames"`, or `"clean anime"` on stylized indie/`--sref` stills—combined with recognizable character archetypes, these act as magnets back to generic TV anime.
- **Do not introduce unreferenced atmospheric lighting** (`"rain"`, `"rising steam"`, `"neon bokeh"`, `"bright glowing haze/vortex"`) that wasn't in the still—those pull Kling into soft airbrushed gradients and glossy volumetric bloom that wipe out flat matte shadows and rough ink lines.

### 4-Axis Physical Style-Lock Template (Place in Sentences 1–2)
1. **Medium & Line Weight:** Name the exact tool and line texture (*thick sketchy uneven charcoal-brown ink outlines*, *loose painterly gouache brushwork with minimal soft outlines*, *rough overlapping graphite construction lines and doodle marks*).
2. **Fill & Shadow Geometry:** Name exact paint/shadow behavior (*flat unblended matte pastel fills*, *translucent pastel watercolor washes*, *razor-sharp hard diagonal shadow cutouts*, *deep velvety pine-teal shadows paired with stark warm cream-gold rim-lighting*).
3. **Optical & Surface Signature:** Name lens/paper traits (*extreme curved fisheye barrel distortion, heavy dark rounded vignette, vivid rainbow RGB chromatic aberration fringing*, *textured warm cream sketchbook paper grain*, *dry matte vintage celluloid grain*).
4. **Proportion Lock & Targeted Exclusions:** Lock proportions (*keep strictly in cute chibi proportions throughout*, *stays strictly four-legged throughout*) and exclude the exact failure mode (*zero clean TV-anime linework, zero soft airbrushed gradients, zero glossy digital bloom, zero 3D shading*).
5. **Match VFX to the Medium:** Draw every power/effect in the same medium (*hand-inked dark-outlined vines/leaves/coins*, *flat pitch-black and crimson ink crescents*, *rough hand-sketched pencil impact frames*, *watercolor-wash fire*).

---

## 4. Creative Freedom vs. Pacing Guardrails

- **Sweet spot for wild camera & zero dead air (`15–20s`):** Write **one concise style-lock paragraph + one open creative-freedom action paragraph (~120–160 words)**. List desired camera language (*360-degree barrel rolls, violent whip-pans, gravity-flipping spins, swooping aerial orbits, low grass-level tracking*) without micromanaging sub-second limb mechanics or duplicating `STORY:`/`CAMERA:`/`VFX:` summary blocks.
- **Start Frame continuity:** On First-Frame I2V, **start directly from Frame 0** and animate *out* of its composition—never demand a conflicting camera angle at `0–3s` (which causes an awkward 2s freeze then snap-cut).
- **Avoid stall verbs in Start+End Frame mode:** On 30–45s Start+End clips, phrases like `"calm and composed"` or `"charges an energy sphere"` produce 6s frozen stares and 17s slow-motion padding; use immediate motion (`"snaps"`, `"instantly blasts straight into..."`) and shorter durations (`15–20s`) or explicit variable-length timed beats with a `4.5–5s` ending hold.
- **Copyright-safe canon moves & audio lock:** Never write copyrighted character, franchise, or attack names—describe visual silhouettes and exact physical move mechanics. Avoid vague `"whispers a spell"` without a wordless/language constraint (Kling 4.5 may synthesize unrequested Mandarin speech). Explicitly anchor raw diegetic foley and end with `no music, no dialogue` unless quoting an exact desired line.
