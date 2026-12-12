# KRÜG letter, issue one (December 2026)

**Status: DRAFT for Kris's edit, refreshed December 12.** It is not loaded into Beehiiv. Nothing was created, scheduled or sent there, and nobody was contacted. The send is Kris's alone.

Refs [#1278](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1278), step 3. KRÜG is the publication at `vancouver.beehiiv.com`. Its public archive showed "No posts found" on 2026-11-12, so this is the first issue it will ever send.

This repo is public, so the draft can be read before it goes out. Everything in it comes from public pages.

## Files

| File | What it is |
|---|---|
| `letter.md` | The letter, about 1,100 words with eighteen links, covering all seventeen posts from November 1 to December 10. Ready to paste into a new Beehiiv post once you've edited it |
| `subject-lines.md` | Four subject lines, each with a preview line, and the one I'd pick |
| `sources.md` | Every claim, the public page it comes from, and the date it was checked |

## Your calls (December 12 refresh)

The November 12 draft covered four posts. Thirteen more went up between November 16 and December 10, so the letter is rebuilt around the thread that runs through most of them: who gets a say over AI data centres and the province's AI file. Each section is written from the live post; every claim is in `sources.md`.

1. **Length.** About 1,100 words and eighteen links. If that's too much for issue one, cut "Making things" and "Teaching" down to a one-line list of links each. The data centre and AI file sections carry the letter.
2. **Subject line.** I'd still go with "Who gets a say". "Deal us in" is new in `subject-lines.md` if you want the newest post up top. If you change it, change the `# Who gets a say` title at the top of `letter.md` to match.
3. **"Room".** Your standing style rule says skip the "room" cliché, so the opening now says "the places where this work actually happens" and the sign-off is "See you on the 16th". One "room" stays, inside your own quoted line from What Changes After 300. Put either back if you like.
4. **The opening.** Unchanged from November: first letter, one a month from here, no mention of the old weekly promise (history in `sources.md`). "Once a month is a pace I can keep" is still my guess at your reason, so say it your way.
5. **The AI-assistance line** at the bottom says "Drafted with AI assistance". Your posts aren't consistent (see `sources.md`). Keep it, change it or cut it.
6. **The November 25 meetup** is still left out. If you want two lines on it, write them from your own memory of the night.

## Send window

Today's draft is for a send **on or before Wednesday, December 16**, while the meetup is still ahead. The roadmap's target was Thursday, December 17.

**If it goes out December 17 or later,** replace the "December 16" section with this, then change the sign-off to "See you in January,":

> ## After the meetup
>
> [Two or three lines from you on the December 16 meetup: who spoke, what stuck.]
>
> January dates go up on [kriskrug.co/events](https://kriskrug.co/events/) as they're confirmed.

Only list a January date once it's public. The Film Club and meetup holds on the BC + AI calendar aren't announced yet.

## In Beehiiv, before you send

- **Reply-to.** The letter's only ask is "hit reply", so make sure replies reach you.
- **Audience.** The send check's never-engaged exclusion doesn't fit issue one: KRÜG has never sent, so no subscriber has had a chance to engage yet. Pick the audience yourself.
- **Sender name and web title.**
- **Test send.** Send yourself a test and click all eighteen links.

## Checks run on 2026-12-12

- Post list: the public REST query in `sources.md` returned thirteen posts after November 9; every new section is written from those live posts.
- December 16 meetup: the Luma page loaded and still lists Wednesday, December 16, 6 to 10 PM at the H.R. MacMillan Space Centre.
- `make voice-check FILES='content/drafts/2026-12-krug-letter-01/letter.md'`: 0 violations. No em or en dashes.
- The full kk-voice checker (`voicecheck.py`) lives on Kris's Mac and wasn't run on this refresh. Run it after you edit.
- Links: not clicked from the cloud, which can't reach kriskrug.co. The thirteen new post URLs come straight from the REST response. Click all eighteen in the test send.

## Checks run on 2026-11-12

**Beehiiv send check.** The skill reads a Beehiiv post or pasted copy. There is no Beehiiv post, so I ran its checks by hand on these files.

| Check | Result | Notes |
|---|---|---|
| 1. Placeholders | PASS | All three subject lines and previews are real, and the letter has none of the placeholder tokens the check lists. |
| 2. Audience | NOT CHECKED | Nothing is in Beehiiv yet. See "Audience" above. |
| 3. Speaker embargo | PASS | The festival is over. People are named only as your own published posts and the public event pages already name them. No attendance numbers, no out-of-town framing, no member code. |
| 4. Voice | PASS | No em or en dashes, and nothing from the check's trope list: no antithesis turns, no negation fragments, none of the LLM vocabulary set and none of the filler words. |
| 5. Claims | PASS | Every claim is traced in `sources.md`. Nothing is asserted that a public page doesn't say. |
| 6. Links | PASS | 7 of 7 return HTTP 200 logged out, and every link has label text. The check's early-bird link rule was for the festival's early-bird emails and doesn't apply here. The two RSVP links match the ones on kriskrug.co/events and the BC + AI Film Club page. |
| 7. Send | NOT SENT | Copy: ready for your edit. Send: NO-GO until it's in Beehiiv and you've checked the audience, the reply-to and a test send. |

**Repo and voice checks:**

- `make voice-check FILES='content/drafts/2026-12-krug-letter-01/*.md'`: 4 files, 0 violations.
- `make voice-check` (default payload and theme scan): 185 files, 0 violations, 214 baseline-waived. Its default scan only covers `post.md`, `post.html`, `post-body.html` and `copy.md`, so this package needs the `FILES=` run above.
- `make docs-truth-check`: passed.
- The full kk-voice checker (`voicecheck.py`) on `letter.md` and `subject-lines.md`: 0 flags.

Run the same checks again after you edit.

## How it was made

An agent drafted it on 2026-11-12 from the four posts published on kriskrug.co between November 1 and 9, the public Events, Film Club and Luma pages, and the site's own newsletter wording. On 2026-12-12 an agent rebuilt it around all seventeen posts published from November 1 to December 10, using logged-out reads only. No subscriber data, no Beehiiv account data and no private sources.
