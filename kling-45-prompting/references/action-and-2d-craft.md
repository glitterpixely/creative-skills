# Action Readability, End-State Bridging & 2D/2.5D Physical Craft

Use this guide when directing high-energy action, stylized 2D/2.5D animation, First & Last Frame transitions, or extreme wide-angle/fisheye camera work on Kling 4.5 Preview and Kling 4.0. All techniques are expressed as observable physical, optical, and timing mechanics with zero copyrighted studio, franchise, or personal names.

---

## 1. 80/20 Precision Directing & Format Routing

Spend ~20% of your structural effort with razor-sharp physical precision on **the moments that decide comprehension**—the contact point, silhouette reversal, key prop handoff, and observation hold—and delegate the other ~80% (routine footwork, bridging steps, micro-reactions) to Kling so motion stays fluid instead of stiff or overcrowded.

Pick the prompt structure that matches what actually needs direct control (deliver the chosen format directly without pausing for a format menu unless the user asks to compare options):

| What Needs Control | Best Prompt Structure | When to Use |
| --- | --- | --- |
| Kinetic energy, wild camera, fast flow | **Creative-Freedom Single Block** (~120–160 words + style lock) | 15–20s action/stylized clips where rigid 3s shot lists choke momentum |
| Story pacing while letting Kling choose micro-cuts | **Beat-Level Story Flow** (`0–4s`, `4–11s`, `11–15s` by story event) | Character drama, comedy, or escalations where event order matters more than exact cut frames |
| Exact edit points, impact frames, match cuts | **Timestamped Cut Script** (`SHOT 1 0.0–3.5s`, explicit `Hard cut`) | Multi-shot 15–45s action with `0.4–0.5s` monochrome impact frames or reaction cuts |
| Material deformation, contact physics, end-frame accuracy | **Causal Physics Chain** (footing -> contact -> deformation -> aftermath) | First & Last Frames, collisions, fluids, brittle breakage, or tactile prop interactions |
| Sound triggers the camera or character reaction | **Audio-Driven Sequence** (off-screen cue -> turn/whip-pan -> reveal) | J/L-cut bridges, suspense, whip-pans on shouts, or silence-drop impacts |
| Unbroken spatial path through a venue or combat zone | **Continuous One-Take** (5–9 timed phases + micro-object/translucent wipes) | 15–45s uninterrupted orbital wraps, chases, or flythroughs |

---

## 2. Receiver-Side Impact Mechanics & Damage Cost

Fast strikes read as weightless blur when prompts only describe the attacker swinging. Anchor heavy blows on **how the receiving body and materials deform**, using a 4-phase impact chain:

1. **Brace (Meet the Force):** Front foot plants, hip drives under the guard point, weapon/limb and rear leg form a braced diagonal while the rear heel still grips the floor.
2. **Compress to Limit:** Contact locks briefly (*hit-stop* / hang-time beat). The gap between guarding forearm and chest collapses, elbow folds back to the ribs, one shoulder drops steeply, while the hips still push upward in counter-torque.
3. **One Anchor Gives Way:** Name the exact failure point—a heel twists and slides out in a half-moon scrape, a loose plank dips under weight, or grip fingers peel open—rather than letting the whole body teleport backward uniformly.
4. **Exploit the Aftermath (Damage Pays for the Next Move):** Every real consequence alters the next beat. A chipped/shortened blade forces closer footwork; a numbed or occupied hand forces an off-hand parry; lost footing forces a roll or wall-kick recovery. Never reset fighters to an untouched neutral stance after a heavy hit.

### Kinetic Whip-Chain & Overlapping Action
- Drive acceleration sequentially from ground to tip: **foot push -> hip twist -> spine snap -> shoulder/elbow lead -> fist or blade tip arriving last**.
- Separate body arrest from secondary drag: when the torso brakes sharply, coat hems, hair, sleeves, and ribbons whip forward past the stop point before settling in a wave (*overshoot + follow-through*).
- When two limbs or fighters overlap in close quarters, prove hit vs. near-miss with a clear visual marker—either compressed cloth/flesh at contact or a razor-thin sliver of bright background light between blade and body.

---

## 3. Backward-from-End-State Planning (First & Last Frames)

When bridging a `first_image` and `tail_image` (or pairing an MCP Reference Sheet `first_image` with a real `tail_image`):

1. **List every state delta** between Frame 0 and the tail frame: subject position, facing direction, scale, hand occupancy, wetness/damage/debris, lighting temperature, and camera height.
2. **Design the penultimate beat backward from the tail frame:** Before the final pose locks, script the exact physical cause for every detail visible in `tail_image` (empty hands must visibly drop or pass the prop; wet sleeves must visibly catch spray; cracked armor or dust trails must have an impact source).
3. **Reserve deceleration room:** Leave `1.5–3s` for the subject and camera to settle cleanly into the tail composition instead of jamming new explosions, wardrobe changes, or lip-sync lines into the final second.
4. **Resolve impossible jumps early:** If the two stills require crossing an obstacle, swapping handedness, or drastically shifting perspective on a locked camera, script a visible walk-around, foreground wipe, or motivated camera arc rather than hoping the model warps cleanly across frames.

---

## 4. Screen-Space Projection & Fisheye Hard-Edge Proof

### Always Project Directions Into Screen Space
Video diffusion models interpret **camera-relative screen space**, not map compass bearings.
- **Avoid unprojected compass directions** (`runs north`, `light enters from the east`, `drifts southwest`, `往北跑`, `朝东移`).
- **Write explicit screen coordinates:** `enters from screen-left`, `drives toward the upper-right corner`, `retreats deeper into the center background`, `lunges straight toward the lens`, `light cuts diagonally from top-right to bottom-left`.

### Proving Extreme Wide-Angle & Fisheye Curvature
Extreme wide (`12–16mm`) or curvilinear fisheye (`8–14mm`) distortion reads as random camera wobble unless straight references anchor the optical projection:
- **Anchor on real straight hard edges:** Doorframes, stone pillars, floor tiles, railings, brick mortar lines, or straight weapon shafts already present in the scene.
- **State consistent curvature polarity:** Verticals near the left edge bow outward to the left; verticals near the right edge bow outward to the right; horizontals near top/bottom edges arch outward; straight lines crossing the optical center stay straight.
- **Keep static projection locked:** On a stationary fisheye shot, background curvature stays fixed (never breathing or rubber-wobbling); on a moving fisheye shot, edges smoothly curve as they sweep from center toward the frame border.

---

## 5. Copyright-Safe 2D & 2.5D Physical Craft Lexicon

Use these physical rendering and timing descriptions to direct stylized 2D and 2.5D animation cleanly **without** invoking copyrighted studio, franchise, or personal animator names. When working from an existing custom `--sref` or painterly still, still apply the zero-`"anime"` physical-medium lock in [`kling-45-preview.md`](kling-45-preview.md) §3 so stylized indie brushwork never drifts into generic TV anime.

### Timing, Cadence & Impact Framing
| Physical Technique | Prompt-Ready Description |
| --- | --- |
| **Coil-and-snap timing** *(tame-and-tsume)* | Deep compressed wind-up held for a taut beat, then skip uniform in-betweens and snap straight into the full-extension impact pose. |
| **Mixed-framerate modulation** | Hold anticipation and stance shifts on snappy stepped twos/threes (12 fps / 8 fps), then burst into fluid 24 fps full-frame motion on impact. |
| **2.5D mixed camera vs. character rate** | Smooth 24 fps 3D spatial camera orbiting around crisp 12 fps stepped hand-drawn characters with zero 3D motion blur on limbs. |
| **Wide motion smear frames** | At peak swing velocity, stretch limb and weapon into a broad tapered translucent arc with trailing silhouette echoes, snapping cleanly back on-model at the key pose. |
| **Hit-stop with live secondary motion** | Lock the impact contact point rigid for a brief beat while dust, sparks, sliding heels, and whipping fabric keep moving around the frozen collision. |
| **Pre-blast dead-silence negative freeze** | Insert a `0.3–0.5s` inverted high-contrast monochrome freeze frame with total audio vacuum right before the shockwave detonates back into full color and thunderous foley. |
| **Intra-shot speed ramp** | Full-speed sprint plunging into a `0.2×` micro slow-motion beat as armor shears open, then snapping immediately back to blistering full speed on launch. |

### Linework, Shading & 2.5D Spatial Composition
| Physical Technique | Prompt-Ready Description |
| --- | --- |
| **Outer-thick / inner-thin contour hierarchy** | Bold, heavier hand-inked outer silhouette lines locking character readability against delicate thin interior facial and cloth lines. |
| **Light-matched colored edge lineart** *(iro-trace)* | Shift contour ink along lit edges from black to warm amber, crimson, or ice-blue matching the active key light so 2D characters sit organically in bright FX. |
| **Hard-edge 2–3 tone cel shading** | Flat base color separated from 1–2 razor-sharp hard-edge shadow tiers with zero soft airbrushed gradients. |
| **Shadowless flat color-block** *(kagenashi)* | Strip cast interior shadows entirely during hyper-speed bursts, defining volume purely through crisp contour line weight and flat local color shapes. |
| **Dry-brush calligraphy surge** | Variable-weight rough brush outlines that flare into jagged dry-brush ink streaks at peak force and impact edges. |
| **Multi-plane parallax & animated backgrounds** | Foreground silhouettes, midground fighters, and painted background perspective lines shift and rotate dynamically with the orbiting camera instead of sliding flatly. |
| **Hand-painted impasto over 3D volume** | Sculptural 3D camera parallax paired with visible flat-bristle gouache/oil brush planes painted directly across skin, folds, and shadows. |

### Stylized 2D Physical FX Morphology
| Physical FX | Prompt-Ready Description |
| --- | --- |
| **Fractured cubic & polyhedral rock debris** | Shattering stone splits into sharp flat-shaded geometric blocks and cubes tumbling cleanly before fine dust rises from the fractures. |
| **Sculpted hard-edge smoke plumes** | Billowing cauliflower-shaped hand-drawn smoke clouds with crisp two-tone hard shadow edges rather than soft translucent 3D fog. |
| **Cross-star specular impact flares** | Razor-sharp 4-point or 8-point white/gold cross-star flash bursting cleanly at metal-on-metal contact before collapsing in a few frames. |
| **Concentric air-compression rings** | Expanding thin translucent circular shockwave rings peeling outward from a punch or launch point, rippling grass and dust outward in a ring. |
| **Ribbon-like stylized fluid / fire arcs** | Water, ink, or fire stretches into clean flat-shaded tapered ribbon bands with calligraphic width variation, breaking into distinct round droplets or sharp triangular embers at the tail. |
| **Zero-gravity pre-burst suspension** | Falling raindrops, grit, and loose pebbles hang motionless and tremble mid-air for a beat under pressure before blasting outward simultaneously. |
