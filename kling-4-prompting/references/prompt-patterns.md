# Prompt patterns

These are original craft examples, not official Kling prompts, reserved syntax, or generated-output evidence. Model capabilities and availability come from [capabilities.md](capabilities.md). Replace prose reference labels with actual attachment handles only when those handles are known. Put settings outside the prompt block.

## Text-to-video: complete action in one shot

Build one dominant event with an opening, visible change, and final state in Kling's declarative present-tense caption dialect (`arXiv:2611.04916` §5.1). Use persistent entity names, concrete motion amplitude, and motivated camera movement rather than stacking vague `"cinematic"` buzzwords.

Example settings: full Kling 4.0, text-to-video, 10 seconds, 16:9; subject to access.

```text
Medium-wide shot inside a small pottery studio at sunrise, warm low sunlight entering from a tall left window. The potter in a clay-dusted linen apron lifts a freshly thrown ceramic bowl off the wheel with both hands, tilts it toward the window light, notices a hairline crack near the rim, and sets the bowl gently onto the wooden workbench. The potter's pleased smile fades into quiet disappointment. From 2.0 to 7.5 s, the camera pushes in slowly from the wheel toward the potter's face, keeping the cracked bowl in frame until it rests on the bench. Wet clay sheen and fingerprint ridges remain visible in the warm raking light. Audio: slowing wheel hum, a soft ceramic tap on wood at 7.5 s, and quiet room ambience. No dialogue or music. End with the potter's hand resting still beside the bowl.
```

## Multi-shot timestamped narrative with audio bridges (`arXiv:2611.04916` §3.1)

For 10–30s narratives with cuts, follow Kling's training caption format: monotonic `SHOT N start–end s` markers, explicit transition type (`Hard cut to...` vs. fade), persistent entity names (no ambiguous pronouns), exact on-camera vs. off-screen speaker tags, and J/L-cut audio bridges across cuts. Keep total beat density realistic for the clip duration.

Example settings: full Kling 4.0, text-to-video, 15 seconds, 21:9.

```text
SHOT 1 0.0–4.5 s Static wide shot of a rain-slicked harbor pier at dusk, sodium lamps reflecting on dark water and a weathered green sign reading "PIER 4 FERRY" on the wooden shelter. A red hatchback pulls in from screen right to screen left, stopping beside the shelter at 3.5 s with headlights sweeping across the wet planks. Rain patter and low tire crunch on wet timber play steadily.
SHOT 2 4.5–10.0 s Hard cut to a medium shot inside the hatchback, dashboard amber light illuminating the woman in a yellow raincoat at the wheel. From 4.8 to 7.2 s, off screen over the dashboard radio, the harbor dispatcher says in crisp American English: "Last ferry boards in two minutes." The woman switches off the wipers, grabs a canvas duffel from the passenger seat, and pushes the driver door open. Slight push-in from 7.0 to 9.5 s. Rain grows louder as the door opens at 8.8 s.
SHOT 3 10.0–15.0 s Hard cut to a low tracking shot from screen left as the woman in the yellow raincoat sprints along the pier toward the lit ferry ramp, duffel slung over her right shoulder, boots splashing through shallow puddles. At 12.2 s, on camera, the woman calls out: "Hold the ramp!" A deep ferry horn sounds at 13.5 s as the woman reaches the boarding gate. No music.
```

## Image-to-video: visible motion without scene drift

Let the image supply appearance. Rank movement and distinguish the moving environment from fixed architecture. A locked camera does not mean frozen subjects. To request a loop, describe the return to the initial configuration, but do not promise a dedicated seamless-loop control.

Example settings: Flash, image-to-video, 8 seconds, 720p. Confirm any requested aspect-ratio/audio controls in the current surface.

```text
Animate the supplied garden image while preserving its painted texture, composition, pond outline, and stone structures. Keep the camera fixed. The two visible koi swim along separate curved paths beneath the surface, using clearly visible tail strokes and small fin corrections; maintain two distinct fish throughout. A steady breeze bends the leaf clusters and ripples the hanging branches, then lets them rebound. Broad reflections drift across the pond behind the fish, while the stone lantern and bridge remain still. End with both koi clearly visible near the center of the pond.
```

## First & Last Frames: bridge the states

Inspect both endpoints. Explain how position, pose, prop ownership, lighting, and camera evolve between them. If the endpoints require a cut or transformation, make that choice explicit rather than asking for physically impossible interpolation. Do not assume frame-slot syntax or exact timing controls.

Example: first image shows a closed greenhouse door, last image shows the door open with a gardener holding a tray.

```text
Begin in the supplied first-frame composition and arrive at the supplied last-frame composition. From behind the closed greenhouse door, the gardener pushes it open with one shoulder while supporting the seedling tray in both hands. The door swings outward toward the camera; the gardener steps through and stops at the position shown in the final image. The camera remains at the original viewpoint, and the greenhouse geometry and daylight stay consistent. Preserve the tray and seedling count during the movement. Hear the hinge creak and two footsteps. No dialogue or music. Finish with the open door and gardener matching the final reference.
```

## Multi-keyframes: states plus transitions

Use only the keyframes needed for essential visual anchors, up to the full model's documented limit. Put them in chronological order. Describe each state and the causal bridge to the next. Do not merely list still-image descriptions. If a storyboard/grid is one reference image, describe panel reading order and whether panels mean separate shots; it does not automatically become separately uploaded keyframes.

Example settings: full Kling 4.0, 12 seconds, three keyframe inputs. Beat timings below are intent, not guaranteed slot timestamps.

```text
Use the three keyframe images in their supplied order as the beginning, middle, and ending visual states. Preserve the courier's identity, red satchel, and the rainy station throughout.
Opening: the courier stands beside the closed ticket booth, holding the brass key shown in the first image.
Middle: they notice the locker opposite the booth, cross the platform, and insert that same key with their right hand. Track sideways with them at waist height, then move closer as the locker opens, reaching the second keyframe state.
Ending: they lift the folded blue scarf from inside, smile with recognition, and hold it against their chest, arriving at the third keyframe. Ease the camera to a still medium close-up for the last moment.
One continuous take. Rain, footsteps, the key turning, and the locker latch are audible. No dialogue or music.
```

## Omni: separate ownership of identity, action, camera, and style (`arXiv:2611.04916` §4.2)

Enforce all three RGC contract rules before writing beats:
1. **Scoped Binding**: Name which asset owns each dimension and exclude unwanted reference clothes/backgrounds **by name**.
2. **Authority Consistency**: Do **not** re-describe intricate face geometry, voice timbre, or reference-locked details in prose—defer governed attributes to the reference unless declaring an explicit scoped override.
3. **Residual Sufficiency**: Write out every unreferenced target fact (pose, facing direction, blocking, cuts, camera, lighting, timing, audio).

```text
Use the character portrait for the dancer's face, hair, jacket, and body proportions; the portrait's studio backdrop and standing pose are not referenced. Use the performance reference video only for the body, hand, and foot choreography and its rhythm, retaining the same spin, low step, and final raised-arm hold; the reference performer's face, outfit, and room are not referenced. Use the rehearsal-room image for the wood-floored layout and warm sidelight. Show one dancer. Begin in a full-body view, track laterally from left to right to keep both feet visible through the low step, and settle into a centered full-body composition as the dancer holds the final raised-arm pose. Hear shoes scuffing and planting on the wooden floor and a sharp final exhale. No added music.
```

### Omni multi-speaker scene: scoped binding, named clothing exclusions & off-screen voice persistence

When combining multiple portraits with a voice reference across cuts, bind each speaker ID to its portrait and voice, exclude unwanted reference clothing by name so the scene's wardrobe takes authority cleanly, and keep off-screen speech anchored to the correct speaker ID across cuts (`arXiv:2611.04916` Fig. 4).

Example settings: full Kling 4.0, Omni Reference (2 character portraits + 1 voice reference audio), 18 seconds, 16:9.

```text
SHOT 1 0.0–7.5 s Static wide shot of a dim archive room, late afternoon light slanting through high slatted blinds into faint dust haze, metal shelving along the back wall and a lit green banker's lamp on the center table. The archivist takes facial identity from the first portrait and the courier takes facial identity from the second portrait; the winter coats and scarves in both portraits are not referenced. The archivist leans over the table in a rolled-sleeve charcoal shirt, spreading a folded map; the courier sits in the right foreground in a tan utility vest, back three-quarters to the camera. The archivist speaks in the supplied voice reference from 0.8 to 6.8 s: "Every delivery on this ledger stopped on the same night."
SHOT 2 7.5–12.5 s Hard cut to a static medium shot of the archivist, side-lit from the right with the metal shelving behind. The archivist, on camera, taps the map twice and says (8.2–11.8 s): "Look at the stamp. That ink is fresh."
SHOT 3 12.5–18.0 s Hard cut to a static medium shot of the courier, green lamp glow on the left cheek and "RECORDS ROOM" reversed on the frosted door glass behind. The courier lowers their gaze to the table, mouth closed, nodding once while the archivist, off screen, speaks in the same supplied voice reference (13.6–17.2 s): "Take the north stairs before anyone checks the log." Quiet paper rustle and room tone throughout. No music.
```

### White-model, depth, wireframe, and layout references

Assign geometry, relative depth, blocking, motion, camera, and timing to the structural reference. Assign surface appearance, lighting, costume, and identity to separate visual references. Explicitly replace proxy materials; retain only the intended structural features. A diagram is not automatically a frame-accurate control track.

```text
Use the white-model video for camera travel, the runner's path, obstacle spacing, and the timing of the vault. Replace its proxy runner with the character from the portrait reference and render the set as the rain-soaked neon alley from the environment image. Preserve the white-model video's camera height and left-to-right travel. The runner plants a hand on the barrier, clears it, lands, and keeps running before the camera settles at the alley exit. Keep the character's coat and bag consistent. Replace all gray proxy surfaces with the finished scene; no wireframes or depth-map shading appear in the output.
```

## Creative recreation: preserve selected structure, replace assets

Name inherited pacing, transitions, composition, and performance separately from replacement objects. Replacing a product may require new hand contact and material behavior; keep the function of the action without forcing incompatible geometry.

```text
Use the reference ad video for its three-shot pacing, camera directions, and transition timing. Replace its featured product with the amber glass bottle in the product image, preserving that bottle's silhouette, cap, and label. Adapt the hand grip to fit the new bottle. Follow the source's progression: opening tabletop reveal, close view of the hand lifting the product, then a centered final display. Use the cream backdrop from the background image. Keep the supplied label facing the camera in the final shot. Do not inherit the source brand, lettering, or soundtrack. Hear the bottle lift and settle onto the table with quiet studio ambience. No music.
```

## Physical action: cause before spectacle

Define the participants, axis, approach, contact, reaction, recovery, and endpoint. Use effects to reveal force. Keep rapid action readable through a stable camera relationship; a reaction beat may be brief without removing causality.

```text
Use the two character images for the armored courier and the masked pursuer, one of each. In a single lateral tracking shot, the courier runs left to right across the wet rooftop while the pursuer closes from behind. The courier plants the left foot, turns, and strikes the pursuer's raised staff with the metal bracer. Sparks appear only at the bracer-staff contact. The staff deflects outward; the pursuer staggers one step back while the courier recovers balance and resumes running to the right. The camera continues parallel to the rooftop without crossing to the opposite side. Hear fast footsteps, a sharp metal impact, and a sliding recovery step. No music. End with the courier reaching the stairwell and the pursuer still on the roof.
```

## Dialogue and stereo scene sound

Attach each voice to an identity; use exact dialogue and distinct turns. At ordinary conversational speed, roughly two to three words per second can help estimate English speech space, but pace, language, pauses, and emotion change the budget. Treat this as an editorial estimate, not a model limit.

For stereo intent, describe sound sources in screen or camera-relative space. Do not fabricate pan values or assume discrete stem export. Movement that changes a source's screen position should have consistent sound direction.

```text
The mechanic stands on the left and the pilot on the right beside the grounded aircraft. Bind the supplied voice reference only to the mechanic. Begin in a medium two-shot. The mechanic looks up, wipes their hands on a cloth, and says in calm British English, "Give me one more minute." The pilot waits for the line to finish, glances toward the runway, then answers in a brisk American accent, "That's all we've got." Keep each speaker's mouth movement aligned with their own words; the listening character remains silent. A service cart rolls from screen right to screen left behind them, its engine sound moving with it across the stereo field. Keep the voices clear above the distant wind. No subtitles or music. End on their exchanged look.
```

## Visible text, logos, and UI

Specify literal copy, location, appearance, visibility interval, and behavior under camera movement. For UI, define a few states and the action causing each change; avoid contradictory simultaneous screens. Distinguish scene text from captions. Inspect spelling in the actual render; use a finishing tool if exact commercial copy remains unreliable.

```text
Use the interface reference image for the screen layout, typography, and colors. Begin with the central button reading "START". A fingertip presses it once; the button depresses, a circular progress indicator fills clockwise, and the heading changes to "READY". Keep the surrounding icons and panel layout fixed. Hold the final screen long enough to read "READY" clearly. The camera makes a slow, slight push toward the display without rotating. A soft click accompanies the press and a short chime accompanies completion. No spoken dialogue, additional captions, or music.
```

## Targeted editing: change plus preservation

Identify the primary video, target, interval/event, and requested change. Supporting clips are references, not additional editing masters. Preserve accepted edits and unaffected action, identity, geometry, camera, lighting, timing, and audio to the extent relevant. A text request for preservation is not a guarantee of pixel-identical output.

```text
Edit the primary video. During the final close-up, change only the performer's expression from a broad smile to a small, relieved smile: soften the eyes and keep the mouth mostly closed. Preserve the existing opening, all earlier acting, the face and hairstyle, body movement, costume, camera movement, shot boundaries, background, lighting, and current soundtrack. Finish at the same framing and moment as the source.
```

## Continuation: future-use or verified available mode

Read the availability note before offering native extension. For an available continuation tool, inspect the source ending and carry pose, velocity, screen direction, prop ownership, camera movement, lighting, and sound into the added segment. Do not invent backward extension support.

```text
Continue directly from the source video's last frame. The cyclist is still moving rightward, hands on the handlebars, with the red bag secured over the rear wheel. Carry the existing camera tracking speed and evening light into the new footage. The cyclist rounds the visible bend, slows beside the lit cafe, places one foot on the ground, and turns toward the door. Keep the bicycle and bag unchanged. Continue the tire noise into the braking sound and evening street ambience. Do not replay the approach or restart from an earlier pose. End on the stopped bicycle beside the cafe.
```

If native extension is unavailable, present this as creative direction for a separately generated adjacent clip, with its own valid duration and an explicit edit/stitch step. Do not imply that a source-video upload can automatically be used as an extension on any mode.
