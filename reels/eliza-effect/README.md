# ELIZA effect reel (illustrated-story format)

Format copied from a red gothic storybook reel: a micro-story, then the named concept, then everyday examples, then the CTA.

- **Scenes:** 10 AI illustrations made with Canva generate-image, all sharing one style prompt (hand-painted gouache, deep crimson paper, elongated figures in black coats, no text). Export each at full resolution through create-design ("Photo-only page") and export-design (png 1080x1920) into `full/NN.png`.
- **Frame:** a black header band (avatar, handle, two-line hook) at the top, with the image below it and a slow push-in.
- **Captions:** Inter Black, white with a black stroke; the active word is yellow.
- **Pipeline:** `gen.py` (Chatterbox TTS), then `build_vo.py` (alignment to tok.json), then `render.py` (PIL frames to ffmpeg), then `audio.py` (music + SFX mix, -14 LUFS). Mux, then `add_cover.sh`.
- **Sources:** Weizenbaum, Communications of the ACM (1966); Weizenbaum, Computer Power and Human Reason (1976).
