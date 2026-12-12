# KRÜG issue one: sources

Every claim in `letter.md` and `subject-lines.md`, with the public page it comes from. All checked on **2026-11-12** with logged-out reads. No private sources, no Beehiiv account data and no subscriber data were used.

**December 12 refresh.** The letter now covers all seventeen posts published from November 1 to December 10. The sections drafted on 2026-11-12 (Futureproof, social licence, QA, Canada Now) keep their November rows below. Everything new is in the [December 12 section](#december-12-refresh-new-posts-and-claims) at the end, checked with logged-out reads on 2026-12-12.

## The November posts

The public REST query `https://kriskrug.co/wp-json/wp/v2/posts?after=2026-10-25T00:00:00` returned four posts (`X-WP-Total: 4`):

| ID | Date | Post |
|---|---|---|
| 12934 | 2026-11-01 | [Futureproof: Year One](https://kriskrug.co/2026/11/01/futureproof-2026-year-one/) |
| 12949 | 2026-11-02 | [You Can't Rent a Social Licence](https://kriskrug.co/2026/11/02/you-cant-rent-a-social-licence/) |
| 12978 | 2026-11-08 | [Grimes Asked Where the Artists Are. They're in QA.](https://kriskrug.co/2026/11/08/who-in-the-room-can-hear-the-music/) |
| 12979 | 2026-11-09 | [Who gets a say in Canada's AI future?](https://kriskrug.co/2026/11/09/who-gets-a-say-canada-ai-future-canada-now/) (the Canada Now interview) |

Re-run the query before sending. A post published after November 12 is not in this letter. Two more November posts are already scheduled ([#1315](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1315)): I Made a Gorgeous Ghost (13003) on November 19 and Both Things Are True (13004) on November 24, both at 09:00 Vancouver time.

## Claims, line by line

| Letter section | Claim | Source | Checked |
|---|---|---|---|
| Opening | This is the first letter KRÜG has ever sent | [KRÜG archive](https://vancouver.beehiiv.com/archive) shows "No posts found" (total 0); roadmap evidence table says KRÜG "never sent an issue" ([ROADMAP-2026-11-12](https://github.com/WalksWithASwagger/kriskrug-wp/blob/main/docs/current-state/ROADMAP-2026-11-12.md)) | 2026-11-12 |
| Opening | "Somewhere along the way you got on this list" (no mention of the old weekly promise) | History: until 2026-10-25 every newsletter button on kriskrug.co, including "Get the weekly email", linked to `kriskrug.beehiiv.com`, which is the BC + AI Ecosystem publication, not KRÜG ([routing report](https://github.com/WalksWithASwagger/kriskrug-wp/blob/main/docs/current-state/reports/social-newsletter-release-2026-10-25.md), [#1142](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1142)). The weekly wording pointed at KRÜG only from October 25 until the monthly wording went live on November 12 ([#1300](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1300)). The [KRÜG landing page](https://vancouver.beehiiv.com/subscribe) makes no frequency promise. "Got on this list" rather than "signed up" also stays true if any subscribers were imported. | 2026-11-12 |
| Opening | One letter a month on AI, creativity and the rooms where it happens; "I'll earn every open" | [Homepage](https://kriskrug.co/) newsletter band: "Give me your email. I'll earn every open." and "Once a month on AI, creativity, and the rooms where this work actually happens." "A pace I can keep" is the drafter's guess at the reason, not a sourced claim (README, call 1). | 2026-11-12 |
| Opening | Every November post came back to who gets a say | Editorial read of the four posts above; post 12979's title is "Who gets a say in Canada's AI future?" | 2026-11-12 |
| Futureproof | Ran October 28 to 30 at the H.R. MacMillan Space Centre | [Futureproof: Year One](https://kriskrug.co/2026/11/01/futureproof-2026-year-one/) | 2026-11-12 |
| Futureproof | About 10:30 on opening night, voice note outside the Sylvia Hotel, "trying to get some of it down while it was fresh"; "A bunch of people trusted me."; "still sitting with" it | Year One post | 2026-11-12 |
| Futureproof | A thank-you and notes for year two | Year One post: closing thanks and the section "What I'm taking into year two" | 2026-11-12 |
| Futureproof | Amber Case brought us back to our bodies | Year One post, section "Amber brought us back to our bodies" | 2026-11-12 |
| Futureproof | Jacob Ortiz put his project's misses on the screen | Year One post: five of fifteen questions that should have been refused got a cited answer to a different question, shown on his slides | 2026-11-12 |
| Futureproof | Brewster Kahle said "Nope" to another talk and proposed a small stipend to bring people to Vancouver for research | Year One post, section "Brewster changed the question" (the proposal is still to be worked out; the letter says "proposed") | 2026-11-12 |
| Futureproof | Michelle Diamond's photographs do a lot of the remembering | Year One post, section "The people holding the room", and the photo credits | 2026-11-12 |
| Social licence | Three days after Futureproof closed (October 30), on November 2, students brought pots and pans to UBC's AMS Nest to protest an AI summit in their own student building | [You Can't Rent a Social Licence](https://kriskrug.co/2026/11/02/you-cant-rent-a-social-licence/); the Grimes post also describes it as "protesting an AI summit in their own building" | 2026-11-12 |
| Social licence | Kris photographed it | Photo credits in the post: "Photograph: Kris Krüg" | 2026-11-12 |
| Social licence | Social licence is the public trust that lets this work take root; a rollout can burn trust | Social licence post | 2026-11-12 |
| Social licence | The last section is about Kris's own rooms; the proof of welcoming skepticism is what changes after hearing it | Social licence post, section "The standard applies to my rooms too" | 2026-11-12 |
| QA | Grimes, on Andrew Callaghan's Channel 5, asked why there aren't more artists in tech; "Check QA" | [Grimes Asked Where the Artists Are](https://kriskrug.co/2026/11/08/who-in-the-room-can-hear-the-music/) (interview posted November 6) | 2026-11-12 |
| QA | Suzy Easton played bass in Minto and Seafoam, recorded with Steve Albini, built guitar pedals out of toasters, and has 12+ years in QA automation, IT operations and support engineering | Grimes post, section "Check QA" | 2026-11-12 |
| QA | Day two of Futureproof (October 29), her solo electronic debut on an AI instrument she's building | Grimes post and its excerpt; [Suzy's Futureproof speaker page](https://www.futureproof.website/speakers/suzy-easton/) | 2026-11-12 |
| QA | Musicians told to pick a side can find her and the AI + Music crew at BC + AI; "Bring a toaster." | Grimes post, section "Bring a toaster" | 2026-11-12 |
| Canada Now | Ashley Smith and Kris go back to the Northern Voice days; this was their first real sit-down | [Who gets a say in Canada's AI future?](https://kriskrug.co/2026/11/09/who-gets-a-say-canada-ai-future-canada-now/) | 2026-11-12 |
| Canada Now | Two people from Surrey wanted to bring friends, and told Kris the cost and the travel time; their idea became the first regional chapter; Fraser Valley AI carries it now | Canada Now post; [Fraser Valley AI](https://bc-ai.ca/communities/fraser-valley-ai) | 2026-11-12 |
| Canada Now | About 1,800 of Kris's photographs found in one dataset; the people in the frames were never asked | Canada Now post, section "A photograph can carry more than one permission" | 2026-11-12 |
| Canada Now | The episode link | [YouTube 2vC-zpjQM3E](https://www.youtube.com/watch?v=2vC-zpjQM3E): the oEmbed title starts "Who Gets a Say in Canada's AI Future?" and names Kris Krüg and Canada Now; season 2, episode 23, released October 27, 2026, per the post | 2026-11-12 |
| December | Thursday, December 10: BC + AI Film Club, Multimodal Media Lab, 375 Water St, Gastown, doors 6:30 PM; Kevin Friel hosts; the last Film Club of the year; Mayumi Rollings has run it alongside Kevin since it started in January; bring a work in progress or a problem you're stuck on | [Luma: finalframe](https://luma.com/finalframe); [BC + AI Film Club page](https://bc-ai.ca/communities/film-club) lists "Thu, Dec 10 ... 6:30 p.m. · 375 Water St" | 2026-11-12 |
| December | Wednesday, December 16: Vancouver AI at the H.R. MacMillan Space Centre, doors 6:00, program 7:00; Kris hosts; "Come late. Leave early. Nobody keeps score." | [Luma: dec-vanai](https://luma.com/dec-vanai); [kriskrug.co/events](https://kriskrug.co/events/) lists "Vancouver AI Community Meetup: December 2026 · Host & MC" | 2026-11-12 |
| One question | Think of one AI decision around you; an assignment, a contract, something at work that used to be a conversation; who makes it and who lives with it | Canada Now post, section "The question Ashley left me with" | 2026-11-12 |
| Sign-off | "See you in the room" | Kris's own sign-off on the [December meetup page](https://luma.com/dec-vanai) | 2026-11-12 |
| Footer | AI-assistance line ("Drafted with AI assistance ...") | The posts differ. Futureproof: Year One and the Grimes post end with "Written with AI assistance ..."; the Canada Now post ends with "Drafted with AI assistance ..."; You Can't Rent a Social Licence has no disclosure line. Kris decides the wording, or whether to keep it. | 2026-11-12 |

Weekdays checked with Python: December 10, 2026 is a Thursday; December 16, 2026 is a Wednesday. Luma's stored start times (01:30 and 01:00 UTC) convert to 6:30 PM and 6:00 PM in America/Vancouver, matching the doors times in the descriptions.

## Links in the letter

All seven returned HTTP 200 on 2026-11-12, logged out:

1. `https://kriskrug.co/2026/11/01/futureproof-2026-year-one/`
2. `https://kriskrug.co/2026/11/02/you-cant-rent-a-social-licence/`
3. `https://kriskrug.co/2026/11/08/who-in-the-room-can-hear-the-music/`
4. `https://kriskrug.co/2026/11/09/who-gets-a-say-canada-ai-future-canada-now/`
5. `https://www.youtube.com/watch?v=2vC-zpjQM3E`
6. `https://luma.com/finalframe` (the RSVP link on the BC + AI Film Club page)
7. `https://luma.com/dec-vanai` (the RSVP link on kriskrug.co/events)

## Checked and left out

- **November 25 Vancouver AI meetup** ([Luma: nov-vanai](https://luma.com/nov-vanai)): billed as Zoë Zaslow on where human judgement has to sit, Ashley Smith with "Would AI Find You?", and composer Carl Faia with Shelley's Dream from his Artificial Muse residency at SFU's Metacreation Lab. Wednesday, November 25, 6 to 10 PM, H.R. MacMillan Space Centre. A December send lands after it, and nobody knows yet what happened in the room, so it stays out.
- **November 23 AMPA guest lecture** and **November 5 Prompt Victoria talk** (both on [kriskrug.co/events](https://kriskrug.co/events/)): past by any December send, and no post to point to.
- **Ticket prices**: Film Club lists CA$20, free for verified BC + AI members; the December meetup is ticketed with no price in its description. Left to the RSVP pages.

## December 12 refresh: new posts and claims

The public REST query `https://kriskrug.co/wp-json/wp/v2/posts?after=2026-11-09T23:59:59&order=asc`, read logged out on 2026-12-12, returned thirteen posts. With the four November posts above, that makes seventeen since Futureproof closed on October 30 ("seventeen posts" in the letter). Scheduled posts aren't visible logged out.

| ID | Date | Post | Letter section |
|---|---|---|---|
| 13018 | 2026-11-16 | [Swim Upstream: How AI Animation Actually Gets Made](https://kriskrug.co/2026/11/16/how-ai-animation-actually-gets-made/) | Making things |
| 13026 | 2026-11-17 | [What Changes After 300](https://kriskrug.co/2026/11/17/bc-ai-year-one/) | Futureproof, then 300 |
| 13028 | 2026-11-18 | [Let's build something we'd be proud to live beside.](https://kriskrug.co/2026/11/18/vancouver-ai-data-centres-public-benefit/) (City Hall, Motion 10) | Deal us in |
| 13003 | 2026-11-19 | [I Made a Gorgeous Ghost](https://kriskrug.co/2026/11/19/gorgeous-ghost/) | Making things |
| 13032 | 2026-11-20 | [What We Teach in the Responsible AI Professional Program](https://kriskrug.co/2026/11/20/what-we-teach-in-the-responsible-ai-professional-program/) | Teaching |
| 13066 | 2026-11-23 | [Magazines Are Kind of Lucky](https://kriskrug.co/2026/11/23/ai-for-magazines-without-losing-the-plot/) | Teaching |
| 13004 | 2026-11-24 | [Both Things Are True](https://kriskrug.co/2026/11/24/both-things-are-true/) | Teaching |
| 13084 | 2026-11-24 | [BC Deleted Its AI Minister. I'll Take the Job.](https://kriskrug.co/2026/11/24/bc-deleted-its-ai-minister/) | The AI file has an owner |
| 13099 | 2026-11-25 | [The AI File Has an Owner. Now It Needs a Date.](https://kriskrug.co/2026/11/25/bc-mandate-letters-ai-strategy/) | The AI file has an owner |
| 13103 | 2026-11-26 | [The Data Centre Has a Street Address](https://kriskrug.co/2026/11/26/the-data-centre-has-a-street-address/) | Deal us in |
| 13109 | 2026-11-30 | [Data Centre Protest Signs & Art](https://kriskrug.co/2026/11/30/data-centre-protest-gallery/) | Deal us in |
| 12081 | 2026-12-03 | [The Cotton Underwear Problem](https://kriskrug.co/2026/12/03/cotton-underwear-paradox/) (rewritten December 8) | Deal us in |
| 13753 | 2026-12-10 | [Deal Us In](https://kriskrug.co/2026/12/10/a-library-card-for-the-data-centre/) | Deal us in |

| Letter section | Claim | Source |
|---|---|---|
| Opening | "the places where this work actually happens" | Paraphrase of the homepage's "the rooms where this work actually happens", reworded to keep "room" out of the opening. Restore the homepage wording if you prefer it. |
| Deal us in | November 18 at City Council for Councillor Lucy Maloney's Motion 10; asked the City to count compute itself as a public benefit; GPU hours for students, researchers, nonprofits, founders and Indigenous-led projects; a library model | Deal Us In, paragraph 3; City Hall post excerpt (Motion 10: assessing AI data centres, protecting neighbours, studying public access to compute) |
| Deal us in | SFU's Bridging the Political Divide dialogue; "I never really got angry this fall. I got snide."; permit, rezoning, grid connection; stand in front of it; register to speak at council; the fight is about agency | The Data Centre Has a Street Address: opening, section "I never got angry. I got snide.", section "The data centre has a street address", and its excerpt ("why the data centre fight is really about agency") |
| Deal us in | Signs, banners, chalk from six demonstrations in Vancouver and Montréal | Gallery excerpt: "Cardboard placards, protest banners, sidewalk chalk and digital posters from six 2026 demonstrations in Vancouver and Montréal" |
| Deal us in | The gotcha says I have to pick one; I won't | Cotton Underwear Problem excerpt |
| Deal us in | December 10; starting number 20% of the compute; community compute centre in the building, open like a library; two proposals at 150 West Georgia and 111 East 5th; "Whoever goes first gets the story." | Deal Us In excerpt and section "Build the data centre, or build inside it" (the compute centre plan is the Foundation's, credited in the post; the letter doesn't claim it as Kris's) |
| AI file | Minister of State for AI for sixteen months; new cabinet has none; applied November 24 (a Tuesday) | BC Deleted Its AI Minister, opening |
| AI file | Mandate letters dropped a couple of hours later; Bruce Banman, Minister of Citizens' Services, got the AI strategy; AI shows up in one of 24 letters; no deadline; safeguards the platform promised fell out; next ninety days | The AI minister post's November 25 update; The AI File Has an Owner, its excerpt and sections "No date", "The safeguards fell out", "What I'd do in the next ninety days" |
| Futureproof, then 300 | First birthday as a nonprofit; past 300 members; "I knew how to get people into a room. I had to learn how to get out of their way once they were there." | What Changes After 300, opening paragraphs (Kris's own line, quoted) |
| Futureproof, then 300 | Surrey: what it cost to reach Vancouver; first regional chapter; Fraser Valley AI | Canada Now rows above; What Changes After 300, section "The best thing Surrey did was tell me what my room cost" |
| Making things | 69.42 seconds; glam space opera; BC + AI Film Club Prompt Challenge; one locked song and a pile of AI footage; lightning bolt on dead television sets kept; expensive-looking shots thrown out | I Made a Gorgeous Ghost, excerpt and opening |
| Making things | Helsinki filmmaker; "He wanted the mess. I've been waiting two years for somebody to want the mess."; context, taste and a long fussy toolchain; seven people to call | Swim Upstream, excerpt and opening |
| Teaching | Four minutes into the LaSalle keynote; the theft, the power, and why I hold both | Both Things Are True excerpt |
| Teaching | Sarah Downey, Martin Lopatka and Kris teach BC + AI's Responsible AI Professional program; bring an AI decision from your own workplace; four sessions; certificate | Responsible AI program post, opening and excerpt |
| Teaching | An hour with Canada's magazine publishers; you kept everything you ever published; open the archive first; keep the judgment | Magazines Are Kind of Lucky excerpt |
| December 16 | Wednesday, December 16, H.R. MacMillan Space Centre, 6 to 10 PM, Kris hosts, ticketed | [Luma: dec-vanai](https://luma.com/dec-vanai), read 2026-12-12 (98 going). Doors at 6 and program at 7 come from the November 12 read of the same page. |
| Sign-off | "See you on the 16th" | Replaces "See you in the room" to keep "room" out of the close. Kris's own Luma sign-off is still there if he prefers it. |

### Links in the refreshed letter

Eighteen links. The thirteen post URLs above came straight from the REST response on 2026-12-12. The November post links, the Canada Now video and the Luma page are unchanged from the November 12 list, and the Luma page loaded on 2026-12-12. Film Club (`luma.com/finalframe`) is out, since December 10 has passed. Click every link in the Beehiiv test send.
