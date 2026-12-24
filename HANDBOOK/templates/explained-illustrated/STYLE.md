# explained-illustrated: STYLE prompt blocks

`build.py --stage prompts` appends the block between the STYLE markers to every shot prompt. Change it here only, and
in one place: every episode of a series must use the same text, or the look drifts between episodes.

## Base style (every shot, every genre)
<!-- STYLE -->
Vertical 9:16 2D hand-inked comic book illustration, graphic novel style: thick bold black ink outlines, hand-drawn crosshatch shading, flat cel colours, warm painterly textured background, cinematic lighting. NOT 3D, NOT a render, NOT photographic. Cute chibi characters: big round simple white faces with tiny dot eyes and small mouths, small bodies, drawn large in the lower two thirds of the frame. Keep the top fifth of the image as calm empty sky or dark space. No text, no letters, no words, no logos, no watermark.
<!-- /STYLE -->

Why each clause is there (r29 tests, 21 Dec):
- "2D hand-inked comic … NOT 3D, NOT a render": without it Canva drifts to glossy 3D/painterly (first test failed).
- "big round simple white faces with tiny dot eyes": the ref's signature. Also repeat it inside each character entry, because a bare style clause loses to a detailed character text (Paul drifted to a tan, detailed face in 2 of 30 shots).
- "drawn large in the lower two thirds" + "top fifth calm": the header (handle / TITLE / EXPLAINED) sits at y 130–340 and the chips at y 395–500; busy art there makes them unreadable.
- "No text, no letters": the model writes fake signs and book titles otherwise. On screen we show only our own overlays.

## Genre add-ons (put after the scene, before the base style; pick one per series and keep it)
| Series lane | Add-on sentence | Palette / light |
|---|---|---|
| Movies / books (Dune, LOTR, Oppenheimer) | "Setting and costumes follow the story's world; no actor likeness." | from the world: desert gold, castle stone, night blue |
| AI founder / company stories | "Modern setting: offices, garages, server rooms, stages, city at night. Friendly caricature, no real logos." | cool blue screens + warm desk lamps |
| Famous production bugs / outages | "Setting: server racks, glowing monitors with abstract red error shapes (no readable text), control rooms, worried engineers." | red alarm light against dark blue |
| History / science stories | "Period-accurate clothes and tools for the era named." | sepia + one strong accent colour |

## Shot add-ons (append when they apply)
- Fight, death or injury: "No blood, no gore." (r29 s17, s22, s27).
- An adult who comes out child-like in chibi: "a grown adult woman/man (not a child)" (Kynes came out as a child on the first try).
- A screen, page or sign in shot: "the screen shows only abstract shapes and glow, no readable text".
- A real person (founders, engineers): see CHARACTERS.md "Real people". Add: "friendly respectful caricature, not a photo, not a likeness of a photo".

## What never goes in a prompt
- Actor names or "looks like <actor>". Describe the character's look in our own words.
- The reference account's images, or "in the style of @oddarchive_101". The style is described in words only.
- Real logos, brand marks or trademarked mascots, and readable text of any kind.
