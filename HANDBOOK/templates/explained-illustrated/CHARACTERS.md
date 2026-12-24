# explained-illustrated: CHARACTERS sheet procedure

The image model has no memory between shots. The only thing that keeps Paul looking like Paul across 30 images is
the **same text, word for word, in every prompt**. `characters.json` holds that text; shots name a character only as
`{key}` and `build.py --stage prompts` pastes the full entry in. Never write a bare name ("Paul walks…") in a scene.

## 1. Write the sheet (10 min, before any image)
One entry per **look**, not per person. A new outfit, age or eye colour is a new key (`paul`, `paul_desert`, `paul_fremen`).
Each entry has five parts, in this order:
1. **Name and role + age word**: "Duke Leto, a man", "a grown adult woman (not a child)". Chibi makes adults look like kids, so say "grown" for adults who must read as adults.
2. **The face rule, repeated**: "with a big round simple white chibi face with tiny dot eyes and a small mouth". This applies to everyone except deliberate exceptions (the Baron's pale bald head, the Reverend Mother's wrinkles).
3. **Hair, then facial hair**: colour + length + shape.
4. **The one feature that must never drop**, stated as "always": "a neat dark full beard (always bearded, also when lying down)", "a scar along his jaw", "plain dark eyes (not blue)".
5. **Outfit for this look**: colour + garment + one prop.

Take looks from the **source** (film stills or the book's descriptions, checked), not from memory, and write them in
our own words with no actor names.

## 2. Test the hard ones (5 min)
Generate one test shot each for the 2–3 characters who appear most often, plus anyone unusual (aliens, children,
a real person). Put them side by side. If any reads wrong (age, face style, colour), fix the **sheet** text, not the
single prompt, then regenerate.

## 3. After all images: the drift pass (5 min, required)
Make one contact sheet of every image (`ffmpeg … tile`), then check per character:
- the face style matches the rest (white round chibi vs a detailed, tan or realistic face)
- the must-have feature is present (beard, scar, eye colour)
- the phase is right (no blue Fremen eyes on Paul before Part Two)
Regenerate the drifted shots with the same prompt (it is random per try), or recolour/paint small things in
Photopea if one region is wrong (eye colour, hair tone). Note each fix in the reel's PLAN.md.

## r29 drift that QA found (21 Dec), and the rule each one became
| Drift | Where | Cause | Prevention (now in the sample sheet) |
|---|---|---|---|
| Paul's face switched to a curly-haired, round, tan, detailed face | s19 tent (~106 s), s28 with Chani (~150 s) | His entry said "a calm serious face" with no face rule, and the detailed scene text won over the general style clause | Every character entry repeats "big round simple white chibi face with tiny dot eyes" |
| Paul already had glowing Fremen-blue eyes in Part One | s24 (~138 s) | The scene had "Fremen with glowing blue eyes" next to Paul, and the colour leaked | "plain dark eyes (not blue)" in every Paul entry until the story gives him blue eyes. Keep blue-eyed characters in their own clause |
| Gurney drawn blond with long hair | s09 (~48 s) | Sheet said "sandy-blond", written from memory and wrong for the 2021 film | Looks come from checked sources. Gurney is now "short dark-grey hair, grey stubble, jaw scar" |
| Leto lost his beard while lying down | s16 (~93 s) | Pose shots drop secondary features | Must-have stated as "always bearded, also when lying down" |
| Kynes came out as a child | s23 first try | Chibi plus "woman" reads young | "a grown adult woman (not a child)" |

## Real people (AI founders, CEOs, engineers in bug stories)
- **Respectful caricature only.** Friendly chibi version: hair, glasses, signature clothing (black turtleneck, leather
  jacket, hoodie). No exaggerated body features, no mockery of looks, age, ethnicity, disability or accent.
- **No likeness of a photo.** Describe the look in words. Never upload or reference a photo of the person, and never use photoreal style.
- **Nothing defamatory.** Pictures show only what the script can source: no crimes, drugs, crying or humiliating scenes
  unless that event is public record and in FACTCHECK.md. For allegations, say "alleged" in the voice and keep the
  picture neutral (a courtroom exterior, a headline shape with no readable text).
- **No fake quotes.** On-screen or captioned quotes must be verbatim and sourced (preflight K13). Paraphrase in narration otherwise.
- **Private people stay out.** Name only public figures acting in their public role. Engineers in a bug post-mortem
  are "an engineer" unless they publicly identified themselves.
- **Logos:** never draw real logos. Use the company's colours plus a generic shape ("a blue bird-like icon" is still too close, so use "a blue rounded app icon").
- **Disclosure** in every caption (IG + YT): "Illustrations are AI-generated caricatures for commentary; not
  affiliated with or endorsed by <person/company>." Keep "Voice: AI voice (open source)."
