# Kling Image 4.0 Prompt Patterns

Original craft patterns aligned with Kling Image 4.0's live-verified UI (`2026-11-24`) and official release note conventions (`2026-11-17`). Replace prose reference labels with live `@` handles in the Kling prompt box. Put settings outside the fenced prompt block.

## 1. Commercial Still-Life / Product Shot (% Frame Occupancy + Quoted Label + Lighting)

Use approximate frame-occupancy percentages, explicit foreground/midground/background occlusion, directional lighting, and verbatim quoted packaging copy.

Settings: Default Mode · `4K UHD` (draft at `2K HD`, promote to `8K UHD` for print/crop) · `3:4` · Output `4`.

```text
Vertical editorial still-life product photograph of an artisanal ceramic espresso cup and matching glass carafe on a sun-warmed travertine counter. Slightly above center, the matte sage-green ceramic cup sits on a folded unbleached linen napkin, occupying approximately 35%–40% of the frame, with subtle stoneware speckle and fine glaze crazing visible along the rim. Behind it to the right, occupying approximately 20%–25% of the frame, a clear borosilicate carafe holds dark amber espresso with sharp refractive glass edges; its front minimalist cream paper label reads "SOLSTICE" in thin black uppercase sans-serif with smaller text "SINGLE ORIGIN · ROAST 04" underneath. A blurred olive branch enters the lower-left foreground for soft depth occlusion, while two whole roasted coffee beans rest near the lower-right edge. Strong late-afternoon sunlight enters diagonally from the upper right, casting crisp elongated shadows across the pitted stone surface and catching bright specular highlights on the glass rim and espresso meniscus. Natural 35mm film grain, restrained highlight bloom, true-to-life color rendition. No watermarks or extra logos.
```

## 2. Character Casting Portrait (Reusable Element Library Asset)

Use `Character Profile:` with specific facial geometry, age markers, imperfections, and wardrobe, closed with a standardized neutral casting frame so the saved Element transfers cleanly into Series Mode and Kling 4.0 Video.

Settings: Default Mode · `4K UHD` · `3:4` · Output `4`. Save best output to **Element Library**.

```text
Character Profile: Elena Morales, a 44-year-old harbor tugboat engineer from Bilbao.
She has a weathered square jawline, prominent cheekbones, light crow's-feet around deep-set hazel eyes, and a faint pale scar bisecting the outer tail of her left eyebrow. Her nose bridge is straight and slightly broad; her lips are unadorned with a calm, unsentimental half-closed expression. Her thick dark-brown hair with silver streaks at the temples is pulled back into a practical low bun with loose windblown strands along the nape. She wears a faded navy canvas chore jacket with brass snap buttons over a salt-worn heather-gray Henley, and a small tarnished silver stud in her left ear.
Her shoulders are square and turned slightly off-axis while her head faces straight into the camera at eye level under soft, diffused 45-degree natural daylight.
A photorealistic, front-facing, waist-up portrait of a real person, against a simple indoor background with a weathered, mottled gray wall.
```

## 3. Series Mode Storyboard (8–10 Frames -> Direct Bridge to Kling 4.0 Video Keyframes)

Put a **Global World, Character & Visual Anchor** at the top, then number beats (`01 | Title · Shot Scale. Description`) with explicit continuity hooks. Remember: **Globe and `TT` Font icons are unavailable in Series Mode**; keep any text instructions inside the prompt prose.

Settings: **Series Mode** · `2K HD` or `4K UHD` · `21:9` or `16:9` · Output `8` (or up to `10` to feed directly into Kling 4.0 Video Multi-Keyframes). Optional: `@Image1` = Element Library character portrait.

```text
A rain-swept Tokyo backstreet at blue hour, wet black asphalt reflecting warm amber ramen-shop lanterns and cool cyan vending-machine glow. Gritty 35mm anamorphic film grain, shallow depth of field, natural wet fabric textures, consistent overcast drizzle throughout. The courier takes identity from Reference Image 1 and wears a matte charcoal waxed-cotton trench coat with a weathered red canvas satchel strapped across the chest throughout all eight frames.

01 | Rooftop Arrival · Wide low-angle shot. The courier stands on the rain-slicked concrete ledge of a five-story tenement overlooking the narrow alley below, coat hem whipping leftward in the wind, holding a brass cylinder case in the right hand.
02 | Alley Entry · Medium tracking shot from behind at street level. The courier steps off the fire-escape ladder into the wet alley, splashing into a shallow puddle; the same amber lantern row stretches down the left wall.
03 | Pausing at the Shutter · Medium side shot, continuing directly from the alley entry. The courier stops beside a half-drawn corrugated metal shop shutter, tilting their head toward footsteps echoing from the cross-street ahead, left hand resting on the red satchel strap.
04 | Checking the Case · Tight close-up of the courier's rain-beaded hands opening the brass cylinder clasp just enough to reveal a folded blue blueprint edge inside, amber lantern light catching the wet brass.
05 | Headlights Around the Corner · Wide shot down the length of the alley, same amber lanterns on the left. Two harsh white sedan headlights sweep across the wet brick wall as a dark car noses into the far end of the lane; the courier presses flat against the corrugated shutter in the right foreground.
06 | Slipping Through the Gap · Medium close-up from inside the dim stairwell doorway looking outward. The courier ducks under the half-drawn metal shutter into the cool dark interior while white headlight beams slice across the rain outside.
07 | Ascending the Stairs · High-angle shot looking down a narrow concrete stairwell lit by a single flickering green fluorescent tube. The courier climbs two steps at a time, coat dripping onto the concrete, brass case tucked under the right arm.
08 | Rooftop Hand-Off · Medium two-shot on the upper landing doorway opening back into rain. The courier extends the brass cylinder case toward an older watchmaker in a dark wool overcoat silhouetted against the glowing city skyline, ending the sequence in quiet relief.
```

## 4. Dense Typography Poster / Long-Form Product Detail Page / Web Design

Chunk copy into explicit spatial zones, quote every rendered string verbatim, and include an **explicit target-language lock** so no unintended bilingual characters appear.

### 4A. Typography Poster (Default Mode + `TT` Font or Font Reference)
Settings: Default Mode · `4K UHD` (or `8K UHD` for print) · `3:4` · Output `4` · `TT` Font: select e.g. `Modern Rounded Sans` / `Tall Condensed` or upload a font reference image.

```text
Minimalist Swiss exhibition poster printed on heavy warm off-white matte cotton paper (#F4EFE6) with subtle paper grain and fine offset ink texture.
Top zone (upper 22%): bold architectural uppercase headline "KINETIC LIGHT" in deep charcoal (#1A1A1A), flush-left aligned with tight tracking; directly beneath in smaller uppercase "AUTUMN ARCHITECTURE RETROSPECTIVE".
Center zone (middle 55%): crisp studio photograph of a brutalist concrete atrium pierced by a single diagonal shaft of warm ochre sunlight (#D9822B), cleanly framed inside a thin 1pt charcoal border with generous outer margins.
Bottom zone (lower 23%): three evenly spaced columns separated by fine vertical rules—Left column: "DATES" / "OCT 14 – DEC 20, 2026" / "TUE–SUN 10:00–19:00"; Center column: "VENUE" / "KUNSTHALLE NORD" / "GALLERY HALL 03"; Right column: "ADMISSION" / "GENERAL $18" / "STUDENTS FREE".
All text must be in English only, razor-sharp, properly aligned, and free of misspelled words or stray symbols.
```

### 4B. Long-Form E-Commerce Product Detail Page or Website (`Skill` Mode)
Settings: **Skill: `Product Detail Page`** (or **`Web Design`**) · `4K UHD` or `8K UHD` · `Auto` · Output `2` · `@Image1` = product photo. Post-process individual modules with **Layer Editing** if copy tweaks are needed.

```text
Create a complete, fully English-language long-form e-commerce product detail page featuring the matte black titanium travel kettle from Reference Image 1, preserving the kettle's exact silhouette, spout curvature, and handle geometry throughout every section.
Band 1 (Hero Header): Clean editorial light-stone studio backdrop (#EDE9E1), large hero view of the kettle steaming softly on the right; left side headline "BOIL ANYWHERE. ZERO PLASTIC." with subhead "Grade-1 Pure Titanium · 450ml Ultralight Travel Kettle" and compact badge "320g WEIGHT".
Band 2 (3-Column Feature Strip): Three symmetrical visual cards on warm off-white (#F7F5F0) with crisp icons and short callouts: "01 / 4-MINUTE FAST BOIL — 600W concealed heating base", "02 / PURE TITANIUM LINER — No metallic aftertaste, corrosion-proof", "03 / DUAL-VOLTAGE 100–240V — Detachable cord packs inside lid".
Band 3 (Cutaway Material Close-Up): Macro detail visual showing the brushed titanium interior seam and silicone-sealed spill-proof lid with callout arrows reading "Food-Grade Silicone Gasket" and "Precision Pour Spout".
Band 4 (Specifications Table): Clean two-column minimal table titled "TECHNICAL SPECIFICATIONS" listing "Capacity: 450 ml", "Weight: 320 g", "Dimensions: 78 x 205 mm", "Power: 600W / 100–240V", "Included: Kettle, Linen Pouch, Travel Cord".
All website content, headings, badges, callouts, tables, and labels must be in English only. Do not include any Chinese characters or Chinese-language content anywhere on the page. Keep clean margins between bands for layer-by-layer editing.
```

## 5. Surgical HEX Color Replacement & Tone Transfer

### 5A. Surgical Object-Only HEX Recoloring
Settings: Default Mode · `4K UHD` · `Auto` · Output `4` · `@Image1` = source commercial still life.

```text
Change only the colors of the specified objects in Reference Image 1. Preserve the original commercial still-life photography quality, composition, textures, and realistic specular reflections so the modified image looks as though it was originally photographed in this color palette.
Replace the seamless backdrop color with HEX#E9DFD2.
Replace the jar lid color with HEX#2E5E34.
Replace the ceramic coaster color with HEX#C46A2D.
Replace the linen cloth color with HEX#6F7C6B.
Do not alter the product shape, label lettering, camera angle, or lighting direction.
```

### 5B. Reference Tone Recreation
Settings: Default Mode · `4K UHD` · `Auto` · Output `4` · `@Image1` = mood/grade reference, `@Image2` = target scene/subject.

```text
Use the tonal atmosphere, contrast curve, black levels, saturation, and color temperature of Reference Image 1 to re-grade Reference Image 2. Preserve all subjects, poses, architecture, and composition from Reference Image 2 without inheriting any objects or setting from Reference Image 1.
```

## 6. Sketch / White-Clay / Green-Screen Plate -> Final Render (With `Avoid:` Tail)

Settings: Default Mode · `4K UHD` or `8K UHD` · `16:9` · Output `4` · `@Image1` = uploaded sketch, clay render, or green-screen plate.

```text
Use Reference Image 1 (the green-screen studio still) as the exact subject, pose, costume, and camera perspective reference. Replace the entire green screen, studio floor tape, overhead metal trusses, and white softbox lights with a misty coastal basalt cliffside at overcast dawn. Wet dark volcanic rock formations frame the left midground, coarse sea grass bends in the ocean breeze along the cliff edge, and pale gray North Atlantic surf breaks far below into layered sea fog. Remove all artificial lighting and studio equipment completely. Light the subject exclusively with cool, diffused overcast coastal daylight matching the new environment, blending soft ambient shadow transitions across the face and wool coat while preserving exact facial identity, posture, and fabric weave. Natural 35mm theatrical film grain, grounded atmospheric depth transitioning from the sharp foreground subject to softly veiled distant sea stacks.
Avoid: green-screen spill, studio lights, trusses, tripods, artificial rim glow, saturated fantasy neon, plastic skin, excessive HDR, text, logos, and watermarks.
```

## 7. Non-Destructive Optical / Lens / VFX Pass

Lock every scene element verbatim upfront, then alter **only** the optical camera physics or VFX layer.

Settings: Default Mode · `4K UHD` · `Auto` · Output `4` · `@Image1` = source frame.

```text
Without changing any original content, subjects, vehicles, buildings, composition, camera position, or spatial perspective in Reference Image 1, enhance the image solely through realistic photographic motion blur and camera-movement physics to create a cinematic high-speed tracking shot. Do not add, remove, or reposition any elements. Keep the foreground subject and vehicle crisp and locked in focus, while introducing directional radial motion blur and speed-stretching across the asphalt, roadside barriers, buildings, and distant lights following the camera's forward trajectory. Simulate a 180°–270° shutter angle so specular highlights extend into natural linear light streaks while preserving fine surface texture on the tracked subject.
```
