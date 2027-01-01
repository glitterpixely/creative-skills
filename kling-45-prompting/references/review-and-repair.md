# Review and repair

Review the user's supplied result against the actual brief and reference roles. A source's performance claim does not prove the user's render meets it. Ask for a missing result only when actual diagnosis depends on it; otherwise label the advice as a prospective prompt improvement.

## Before generation

- Confirm that settings fit the named model. Full-model announcement limits are not Flash limits or proof of access.
- Count references across the combined cap and per-type caps. For editing, include the primary clip in the duration total. Resolve UI accounting ambiguity before submitting a near-limit bundle.
- **RGC Semantic Contract Check (`arXiv:2611.04916` §4.2)**: Verify every active reference has one scoped role (entity, attribute, interval), unwanted reference clothes/backgrounds/proxies are excluded by name, reference-owned traits (face geometry, voice timbre) are **not** re-described in competing prose, and all residual target facts (pose, facing, blocking, camera, timing, sound) are explicit.
- **Spatial Graph & Interaction Graph Audit (`arXiv:2611.04916` §5.2)**: Trace every beat sentence by sentence—verify prop custody (no character using an object left elsewhere), consistent clothing/location across beats, physical preconditions before outcomes, and realistic beat count for the chosen duration.
- **Caption Dialect & Continuity Check (`arXiv:2611.04916` §3.1, §5.1)**: Convert poetic metaphors and vague `"cinematic"` filler into declarative present-tense physical/camera/light actions; eliminate ambiguous pronouns (`he`/`she`/`it`) across shots; rewrite negative exclusions as visible positive states first.
- **Payload Purity, Screen-Space & Header Check (`scripts/lint_kling_prompt.py`)**: Strip URLs, review tags, and human workflow commentary (`"as shown in the reference"`, `"add BGM in post"`), replace bare world compass directions (`north/east/south/west`) with camera-relative screen space (`screen-left/right`, `foreground/background`, `toward lens`), and verify `first_image` / `tail_image` dimensions stay within `≤8%` of target `aspect_ratio` with short edge `≥300px`.
- Separate quoted dialogue (`on camera` vs. `off screen`), verbatim scene lettering (including orientation/timing), subtitles, and audio instructions.

## Inspect the result

Watch the full clip for motion continuity and narrative order. Inspect beginning, action/contact points, shot transitions, and ending frames. Listen for dialogue accuracy, voice identity, synchronization, sound direction, unwanted music, and the ending's audio continuity. Verify duration, resolution, channels, and bit depth from media metadata when making technical delivery claims. HDR also requires appropriate color metadata and interpretation; “10-bit” alone does not establish HDR.

If only stills were inspected, report visual-frame findings only. If audio was not heard, do not claim lip-sync or mix quality was verified. Separate prompt delivery, job submission, generated output, visual inspection, listening, and technical checks.

Sort findings under VBench-2.0's five faithfulness headings ([`arXiv:2503.21755`](https://arxiv.org/abs/2503.21755)) cross-mapped to Kuaishou's DRM taxonomy ([`arXiv:2611.04916`](https://arxiv.org/abs/2611.04916) §7.2):
- **Human Fidelity** *(DRM: Visual Content Integrity & Basic Motion Quality)* — anatomy, hands, faces, AI plastic skin, flicker, liquefaction.
- **Controllability** *(DRM: Basic & Multi-Shot Prompt Following, Input Image & Multi-Shot Consistency)* — camera path, subject count, shot count/order, cut timing, OCR, reference binding.
- **Creativity & Narrative** *(DRM: Visual Aesthetics, Motion Aesthetics & Narrative, Motion Magnitude)* — composition beyond flat defaults, pacing, acting amplitude vs. RL stillness.
- **Physics** *(DRM: Basic Motion Quality)* — contact, mass, collisions, fluid/solid behavior, recoil.
- **Commonsense** *(DRM: Multi-Shot Coherence & Spatial Logic)* — causal preconditions, prop custody, spatial axis, audio-visual plausibility.

## Repair the smallest demonstrated failure

| Observed mismatch | Focused revision |
| --- | --- |
| Main subject barely moves or freezes (`§7.2` stillness prior) | Replace vague low-intensity language with concrete motion amplitude, distance, speed, and endpoint; retain a locked camera if requested |
| Bold choreography/camera came out flat or sanitized (`§5.3` PE ceiling) | Write explicit caption-dialect beats, camera vectors, and timing directly instead of leaving vague gaps for built-in auto-enhance |
| Identity comes from the wrong reference or conflicts with text (`§4.2`) | Assign identity and motion to different named references; delete prose re-describing reference-owned facial/vocal details; exclude reference clothes/backgrounds by name |
| Reference pastes stiffly into the frame (`MultiRef-Compass`) | State explicit target pose, facing direction, camera angle, lighting, and active movement so the model integrates rather than copies the reference frame |
| Extra subjects appear or characters swap outfits across cuts (`ConceptMaster`, `§3.1`) | State exact subject count (`one of each`); state when multiple views depict one character; ban bare pronouns and repeat persistent entity names per shot |
| Props duplicate, teleport, or hands miss contact (`§5.2` spatial/interaction graph) | Fix contradictory preconditions in text; trace prop custody explicitly and add approach, contact materials, reaction, and recovery |
| Camera breaks the requested axis or drifts | Specify side of the action, single primary move per shot, travel direction, tracked target, and end framing |
| Keyframes become unrelated cuts, transient flashes, or static slideshows (`KeyFrame-Compass`) | Specify physical bridges or intentional `Hard cut` transitions with realistic timestamp allocations per segment; resolve incompatible poses |
| Final beat is missing | Reserve an ending hold, reduce earlier workload, or split into valid clips without changing the requested outcome |
| Voices or lines swap (especially across cuts or off-screen lines) | Tie each line and voice reference to a named speaker ID; mark `on camera` vs. `off screen` explicitly; keep listening mouths closed |
| Speech is rushed | Reduce optional action or extend within the chosen model's limits; do not silently rewrite exact required dialogue |
| Unwanted score appears | State the allowed sound layers (tied to visible actions/timestamps) and explicitly request `No music` |
| Label or UI copy changes or renders as texture | Quote exact verbatim characters, orientation (e.g., reversed on glass), surface placement, and readable hold timing |
| Targeted edit shows non-response or alters untouched content (`AVE-Compass`) | Name the exact target, interval, requested change (plus cross-modal audio consequence), and explicit preservation list; reuse the source as primary |
| Strikes feel floaty or weightless | Anchor footing and resistance on the **receiver** using the 4-phase impact chain (brace -> compress to limit -> one anchor gives way -> damage alters the next beat) before adding sparks |
| High-speed exchange is unreadable blur | Keep the pace but separate the cause from the obstruction: open framing before the clash, delay blinding flash/smoke by a beat, or lock a brief contact hold so eyes can track the silhouette |
| Fisheye or wide lens reads as random camera wobble | Anchor distortion to real straight hard edges (pillars, doorframes, tile seams, rivets) bowing outward at frame borders while keeping the optical center axis straight |
| Audio climax feels muddy or flat | Pick one dominant impact sound per beat instead of scoring every pebble; insert a brief silence drop right before the peak strike and let material aftermath carry the tail |
| Continuation restarts the action | Describe the source's final pose, motion, camera, and sound, then only the new action |

Do not assert a hidden cause such as model sampling, CFG, or seed behavior without evidence. Make one coherent revision directed at the mismatch. When further generations are authorized, compare against the same brief; do not launch an indefinite retry loop or call a rewritten prompt a verified repair.
