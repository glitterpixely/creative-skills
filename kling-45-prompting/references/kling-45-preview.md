# Kling 4.5 Preview: Capabilities, Multi-Image Reference & Style-Lock Playbook

Verified live via Kling MCP (`who_am_i`, `skill_catalog`, MCP `v1.3.7`, and live generation/inspection runs) on **2026-12-19 – 2027-01-01**.

## 1. Live Specification Table (`kling-video-v4_5_preview`)

| Dimension | Live Spec | Operational Rule |
| --- | --- | --- |
| **Model ID** | `kling-video-v4_5_preview` (live MCP **default** on `image_to_video`, `text_to_video`, and `draft_to_final_video`) | Check `who_am_i` for current tier defaults. Not listed under `omni_ref_video` or `motion_control` as of Jan 1, 2027 (use `kling-video-v4_0` for reference videos, voice audio, or Kling Elements). |
| **Duration** | `3`–`45` seconds (1-second steps; MCP default `30`) | **Always pass `duration` explicitly** to avoid unexpected 30s billing. Use `15`–`20s` for wall-to-wall action/creative freedom; use variable shot lengths (not rigid 15×3s) when scripting `30`–`45s`. |
| **Resolution, Batch & Draft Upgrade** | `480p` (draft preview) or `1080p`; `imageCount` `1`–`4` (VIP) | **Prefer `480p` draft on 4.5 Preview over `kling-video-v4_0_flash`** for fast/low-cost iteration (~2 credits/s). For wild camera/RNG tests, audition `imageCount=2` at `480p`, then 1-click upgrade only the winning `workRef` (`canUpscaleFinal: true`) to `1080p` via `draft_to_final_video` within **14 days**. |
| **API / Enterprise Modes** | **Director Mode** (default prompt expansion) vs. **Precision Mode** (literal script/storyboard execution) | Documented on `kling.ai` API/Enterprise docs; not exposed as an MCP `v1.3.7` parameter—verify on target API/web surface before relying on mode switches. |
| **Inputs & Aspect Ratio** | `first_image` (required on I2V, `shortEdgePx >= 300`, ratio `0.4`–`2.5`) + optional `tail_image` (`shortEdgePx >= 300`, requires `first_image`); ratios `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` | Pass `aspect_ratio` explicitly. For MCP Reference Sheets, canvas aspect ratio must equal output `aspect_ratio`. An explicit empty `prompt` (`""`) is accepted on I2V when supplying `first_image`. |
| **Prompt Cap** | Up to `16,000` tokens | Ceiling, not a target—for casual short briefs (`<50` words), expand to a natural 55–100 word flow; for finished detailed scripts (`≥100` words), preserve 100% of shot/prop/ending details losslessly. |
| **Audio** | Native stereo audio controlled in-prompt (no audio-off toggle) | Always state allowed raw foley + `no music, no dialogue` (or quote exact spoken lines at **`≤2.3` EN words/s** / **`≤3.8` CJK chars/s** with a **`0.5s` tail buffer**). For strict silence, still generate on 4.5 Preview and strip losslessly via `ffmpeg -c:v copy -an` rather than downgrading models. |

---

## 2. Multi-Image Reference Workflows (Workspace vs. MCP)

### A. Kling Workspace (`Multi-image Reference beta`)
- Switch from *First Frame* to *Multi-image Reference beta* and upload **up to 9 images**.
- Bind each image explicitly using Workspace `@character1` / `@character2` chips, stating **what to keep** (silhouette, mask/horns/hair/outfit/proportions) and **what to ignore** (`ignore both static poses and backgrounds`).

### B. Kling MCP (`kling-45-preview-multi-image-ref-video-m-kling` v1.0.2)
Because `kling-video-v4_5_preview` in `image_to_video` accepts `first_image` (required) and optional `tail_image`, Kling's official MCP skill (`skill_catalog(id="kling-45-preview-multi-image-ref-video-m-kling")`) uses a 4-step pipeline—plus four high-leverage Reference Sheet mechanics:
1. **Stitch a watermark-free, area-weighted Reference Sheet (`first_image`)**:
   - Combine 2–9 images onto a clean black RGB canvas matching the target output `aspect_ratio` (e.g., `1080×1920` for `9:16`, `1920×1080` for `16:9`), `≤4096×4096`, `≤30MB`, short side `≥300px`, each sub-image short side `≥256px`. **Apply EXIF orientation correction and flatten PNG alpha onto solid black RGB** before pasting so portraits never rotate or artifact.
   - **Never draw labels, letters, numbers, or borders** onto the sheet—they leak into generated frames.
   - **Never pass a raw turnaround sheet as a literal scene `first_image`** unless you are explicitly using the `REFERENCE SHEET` hard-cut prefix + opening-frame trim workflow below; otherwise route multi-ref originals through `omni_ref_video` or generate a single clean opening frame first.
   - **Pixel area = attention weight**: Give hero characters/scenes higher canvas area weight (`8–10`) and secondary props lower weight (`2–5`), balancing layout score across weighted area retention (55%), canvas usage (35%), and spatial clarity (10%). If a face drifts mid-clip, add a dedicated **close-up face panel** or increase that character's pixel area rather than piling on text.
   - **Scale past 9 images with hierarchical sub-boards**: 9 is not a hard model ceiling. As long as the sheet stays `≤4096×4096`, `≤30MB`, and every sub-image short side stays `≥256px`, stitch thematic group boards first (e.g., Character board on left, World/Prop board on right) and reference panels hierarchically (`"top-left panel of the left section"`).
   - **Combine Reference Sheet + Real `tail_image` (Live Verified Dec 2026)**: You can pass a throwaway area-weighted Reference Sheet in `first_image` (with the hard-cut prefix) together with an independent real ending still in `tail_image`. Live 15s test locked full character + face close-up + world plate on Frame 0 with zero sheet frames leaking, transitioned morning → sunset, and landed cleanly on the independent `tail_image` composition.
   - **Smuggled Color-Script / Visual Beat-Strip Exploit (Live Verified Dec 2026)**: Instead of using Reference Sheet panels only for characters/props, place the hero character at high pixel weight on the left half (~55% canvas) and stack 3 uninhabited lighting/palette/framing beat plates vertically down the right column (zero labels/borders). Mapping them top-to-bottom as Beat 1 → Beat 2 → Beat 3 palette and framing guides in the `Panel Map` lets Kling 4.5 Preview follow dramatic multi-act lighting shifts (e.g., cool slate-blue dawn → Dutch-angle violet lightning storm → warm golden sun-break) while keeping character identity and physical medium locked with zero split-screen leakage.
   - **Sheet-leak forensics**: If unwanted passersby, accessories, or borders repeatedly leak into outputs, inspect and crop/clean the offending sub-panel on the sheet instead of adding negative text.
2. **Prepend the official Reference Sheet prefix + Dual-Locked `Panel Map`**:
   ```text
   REFERENCE SHEET. The first frame is not part of the film: it is a reference sheet. The sheet is silent and is not shown: the film begins on the very next frame with a hard cut to shot 1, full frame, and never shows the sheet or its panels again. The panels are design reference only. People, creatures, and places look exactly like their panels. Poses, framing and action come only from the text. All timings count from the cut.
   Panel Map: The left panel is [...explicit visual silhouette/outfit/proportion locks...]; the right panel is [...explicit visual silhouette/outfit/proportion locks...].
   ```
   - **Dual visual-text locking is mandatory** even in creative-freedom prompts: omitting key silhouette details (e.g., mask, horns, hair, `"no hat"`) lets weapon/genre words (e.g., `"black katana"`) mutate the character into a generic trope (e.g., straw-hat ronin).
3. **Submit with tracking**: Pass top-level `workflowSource: "kling-45-preview-multi-image-ref-video-m-kling"` (not inside `arguments[]`) and reuse one RFC 4122 UUIDv7 `taskTraceId` across `file_upload` → `image_to_video` → `query_tasks`.
4. **Mandatory opening-frame inspection & `ffmpeg` trim (8-Run Live Findings + v1.0.2 Trim Order)**:
   - Opening Reference Sheet hold is stochastic (`0`–`26` frames at 24 fps) across both MCP Reference Sheets and Workspace Multi-image Reference beta (same Frame-0 sheet backend). Never hardcode a fixed trim.
   - **Controlled A/B results (8 runs):** **1-character 4-panel Color-Script sheets** (1 hero left + 3 worlds right, Beat 1 opening on the landscape) achieved **0-frame clean starts on 3 of 4 runs** (and a crisp `10`-frame / `0.42s` hard cut on the 4th). **2-character sheets** held **13–26 frames (`0.54`–`1.08s`) on 4 of 4 runs** regardless of duration (`15s`/`20s`/`45s`) or outer black canvas margins, often zooming or whip-blurring out of the sheet.
   - **Duration sweet spot for multi-panel sheets:** Keep stylized multi-panel Reference Sheet runs to **`15–20s`** (or assemble a 45s story from `2–3` connected `15–20s` chapters). Stretching a 5-panel 2-character sheet to `45s` caused style decay into softer generic anime and dropped signature props past `~20s`, whereas `15–20s` kept style and crown/costume traits locked start-to-finish.
   - Extract the first 24–36 frames (`trim=start_frame=0:end_frame=36`), visually verify the exact first 100% clean full-frame index `X` (if `X = 0`, deliver untrimmed). Try fast lossless stream copy (`ffmpeg -y -ss <X/fps> -i raw.mp4 -c copy trimmed.mp4`) first; if GOP keyframe alignment leaves lingering sheet frames or artifacts, immediately switch to frame-accurate re-encoding (`select='gte(n,X)',setpts=PTS-STARTPTS` + `atrim=start=<X/fps>,asetpts=PTS-STARTPTS`, `-c:v libx264 -crf 18 -preset fast -c:a aac`), and visually verify Frame 1 of the trimmed file before delivery.

---

## 3. Zero-`"Anime"` Physical-Medium Art-Style Lock (4-for-4 Verified)

When animating distinctive Midjourney `--sref` or stylized 2D illustrations (flat matte 90s cel, chunky storybook ink, loose painterly fisheye gouache, pencil-and-watercolor sketchbooks), Kling 4.5 Preview will aggressively normalize the footage into generic broadcast TV anime unless you lock the physical medium:

### Banned Style-Drift Triggers
- **Do not write** `"anime"`, `"2D sakuga anime"`, `"cel-shaded"`, `"anime impact frames"`, `"clean anime"`, **`"wuxia"`, `"xianxia"`, or `"donghua"`** on stylized indie/`--sref` stills—combined with recognizable sword/martial archetypes (e.g., `"horned dark-armored warlord"`), these act as style magnets straight into generic Japanese TV anime or crisp black-outlined Chinese donghua (verified live Dec 22, 2026 on a 45s fisheye painterly sheet).
- **Never write `"outlines"` / `"ink-wash outlines"` on lineless painterly stills**: inspect the source pixels first—if the still is soft, hazy, backlit, lineless oil/gouache brushwork with prism/RGB bloom, naming `"ink outlines"` forces Kling to draw hard black donghua/anime outlines over the painting. Explicitly lock `lineless hazy backlit painterly brushwork, soft blurred edges, zero black outlines, zero crisp linework`.
- **Do not introduce unreferenced atmospheric lighting** (`"rain"`, `"rising steam"`, `"neon bokeh"`, `"bright glowing haze/vortex"`) that wasn't in the still—those pull Kling into soft airbrushed gradients and glossy volumetric bloom that wipe out flat matte shadows and rough ink lines.

### 4-Axis Physical Style-Lock Template (Place in Sentences 1–2)
1. **Medium & Line Weight:** Name the exact tool and line texture (*thick sketchy uneven charcoal-brown ink outlines*, *loose painterly gouache brushwork with minimal soft outlines*, *rough overlapping graphite construction lines and doodle marks*).
2. **Fill & Shadow Geometry:** Name exact paint/shadow behavior (*flat unblended matte pastel fills*, *translucent pastel watercolor washes*, *razor-sharp hard diagonal shadow cutouts*, *deep velvety pine-teal shadows paired with stark warm cream-gold rim-lighting*).
3. **Optical & Surface Signature:** Name lens/paper traits (*extreme curved fisheye barrel distortion, heavy dark rounded vignette, vivid rainbow RGB chromatic aberration fringing*, *textured warm cream sketchbook paper grain*, *dry matte vintage celluloid grain*).
4. **Proportion Lock & Targeted Exclusions:** Lock proportions (*keep strictly in cute chibi proportions throughout*, *stays strictly four-legged throughout*) and exclude the exact failure mode (*zero clean TV-anime linework, zero soft airbrushed gradients, zero glossy digital bloom, zero 3D shading*).
5. **Match VFX to the Medium:** Draw every power/effect in the same medium (*hand-inked dark-outlined vines/leaves/coins*, *flat pitch-black and crimson ink crescents*, *rough hand-sketched pencil impact frames*, *watercolor-wash fire*).
6. **Pure-White Minimalist Line-Art Lock:** For unshaded black-ink-on-white-paper shorts, lock `"unshaded flat pure-white paper background, uniform black ink line weight, and constant character-to-frame scale"` and **ban soft-lighting or shading words** that cause 4.5 Preview to inject 3D gray gradients.
7. **Complete Facial Trait Continuity:** Repeat *complete* distinctive facial anchors across cuts (`"full white beard and round spectacles"`, never partial `"mustache"`), and when both clean character and environment originals exist on multi-ref routes, feed them directly instead of generating an extra intermediate keyframe still that introduces I2I drift.

---

## 4. Creative Freedom, Pacing & One-Take Craft (4.5 Preview Specific)

- **Sweet spot for wild camera & zero dead air (`15–20s`):** Write **one concise style-lock paragraph + one open creative-freedom action paragraph (~120–160 words)**. List desired camera language (*360-degree barrel rolls, violent whip-pans, gravity-flipping spins, swooping aerial orbits, low grass-level tracking*) without micromanaging sub-second limb mechanics or duplicating `STORY:`/`CAMERA:`/`VFX:` summary blocks.
- **The `≤2s` entry + `65%` turn rule (`15–45s`):** Compress opening setup to `≤2s`, hit the main twist, scene bridge, or camera turn by **~65%** of the clip duration, and explicitly reserve the final `2–4s` for the payoff or closing orbit to a front-side close-up (prevents clipped endings or getting stuck behind the character's back).
- **Audio-triggered reactions on `30–45s` takes:** Chain long beats with audible cues or micro-actions (*"distant chime sounds -> shifts ticket from left hand to right -> glances over shoulder"*) rather than bare event lists; joint audio-video generation produces far more natural timing.
- **Explicit exits before scene swaps (`30–45s`):** Script a character exit, translucent foreground wipe, or camera clear before changing locations so previous background elements do not randomly pop back into later beats.
- **Last-good-frame bridge patch:** When a `30–45s` take nails seconds `0–38` and glitches only at the ending, extract the last clean frame (plus optional edited `tail_image`) and render a short `5–8s` `first_image` + `tail_image` bridge clip instead of re-rolling 45s.
- **One-take transitions & orbits (Live Verified Dec 2026)**:
  - **Concentric angle before shape-morphs:** Establish circular/symmetric objects in their setting, then glide to a **straight-on or top-down concentric angle before morphing** (oblique angles or window-frame cuts break into hard cuts). Verified live in a 15s ink/watercolor T2V take: attic astrolabe → dead-center top-down concentric glide → organic flat 2D full-moon morph with zero hard cut or 3D drift.
  - **Translucent/narrow wipes only:** Use thin pillars, billowing sheer cloth, passing umbrellas, or directional petal/mist sweeps—never dark opaque wall wipes (verified live with translucent cream silk curtain wiping cleanly from moon sky into rooftop duel).
  - **Explicit close `180°–360°` orbital wrap before an aerial rise:** Otherwise 4.5 Preview collapses "orbit and rise" into a flat pull-back (verified live in both T2V one-take and Beat-Strip Reference Sheet runs).
- **Start Frame vs. T2V rule:** On First-Frame I2V, **start directly from Frame 0** and animate *out* of its composition—never demand a conflicting camera angle at `0–3s` (causes a 2s freeze then snap-cut). Conversely, **never pad wild text-only T2V** (360° orbits, transformations, one-takes) with an invented static first frame—it freezes opening camera impulse and bakes end-states into Frame 1.

---

## 5. 4.5 Preview Prompt, Caption & Audio Traps

- **Avoid flattening / stall verbs:** Never write `"calm"`, `"composed"`, `"never shout"`, or `"charges an energy sphere"` when energy is wanted—they trigger multi-second frozen stares and slow-motion padding. Use immediate verbs (`"snaps"`, `"instantly blasts straight into..."`) or `"real-time speed, natural brisk pace, no slow motion"`.
- **No `#HEX` codes & single-language only:** Never put `#HEX` color strings in 4.5 Preview video prompts (they degrade color fidelity or leak as garbled text), and keep the entire prompt in one language (never mix English prose with Chinese tags/suffixes).
- **Avoid `hard cut to black`:** Unless you want a title card, 4.5 Preview often treats `hard cut to black` as a cue to invent fake end-credits or text.
- **Suppress surprise subtitles & corner logos explicitly (Tiered Caption Rule):** Append `no burned-in subtitles, no watermarks, no corner logos, clean frame` whenever overlays are unrequested (and keep surfaces explicitly clean/unbranded instead of prompting `"gold-foil embossed patterns"` or dense printed signs, which hallucinate gibberish letters). For short titles (`≤3` EN words / `≤6` CJK chars), render natively in-prompt with local burn OFF; for full dialogue captions, force a clean frame, verify `0` native text, and burn once or attach `.srt`.
- **Rigid Prop / Anatomy Stability Lock + Isolated Delta:** On close hand-object actions (bottles, sprays, mirrors, weapons, over-shoulder reaches), explicitly lock stationary parts and limb counts before writing the single moving delta (`"bottle stays upright and steady, presses the pump twice with index finger, fine white mist bursts out each press; exactly two arms, one hand each, fixed camera"`).
- **Copyright-safe canon moves & speech lock:** Never write copyrighted character, franchise, studio/director, or attack names—translate them into visual silhouettes, optical/medium craft, and exact physical move mechanics. Avoid vague `"whispers a spell"` without a wordless/language constraint (4.5 Preview may synthesize unrequested Mandarin speech). Anchor raw diegetic foley and end with `no music, no dialogue` unless quoting an exact desired line.

---

## 6. Advanced 45s One-Take Comedy, Micro-Object Bridges & Contrast Craft

Distilled reusable techniques for hyper-kinetic 45-second single-take narratives anchored by a single reference image:

- **Mid-Clip Reference Pass-Through (Escape Static Frame 0):** When 1 reference image defines the ensemble cast, outfits, art style, room, and lighting, declare where the image's exact composition is *passed through* mid-clip instead of locking 0s to it (e.g., *"The reference image's dining-table angle is passed through around 9s; the clip opens in the hallway"*).
- **Compact Letter IDs + Kinetic Garment Anchors:** Define multi-character casts once with 1-letter IDs (`A=`, `B=`, `C=`, `D=`) and specify motion-carrying garment geometry (*split long coat hem that whips like twin tails when running*), then use `A「…」` throughout for zero pronoun ambiguity and high token efficiency.
- **Micro-Object Camera Bridges:** Sustain a true continuous one-take by threading the lens *through* or *along* tiny physical props—passing through a sliding-door gap and reversing, flying along stretching melted cheese or sunlit crumbs, riding a lifted bowl up and crossing its rim into the next face, expanding continuously into a slowly rotating overhead ceiling-light fisheye, or using a flung garment sweeping full-frame as a **natural cloth wipe**.
- **Camera-Leads-Subject Velocity & Elastic Cartoon Physics:** Create explosive speed by letting the camera rush backward a **half-beat ahead** of a sprinting character before they slam-brake in tearing dust puffs; specify concrete elastic deformations rather than vague `"exaggerated"` (*door slams and warps like rubber before shuddering*, *tabletop bows deep and springs dishes aloft without spilling a drop*, *8-arm smear-frame eating*, *finishes swallowing to empty mouth before replying*).
- **100→0 Dead-Stop Contrast Payoff:** After 30+ seconds of nonstop motion and upbeat score, trigger a natural foreground wipe (cloth/door) that slams **both camera and music to a dead stop** into a locked static shot with quiet ambient birdsong and dry banter.
- **Dialogue-Triggered Whip-Pans & Strict Quote Fence:** Use an off-screen shout to trigger a sharp camera whip-pan onto the speaker, and declare `"Dialogue strictly inside 「」 only. No subtitles, no titles."` up front.
- **Asymmetric Beat Pacing & Hyper-Rewind Loop Finale:** Vary beat durations organically (`2.5–9.5s`) rather than rigid 3s blocks, and optionally close with a diegetic trigger (e.g., twirling a finger) that **rewinds both video and audio at hyper-speed** back through every milestone to the opening frame before flashing pure white for seamless rewatch loops.
- **Native Japanese Onomatopoeia Density:** For Japanese-audio hand-drawn animation on Kling 4.5, writing the entire prompt in Japanese with tactile motion/impact onomatopoeia (`バキン`, `ビリビリ`, `ビヨーン`, `バイン`, `ググッと`, `ブワッと`, `ギルギルギルッ`) encodes squash-and-stretch timing and synced foley far more densely than English paraphrases.

---

## 7. Proven Patterns From Top-Ranked Kling 4.5 Preview Prompts (Audited Dec 2026)

Distilled structural and craft mechanics observed across 12 top-ranked (`Hottest`) Kling 4.5 Preview prompts spanning 10s–45s T2V, single-ref I2V, and multi-ref action/narrative entries:

1. **Standalone Micro-Duration Monochrome Impact Frames (`0.4s–0.5s`):** Top 2D action prompts script impact frames as explicit standalone sub-second shots rather than vague VFX adjectives (e.g., `SHOT 7 (7.6–8.0s): Impact frame. Pure black screen with scratchy white ink linework of a fist driving into a torso, radial shock lines` or `White screen with smeared black ink strokes`), immediately followed by a color close-up showing concentric fabric ripples or body deformation.
2. **Explicit Contact-Hold & Hang-Time Beats:** To give strikes real physical weight instead of weightless blur, write a brief hold at peak contact before launch (*"folded over the fist, lifted off the ground, limbs hanging... A beat of hang time, then drives upward"* / *"Hold the contact for a beat: torso folds around the kick before rocketing back"*).
3. **Native 2D Animation Cadence & Rotoscope Vocabulary:** Kling 4.5 Preview directly executes traditional 2D timing instructions:
   - *Hyper-speed melee:* `"6–8 strikes or counters per second, animated on 1s, heavy smear frames, multiple-limb afterimages"`.
   - *Indie / rotoscoped texture:* `"Animated on twos and threes, bursts on ones"`, `"contours boil and tremble"`, `"smears and distortion appear only at the peak of an action, then the body snaps back to realistic proportions"`.
   - *High-craft keyframe discipline:* `"Deliberate key poses, expressive breakdown drawings, variable ink line weight... Long holds contrasted with sudden bursts; faces and designs return on-model at every key pose and contact"`.
4. **Explicit `GEOGRAPHY LOCK`, Exclusive Trait Ownership & Targeted `AVOID:` Blocks:**
   - *Axis & lane lock:* Lock which side the camera stays on and each character's lane/direction (*"The camera stays outside the oval, so in every side view both run left to right. Runner A stays in lane 4; Runner B stays in lane 3. They never swap lanes."*).
   - *Anti-bleed trait fences:* In two-fighter duels, explicitly fence unique powers, markings, and skin tones (*"The ONLY fighter with elemental powers"*, *"crimson markings strictly on the left fighter; clean unmarked skin on the right fighter"*, *"no swapping or merging fighters"*).
   - *Targeted `AVOID:` blocks:* Ban concrete scene-specific failure modes (e.g., green fluorescent light washing out skin tones, posing, walk-in approaches, or premature transformations) rather than generic filler lists.
5. **Zero-Approach In-Medias-Res Opening (`0.0s` Mid-Fight):** For tight 10–40s duels, ban slow intros explicitly at timestamp zero (*"0.0s: Frame one is already mid-fight, chest to chest... No approach, no posing."*).
6. **Spoiler / Twist Holdback Fence (`CRITICAL STORY REQUIREMENT`):** On mystery or twist shorts, explicitly prohibit the model from leaking the reveal early (*"Preserve the final six seconds exclusively for the revelation; the hidden nature of the pursuers must remain completely concealed until this final beat."*).
7. **Locked-Subject Rapid Background-Swap Match-Cuts:** For montage or time-lapse bursts, lock the subject's screen position and scale while cutting only the background every `~0.5s` (*"ROTOSCOPED TIME-LAPSE: runner stays locked in identical side-profile size and frame position while the background cuts to a new environment every half-second. Only the background cuts. The runner never does."*), bridging all cuts with continuous footsteps and breathing.
8. **Scale-Shrink & Overtake-Before-Debris-Lands Hypersonic Grammar:** Communicate extreme speed spatially rather than with buzzwords: shrink fighters from extreme foreground to tiny distant silhouettes in a handful of frames, overtake a launched opponent mid-air before they land, and resolve an entire exchange *before debris from the previous strike finishes falling*.
9. **Desaturated Base Palette + 1–2 Saturated Accents:** Nearly every top-ranked 2D clip constrains its world to a muted base (`slate gray, stone beige, dusty blue, black, white`) and reserves saturation for just 1–2 focal elements (e.g., glowing eyes + hair, or molten-amber fists vs. pale teal blade edge), preventing color mud across 45s.
10. **Dramatic Silence Drops Before Peak Impacts or Reveals:** Scripting a sudden audio vacuum immediately before a climax (*"Complete silence. A monochrome impact frame."*, *"The soundtrack suddenly disappears; only distant booms, rushing wind, and a low electronic heartbeat remain."*, or *"One long silence as the tape hangs."*) dramatically amplifies perceived impact.
11. **Two Proven 45s Architectures, Crowd-Realism Rules & Draft-to-1080p Pipeline:**
    - *Multi-shot 45s:* 18–25 variable-length shots combining `0.4–0.5s` impact frames, `1–2s` reactions, `3–4s` exchanges, and a `3–4s` closing hold.
    - *Zero-cut one-take 45s:* 5–9 continuous timed phases (`0–3s`, `3–15s`, `15–19s`, `19–35s`, `35–45s`) chained via orbital sweeps or micro-object bridges (§6).
    - *1-vs-Many crowd realism:* Explicitly forbid synchronized knockdowns and zombie recoveries (*"opponents fall one by one in sequence; downed opponents never stand back up"* / `「一人ずつ順番に倒れる」「倒れた人物は再び立ち上がらない」`).
    - *Verified production loop:* Audition complex 45s prompts in `480p Draft` first, then promote the winning seed to `1080p` via `draft_to_final_video`.
