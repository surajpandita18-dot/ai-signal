# Terafab reel: photo b-roll style

This remakes the Terafab story in a news-explainer style:
- real photos with slow push-ins
- black number cards (1,700 football fields, 2%, 200 billion chips, ×50)
- a Manhattan satellite overlay showing Terafab's footprint as about 2.7 Central Parks
- sentence-case captions with orange keywords
- a synthetic narrator

## Cover
The cover uses big white and yellow headline lines ("WORLD'S BIGGEST BUILDING") over the satellite photo, with a real photo of the subject in the bottom corner.

## Photos
Put the photos in `../img/` (not committed). They're fetched from upload.wikimedia.org; `find_photos.sh` searches Commons and shows each photo's license.

| File | Source | License |
|---|---|---|
| giga | Gigafactory Texas Building 1, Larry D. Moore | CC BY 4.0 |
| manh | ISS-38 Manhattan with Central Park, NASA | PD |
| night | ISS-43 Earth sunrise/aurora, NASA | PD |
| clean | Semiconductor clean room, Jefferson Lab/DOE | PD |
| esmc | ESMC Dresden construction, Bybbisch94 | CC BY-SA 4.0 |
| waferr | Silicon wafer researcher, US DOE | PD |
| wafer12 | 12-inch silicon wafer, Peellden | CC BY-SA 3.0 |
| musk | Elon Musk Colorado 2022, US Air Force/Trevor Cokley | PD |
| sunrise | ISS072e030246 orbital sunrise, NASA | PD |

Credit the CC BY and CC BY-SA photos in the caption.

## Facts
- Size and cost: SpaceX/Tesla, March 2026.
- Construction window, Dec 1 2026 to Dec 31 2028: Texas state agreement, via KXXV.
- 100 to 200 billion chips a year, and the 20 GW vs 1 TW figures: Electrek and SiliconANGLE, March 2026.

## Pipeline
The same steps as `multi-agent-architectures`: `gen.py`, then `build_vo.py`, then `render.js video`, then `audio.py`. The music is Mixkit "Sci-Fi Score" (#464).
