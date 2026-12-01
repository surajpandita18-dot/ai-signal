# ThinkSafari YouTube channel kit

For the channel launch and the first video, "The AI Data Heist". Nothing here has been uploaded or published.

## Files

| File | Size | Use |
|---|---|---|
| `thumb-A-nobody-asked.jpg` | 1280x720 | Lead thumbnail. The dataset grid from the cold open, two blurred tiles glowing red, "NOBODY ASKED." |
| `thumb-B-legal.jpg` | 1280x720 | A phone showing a generic grid of posts, red stamp "LEGAL?" |
| `thumb-C-billion.jpg` | 1280x720 | "$1.5 BILLION" next to a stack of generic hardbacks stamped "PIRATED" |
| `spares/thumb-C-it-was-on.jpg` | 1280x720 | Not for the test (see scores). Could be the cover for Short 5, "3 settings" |
| `banner-2560x1440.jpg` | 2560x1440 | Channel banner |
| `pfp-1-monogram-800.jpg` | 800x800 | Profile picture, oxblood SP monogram |
| `pfp-2-portrait-800.jpg` | 800x800 | Profile picture, Suraj's real photo (suraj_25.png), exposure and contrast only. Listed in `.gitignore`; never commit or push it |
| `checks/` | | Mobile-size checks: each thumbnail at 320x180 and 168x94, all three side by side, banner crops for mobile, tablet and desktop, and both profile pictures as a 98 px circle |
| `build/` | | Source HTML and the render script. `node build/render.cjs build/thumb-a.html out.png 1280 720`, then `build/check.sh out.png thumb-A-nobody-asked.jpg` |

All thumbnails are well under 2 MB (74 to 132 KB). None use a face. The portrait is a dim frame with a neutral look, and at 168 px it became a dark shape that competed with the words; the film also never shows Suraj on screen, so a face would promise a talking-head video. A well-lit photo could be worth a later test.

## Channel name and handle

Recommended name: ThinkSafari, with the handle @thinksafari so it matches Instagram. Suraj's full name goes in the banner and the description, which keeps the quiet-brand rule (series first, person second).

Other options:

- Name "ThinkSafari · Suraj Pandita" if he wants his name in search results and on every video card.
- Name "Suraj | AI Made Simple" to copy the Instagram display name exactly. It's friendly, but "AI Made Simple" is used by a lot of channels and is hard to own.
- Handles if @thinksafari is taken: @thinksafari.ai, @thinksafarihq, @surajpandita.

## Channel description (about 800 characters)

> ThinkSafari explains AI in plain English. I'm Suraj Pandita, an AI product manager in India, and I make videos for people who use AI tools every day and want to know what happens behind them.
>
> Expect two kinds of videos. Documentaries follow one story to the end, through the court filings and the money. Explainers take one tool or idea and show how it works. Most videos end with something you can do, like a setting to check or a question to ask before you sign up.
>
> Every claim gets a named source on screen. When a story has an India angle, I cover it, because the rules here are often different from the US and Europe and most AI coverage skips that part.
>
> New videos: [UPLOAD RHYTHM, e.g. one documentary a month, Shorts every week]
>
> Instagram: @thinksafari
> Business enquiries: [EMAIL]

## Channel keywords

AI explained, artificial intelligence, AI India, AI documentary, AI news explained, ChatGPT, generative AI, AI privacy, AI copyright, AI product manager, tech explained in English, AI for beginners, ThinkSafari, Suraj Pandita

## Links

1. Instagram: instagram.com/thinksafari (the main daily channel; put it first)
2. LinkedIn: Suraj's profile, since the AI PM credential lives there
3. Sources page: one public page per video with every source link. The description in PUBLISH.md currently says "Full list with links: factcheck.md", and viewers can't open that file. A public Google Doc, Notion page or GitHub page with the factcheck.md table would fix it.
4. Later: a newsletter or WhatsApp channel, if he starts one

## Channel trailer

Use the full video as the trailer for people who aren't subscribed yet. Its first 45 seconds are the cold open (search bar, two red tiles, "they couldn't agree", the three teaser cards), which already works as a pitch for the channel, and setting it costs no extra upload. Once there are three or more videos, cut a separate 60-second trailer: the same cold open plus a 10-second closing card with the banner wordmark and "New documentary every [RHYTHM]".

## Playlists

- AI Investigations. Long documentaries that follow one AI story through the court filings and the data. The first video goes here.
- AI and Your Data. Short answers on what AI companies collect from you and how to switch it off. The five Shorts go here, starting with "3 settings you never checked".

## First video: upload checklist

| Item | Setting |
|---|---|
| File | `the-ai-data-heist.mp4` (11:10). Keep `-clean.mp4` as the no-caption master |
| Title at upload | A: "Is AI Training Theft? The Courts Can't Agree" (44 characters). It scored highest in SCORECARD.md (9), it has the phrase people search ("AI training"), and the cold open says "they couldn't agree" at 0:34, so the click gets paid off fast |
| Thumbnail at upload | `thumb-A-nobody-asked.jpg` |
| Test & compare, round 1 | Thumbnails A, B and C, with title A fixed. Let it run to a result (usually up to two weeks) |
| Test & compare, round 2 | Titles A, B ("She Found Her Medical Photos in an AI Dataset") and C ("Who Said AI Could Train on Your Photos?"), with the winning thumbnail. If Studio offers title-and-thumbnail pairs instead, use A+A, C+B and A+C |
| Description | Paste the "Description" section of PUBLISH.md, from "Is training AI on your posts..." down to the hashtags. Before you paste, replace "factcheck.md" with the public sources link (see Links). The first two lines already carry the keyword and the promise |
| Chapters | Already in that description (0:00, 1:40, 3:06, 5:57, 7:55, 9:42). They start at 0:00, there are more than three, and each is longer than 10 seconds, so YouTube will show them |
| Tags | AI training data, is AI training theft, AI copyright, fair use AI, ANI vs OpenAI, Delhi High Court OpenAI, Anthropic settlement, LAION-5B, Have I Been Trained, Books3, ChatGPT data controls, Meta AI training India, AI documentary, AI privacy India |
| Category | Science & Technology |
| Language | Video language English, title and description language English |
| Captions | Upload `the-ai-data-heist.en.srt` as English. Don't leave the auto-captions as the only track; the .srt has the correct names (Lapine, LAION, DPIIT) |
| Altered or synthetic content | Yes. The narration is an AI-generated voice that sounds real. YouTube asks for this disclosure when a voice or person could be mistaken for real |
| Audience | Not made for kids |
| Paid promotion | No. Nobody sponsored the video; the Epidemic Sound music is a paid licence |
| Licence and rights | Standard YouTube licence. Epidemic Sound channel is connected (PUBLISH.md says done), so Content ID shouldn't claim the music. If a claim appears anyway, clear it from the Epidemic dashboard |
| Comments | On. Pin: "Did you check your ChatGPT setting? Was 'Improve the model for everyone' on or off for you?" |
| End screen | The narration runs to 11:08 and the file ends at 11:10, so there's no quiet space for an end screen. Add about 15 seconds of black (or the closed door) to the end of the file, then put a Subscribe element and the "AI Investigations" playlist there. When the next video exists, swap the playlist for that video |
| Cards | Three, all in the second half: at 5:07 ("It agreed to pay $1.5 billion") to Short 2 "Cut off every spine"; at 8:06 (ANI sues OpenAI) to Short 3 "Round one went to OpenAI"; at 10:14 ("Three checks") to Short 5 "3 settings". Add each card once that Short is live |
| Premiere or publish | Publish. A Premiere on a channel with almost no subscribers opens to an empty waiting room. Premieres start making sense once a few hundred people will get the notification |
| When | After the 5 Dec 2026 ANI appeal hearing, once the script's "ANI has appealed. The case goes on." is re-checked (PUBLISH.md, "Before you hit publish"). Then a Saturday or Sunday at 6:00 PM IST. That's an hour or two before India's evening peak, 12:30 PM in London and 7:30 AM in New York, so the video has early views from India when the US and UK wake up to it |
| Shorts | One per day for the five days after the long video, each with the long video as its related video |

## Scores (Stage 2 packaging, pass = 8)

Scored by me, the maker, so treat these as a first pass for the separate QC agent. Thumbnails are scored with title A, the title they'll run with in round 1.

| Asset | P1 title | P2 thumbnail | P3 promise match | P4 alternatives | Evidence |
|---|---|---|---|---|---|
| Thumb A, NOBODY ASKED | 9 | 9 | 9 | 9 | Two words, one focal point (the red pair) that still reads at 168x94. It's the frame on screen from 0:10 to 0:14, and "Nobody asked her" is spoken at 1:26 |
| Thumb B, LEGAL? | 9 | 8 | 8 | 9 | One word, readable at 94 px tall. The phone grid adds colour noise, and "LEGAL?" is close in meaning to title A's "Theft?" (this was the script's own A pairing). The stamp hits a court order in the cold open; the posts themselves arrive in chapter 3 |
| Thumb C, $1.5 BILLION | 9 | 9 | 8 | 9 | The number reads at 168x94; "PIRATED" reads at 320. The figure is in the cold-open teaser at about 0:45 and paid off at 5:05 ("It agreed to pay $1.5 billion"), so it lands after the first 30 seconds |
| Spare, IT WAS ON | 8 | 8 | 7 | n/a | Fails P3: "It was on" is spoken at 7:52, and the card reads like a settings tutorial, which would pull in viewers expecting a 2-minute how-to. Replaced by the $1.5 BILLION version |
| Banner | 8 | 8 | 9 | n/a | P1 here means the name and tagline: "ThinkSafari" alone doesn't say AI, so the tagline "AI, explained simply. Every claim sourced." does that job. P2: the wordmark and tagline stay readable in the mobile crop shown 390 px wide (`checks/banner-crop-mobile-390w.png`); the byline gets small there. P3: the first video does show a source on screen for every claim. P4 doesn't apply because YouTube can't A/B test a banner |

What changed during scoring: thumbnail A's red tiles were too small at 168 px in the first render, so the tiles went from 112 px to 150 px with a stronger glow and the neighbouring tiles were darkened. Thumbnail C started as "IT WAS ON" and scored 7 on P3, so it was replaced. The banner's red tiles first sat half outside the mobile safe area and were moved in.

Banner safe-area check: all text, the monogram and the two red tiles sit inside the centre 1546x423 (`checks/banner-guides.png`: green is mobile, yellow is tablet at 1855 wide, blue is the desktop strip at 2560x423). The grid outside it is decoration for TV and desktop, and nothing there needs to be seen.

Profile pictures at 98 px (`checks/pfp-98px-check.png`): the SP monogram reads clearly. The portrait reads as a face, but it's dim and grainy because the source frame is dark. The monogram matches the Instagram quiet brand; the portrait is the more personal option.
