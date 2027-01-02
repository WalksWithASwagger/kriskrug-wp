# Release sheet, January 2027

This sheet covers the kriskrug.co changes awaiting a live check as of December 26, 2026. It also flags a later change to the same portrait post. It is for one person working through the steps with KK.

**A merge is not a yes.** [AGENTS.md](../../AGENTS.md#merge-lanes) says a merge never authorizes a deploy. Each step below needs its own yes from KK on the day, written on its line. This sheet approves nothing.

The original baseline is commit `cf6ccfa`, after the December 26 history change. Start with [Check first](#check-first) on a current checkout. Then read [Where the sources disagree](#where-the-sources-disagree).

## Check first

Nothing here writes to the site.

```bash
git fetch origin main
git log --oneline cf6ccfa..origin/main -- theme/kk-aurora content/source-packs content/drafts/2026-12-15-paint-wool-in-jspaint fixes/issue-1437-policy-records.json fixes/issue-1438-portrait-exercise.json fixes/issue-1438-portrait-discovery.json
make doctor
make check-live-parity
make varlock-run CMD='make payload-parity'
```

Expect `659c34ea` ([#1464](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1464)) on the second line. Read each commit it lists before using this sheet. For `make payload-parity`, check the summary and the rows for `about`, `podcast_epk` and `speaking`. Both `DRIFT` and `ERROR` can make the command fail. Compare the fingerprints below on `DRIFT`. Stop on `ERROR`, a missing row or an incomplete run.

A fingerprint is the first 12 characters of a SHA-256. The page tools print the one for the live page after `live_sha256=`.

| Change | Still waiting | Already live, so skip the step |
| --- | --- | --- |
| About | The `about` row shows `live_sha256=e3cdb810b91a` | The page has a "Professional bio & CV" heading |
| Media kit | The `podcast_epk` row shows `live_sha256=446bd74a4331` | The `podcast_epk` row says `match` |
| Speaking | The `speaking` row shows `live_sha256=8973cd46cfea` | The `speaking` row says `match` |
| Publications | The page counts fewer than 88 dated entries | It counts 88, and the step 4 comparison is empty |
| Theme | `make check-live-parity` reports live 1.7.7 against 1.7.9 in the repo. The [theme ledger](../../theme/kk-aurora/CHANGELOG.md) marks 1.7.8 and 1.7.9 as pending. | It passes at 1.7.9 |
| Home template | "Book a keynote" on Home opens Speaking | It opens "Book a talk or workshop" on Contact |
| Footer row (disagreement 3 below) | The Home footer has no "We support community compute" | The row is there. Note it, because step 7 needs to know. |
| AI minister post | It still says "It just doesn't have a deadline." | It starts with "What changed since this piece" |
| Data centre post | It still says "study options for securing public benefit" | It has a paragraph starting "What changed since this piece" |
| Exercise post | No public result for `paint-wool-in-jspaint`. Check all statuses in step 11. | The intended exercise is public at its verified canonical URL. Stop on any other match. |
| Portrait post | It has no "Try the hat" paragraph | The paragraph is there |

### Check again first

These were true when the pull requests were written and may have changed.

- [ ] **About** still matches the fingerprint `e3cdb810b91a`, read on December 24 ([#1455](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1455)).
- [ ] **The provincial record** behind [#1437](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1437): [page 3 of the November 24 mandate letter](https://www2.gov.bc.ca/assets/gov/government/ministries-organizations/premier-cabinet-mlas/minister-letter/mandate_letter_bruce_banman.pdf#page=3) still opens, still gives no date for the AI strategy, and no newer decision replaces it.
- [ ] **The City record** behind #1437: [clause F of the motion](https://council.vancouver.ca/20261118/documents/cfsc20261118min.pdf#page=23) and [section C of the December 9 budget memo](https://vancouver.ca/files/cov/2026-12-09-fsc-memo-to-council-2027-proposed-budget-memo-1-status-of-2026.pdf#page=6) still open, and staff have not reported to Council yet.
- [ ] **The slug `paint-wool-in-jspaint`** is still free, in both posts and pages and in every status, drafts and trash included.
- [ ] **Contact** still has the "Book a talk or workshop" choice, and `https://kriskrug.co/contact/#talk-workshop-inquiry` opens it. Steps 3 and 8 both send people there.
- [ ] **The other changed pages.** #1460 found four mapped pages that differed from their files, two of them with live edits. It does not name them. Stop on any page in this sheet whose fingerprint is not listed.
- [ ] **The private baseline numbers** for [#1436](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1436) are saved outside this repo. The comparison needs them from before release day.

## Where the sources disagree

Settle these before the first live step.

1. **Speaking may already be live.** [#1460](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1460) says a December 25 update to Speaking undid itself, and that a corrected tool was then used "for one approved write, the Speaking page". A December 26 note on [#1410](https://github.com/WalksWithASwagger/kriskrug-wp/issues/1410) says the live page still needs KK's go. The `speaking` row in [Check first](#check-first) settles it.
2. **Speaking carries two changes.** The file holds the eight booking links from [#1448](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1448) and the three recent talks from [#1453](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1453). They go out together.
3. **The theme also carries a footer change.** Pull requests [#1431](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1431), [#1432](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1432) and [#1433](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1433) added a "We support community compute" row to both footers after 1.7.7. The [theme ledger](../../theme/kk-aurora/CHANGELOG.md) does not mention it. #1431 says KK approved a footer-only release, and the repo has no record that it happened. If the row is not live yet, step 7 puts it live.
4. **Publications carries more than two pull requests.** The file also holds clippings from #1356, #1395, #1401, #1409, #1418, #1429 and #1434. The repo has no record of any of them going live. Step 4 releases whatever is still missing.
5. **Do not count on a revision.** The [December receipt](reports/site-audit-aurora-176-2026-12-05.md) found no usable revisions for the affected content. Follow the [rollback playbook](ROLLBACK_PLAYBOOK.md). Save and verify a private copy of the stored content before changing it. A live restore needs KK's approval.
6. **The exercise dry run is offline.** Check the slug by hand as described in step 11. The command checks WordPress only on `--execute`, which can create media, terms and a draft.
7. **The two policy updates say "checked December 15, 2026".** The [roadmap](ROADMAP-2026-11-12.md#editorial-order-one-source-package-at-a-time) puts the recheck in the week of January 4. KK decides whether the printed date should change. That would need a small pull request first.
8. **Two proposals touch post 12870.** The [exercise](../../fixes/issue-1438-portrait-exercise.json) and the [portrait edits from #1464](../../fixes/issue-1438-portrait-discovery.json) both start at `modified_gmt` `2026-09-27T18:09:24`. Whichever goes live first changes that timestamp. Stop before the second, compare a fresh editor export with the approved changes and refresh the remaining proposal for review. Never apply either file as a whole post. The separate portrait edits, including Autolume post 7631, need their own approval outside this sheet.

## The steps

| Step | Live change | When | Can it be skipped? |
| --- | --- | --- | --- |
| 1 | Upload two PDFs | Sitting one | Only if 2, 5 and 6 are skipped too |
| 2 | Put the PDF addresses in the repo (not a live change) | Sitting one | Only if 5 and 6 are skipped too |
| 3 | Speaking page | Sitting one | Yes |
| 4 | Publications page | Sitting one | Yes |
| 5 | About page | Sitting one | Only if 6 is skipped too |
| 6 | Media kit page | Sitting one | Yes |
| 7 | Theme 1.7.9 | Sitting one | Only together with 8 |
| 8 | Saved Front Page template | Sitting one, straight after 7 | Only together with 7 |
| 9 | Update on the AI minister post | Week of January 4, after the recheck | Yes |
| 10 | Update on the data centre post | Week of January 4, after the recheck | Yes |
| 11 | New MS Paint exercise post | **Week of January 25, not the first sitting** | If already public, verify its identity and canonical URL before 12 |
| 12 | Link to the exercise from the portrait post | After 11 is verified public and the portrait is rechecked | Yes |

Steps 3 and 4 can run while the checks for step 2 finish. The page changes come before the theme so that the before and after pictures show only the theme and Home. `AGENTS.md` keeps content and theme work in separate sessions, so an agent starts steps 7 and 8 in a fresh one. It can be the same day.

## Rules for every step

- Run the commands from a clean, up-to-date checkout of `main` in the existing Mac workspace. Commands that need the WordPress sign-in are wrapped in `make varlock-run`.
- The live fingerprints come from the pull requests. The `payload_sha256`, `after_sha256` and PDF values were worked out from the files at `cf6ccfa`, so they change if those files change.
- **The page tools do not stop when the live page has changed.** They print the difference and carry on. A person has to compare the fingerprint before adding `--execute` or `--apply`.
- Keep every saved copy private. This repository is public, and Git does not ignore the JSON copies under `backup/`. Do not commit them.
- If a write fails or times out, read the page before trying again. WordPress may have saved it.
- Do not press Ctrl-C while a write is running. The tool may stop before it can put the old page back.
- "Signed out" means a private window. Look at the plain address and again with `?check=1` on the end. The plain address can show an older copy for a while.
- Clearing a cache is a live action and needs its own yes.

## Sitting one

### 1. Upload the two PDFs

From [#1455](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1455) and [#1411](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1411).

- **What a visitor will notice:** nothing yet. The files are public to anyone with the address as soon as they are uploaded.
- **Do this:** read both files in [`content/professional-profile/`](../../content/professional-profile/) once more. Then upload them in WordPress under Media, Add New. No command in this repo uploads them.
- **Save first:** nothing on the site is replaced.
- **Compare first:** run `shasum -a 256 content/professional-profile/*.pdf`. The bio starts `d53d225219de`. The CV starts `f2edea53cced`.
- **Stop if:** anything in either file is out of date, or the returned address does not end in the exact file name. An added number means a file with that name is already there.
- **Check signed out:** open both addresses, download both files and compare the fingerprints again.
- **Undo:** there is no undo. Deleting media on this site is permanent, so #1455 leaves the files in the library.

KK's yes: ______________________  Date and time: ______________________

### 2. Put the two PDF addresses in the About file

This changes the repo, not the site. The page tool refuses to run for About until it is done.

- **What a visitor will notice:** nothing.
- **Do this:** on a new branch, edit `content/source-packs/content-architecture-2026/wp-payloads/about.html`. Replace each whole `PENDING-UPLOAD:` link with the address from step 1. Run `python3 -m unittest scripts.tests.test_content_architecture_payloads`. Open a small pull request, wait for the checks, merge it and update the checkout.
- **Save first:** nothing.
- **Compare first:** the bio address goes with "Download bio (PDF)". The CV address goes with "Download executive CV (PDF)".
- **Stop if:** the test fails, or the pull request changes anything besides those two links.
- **Check signed out:** not needed.
- **Undo:** revert the pull request.

KK's yes: ______________________  Date and time: ______________________

### 3. Speaking page, 1887

From [#1448](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1448) and [#1453](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1453). **This step can be skipped.**

- **What a visitor will notice:** eight booking links open the talk and workshop choice on Contact directly. Three recent talks appear beside the November 5 one: November 23, November 25 and December 16.
- **Do this:** run the first line and compare. Run the second only after KK's yes.

  ```bash
  make varlock-run CMD='python3 scripts/content_architecture_deploy.py --page speaking'
  make varlock-run CMD='python3 scripts/content_architecture_deploy.py --page speaking --execute'
  ```

- **Save first:** `--execute` saves the old page before it writes and prints the folder as `snapshot_dir=`. Write the folder here: ______________________
- **Compare first:** the first line should print `live_sha256=8973cd46cfea` and `payload_sha256=5415d8a3b5ca`. If it says `match`, the page is already live and this step is done. `live_sha256=4872a9180ac4` means only the booking links are live, which is safe to continue from.
- **Stop if:** any other live fingerprint appears.
- **Check signed out:** try the eight links with mouse and keyboard. The general contact link should still show all four choices. The booking email, the one-page brief, the LaSalle video and the six talks should still be there. Do not send an email.
- **Undo:** if the tool's own check fails, it puts the old page back by itself. To undo later, run the line below. It writes straight away, with no dry run.

  ```bash
  make varlock-run CMD='python3 scripts/content_architecture_deploy.py --restore --snapshot-dir <saved folder> --page speaking'
  ```

KK's yes: ______________________  Date and time: ______________________

### 4. Publications page, 1895

From [#1452](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1452) and [#1454](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1454). **This step can be skipped.**

- **What a visitor will notice:** new clippings, including the board announcement and the Earth Island Journal photo credit. The page will count 88 dated entries. The Vietnamese name in the December 16 Zappos entry shows all its letters.
- **Do this:** run the first line and read the whole comparison. Run the second only after KK's yes. Do not add `--upload-media`, because nothing needs uploading.

  ```bash
  make varlock-run CMD='python3 scripts/deploy_publications_tearsheet.py --dry-run'
  make varlock-run CMD='python3 scripts/deploy_publications_tearsheet.py --apply'
  ```

- **Save first:** both runs save the current page under `backup/publications-tearsheet/`. The one to keep is the `before-tearsheet` JSON file from `--apply`. Write its name here: ______________________
- **Compare first:** the pull requests give no fingerprint for the live page. **Unknown, find out first.** Copy the `before_sha256` from the dry run here: ______________________ The `after_sha256` should start `c75f7c9fcf5a`. The last recorded match was in [#1356](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1356), merged December 1. If nothing has gone live since, the comparison removes five lines only: the Rolling Stone, Granville Magazine and Eco Fashion Week credits, which come back without a dash, and the two entry counts.
- **Stop if:** the comparison removes anything you cannot match to a pull request.
- **Check signed out:** the newest entries are at the top, their links open, the images still load, and the phone layout does not scroll sideways.
- **Undo:** this tool does not put the page back by itself. Run the line below without `--apply` to see the change, then with it to write.

  ```bash
  make varlock-run CMD='python3 scripts/deploy_publications_tearsheet.py --restore <saved JSON file> --apply'
  ```

KK's yes: ______________________  Date and time: ______________________

### 5. About page, 1208

From [#1455](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1455), [#1451](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1451) and [#1411](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1411). Steps 1 and 2 come first.

- **What a visitor will notice:** a "Professional bio & CV" section below the introduction, with two download buttons. Under Keynotes & workshops, one link opens the LaSalle talk at 4:05 and another opens Both Things Are True.
- **Do this:** run the first line and compare. Run the second only after KK's yes. Never paste the file into WordPress by hand and never use an older copy. An older copy would delete the Portraits section.

  ```bash
  make varlock-run CMD='python3 scripts/content_architecture_deploy.py --page about'
  make varlock-run CMD='python3 scripts/content_architecture_deploy.py --page about --execute'
  ```

- **Save first:** `--execute` saves the old page and prints the folder. Write it here: ______________________
- **Compare first:** `live_sha256=e3cdb810b91a`.
- **Stop if:** the fingerprint differs. Bring the live edit into the file first, in a pull request. Also stop if the tool refuses because of a PDF link.
- **Check signed out:** both downloads open. `https://kriskrug.co/about/#professional-bio-cv` lands on the new section. The section appears once. All five Portraits photos are there. The two buttons do not touch on a phone.
- **Undo:** if step 6 is live, undo step 6 first. Then run the restore line from step 3 with this step's folder and `--page about`.

KK's yes: ______________________  Date and time: ______________________

### 6. Media kit page, 3609

From [#1455](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1455). About comes first, because this link lands on the new section. **This step can be skipped.**

- **What a visitor will notice:** one sentence in the "Short bio" card that links to the bio and CV.
- **Do this:** run the first line and compare. Run the second only after KK's yes.

  ```bash
  make varlock-run CMD='python3 scripts/content_architecture_deploy.py --page podcast_epk'
  make varlock-run CMD='python3 scripts/content_architecture_deploy.py --page podcast_epk --execute'
  ```

- **Save first:** `--execute` saves the old page and prints the folder. Write it here: ______________________
- **Compare first:** `live_sha256=446bd74a4331` and `payload_sha256=0e041e1a2477`. The dry run should report one added line.
- **Stop if:** the fingerprint differs, or step 5 is not live.
- **Check signed out:** the link on `https://kriskrug.co/podcast-guesting-page-epk/` lands on the new section on About.
- **Undo:** run the restore line from step 3 with this step's folder and `--page podcast_epk`.

KK's yes: ______________________  Date and time: ______________________

### 7. Theme 1.7.9

From [#1435](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1435) (1.7.8) and [#1450](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1450) (1.7.9). Version 1.7.9 includes 1.7.8, so there is one theme release. Steps 7 and 8 go together or not at all. Follow the [theme release checklist](AURORA-RELEASE-CHECKLIST.md). KK names one of its two channels.

- **What a visitor will notice:** on phones and small tablets, one Menu button opens all seven links. If the footer row was not live, both footers gain it. The Home page's own text does not change until step 8.
- **Do this:** freeze the before pictures, and write the run id here: ______________________

  ```bash
  make visual-preflight
  make visual-baseline EXPECT_THEME=1.7.7
  ```

  The run writes a manifest file. Take any personal folder path out of it before committing it.

  Build the packages. Use `5a5f9b8` as the rollback version if the footer row was already live, or `2c04343` if it was not. Both are 1.7.7.

  ```bash
  make aurora-package LABEL=aurora-179 ROLLBACK_REF=<5a5f9b8 or 2c04343> COPY_PATH=1 OPEN_ADMIN=1
  ```

  After KK's yes, use the channel KK named. For the zip, go to Appearance, Themes, Add New, Upload, and choose to replace the current theme. For SFTP, run:

  ```bash
  python3 scripts/deploy_theme_sftp.py probe
  python3 scripts/deploy_theme_sftp.py deploy
  ```

  `probe` only looks. Its output lists server folders, so do not paste it on GitHub.

- **Save first:** the rollback zip that the package command names, and the saved Front Page template from step 8. The SFTP command also keeps the old theme beside the new one and prints its name.
- **Compare first:** the live version is 1.7.7. `git status --short -- theme/kk-aurora` prints nothing. `git log -1 --format=%h -- theme/kk-aurora` prints `cb84766`. The SFTP command uploads whatever is in the checkout.
- **Stop if:** any of those differ, the package command does not report 1.7.9 and a 1.7.7 rollback, or step 8 cannot follow straight away.
- **Check signed out:** `make check-live-parity` passes at 1.7.9. Then do step 8 before checking anything else.
- **Undo:** undo step 8 at the same time. Upload the rollback zip the same way. After an SFTP release, the two theme folders can swap names back instead. The script has no command for that. **Unknown, find out first:** who makes that swap and how.

KK's yes: ______________________  Date and time: ______________________

### 8. Saved Front Page template

From [#1435](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1435) and [#1450](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1450). WordPress keeps its own saved copy of the Home template (`kk-aurora//front-page`, number 12661), and that copy wins over the theme file.

- **What a visitor will notice:** both "Book a keynote" links on Home open the talk and workshop choice on Contact. The LaSalle feature starts at 4:05, and the line above it links to Both Things Are True.
- **Do this:** change only these five places in the saved copy. Do not replace the whole template with the theme file.

  | Find, exactly once unless noted | Change to |
  | --- | --- |
  | `href="/speaking/">Book a keynote</a>` | `href="/contact/#talk-workshop-inquiry">Book a keynote</a>` |
  | `href="/speaking/">Book a keynote &#8594;</a>` | `href="/contact/#talk-workshop-inquiry">Book a keynote &#8594;</a>` |
  | `Linked talks, not logo wallpaper. Pick a stage, watch or read what happened.` | `Who gets to say yes when someone trains AI on a photographer’s work? <a href="https://kriskrug.co/2026/11/24/both-things-are-true/">Read Both Things Are True</a>.` |
  | `href="https://www.youtube.com/watch?v=-c7mgY2aSgM"` | `href="https://www.youtube.com/watch?v=-c7mgY2aSgM&amp;t=245s"` |
  | `<span class="aurora-stage-kind">Watch</span>` (it appears five times; change only the one under "Both Hands Full") | `<span class="aurora-stage-kind">Watch from 4:05 · Consent and AI training</span>` |

  No command in this repo makes this change. The [1.7.3 receipt](reports/aurora-173-monthly-letter-release-2026-11-12.md) describes a guarded write that was used in November, but the script is not here. **Unknown, find out first:** which tool will write it. The WordPress screen is Appearance, Editor, Templates, Front Page, in the code view. The pull requests do not name it.
- **Save first:** the complete saved template, copied to a private file before step 7.
- **Compare first:** the pull requests give no fingerprint for it. **Unknown, find out first.** Use the text instead: each phrase in the left column is there as many times as noted, and the template is still the active one for Home.
- **Stop if:** any phrase is missing or appears more often than noted.
- **Check signed out:** on phone and desktop, try both booking links, the 4:05 link, the essay link and "All speaking", which still opens Speaking. Open the phone menu and move through its seven links with the keyboard. No label should show a `?` where an arrow belongs. Then compare the pictures:

  ```bash
  make visual-diff BASE=<run id from step 7>
  make visual-diff-report
  ```

  Differences are expected on Home, and in the footers if the row is new. Explain every warning. Any other failure stops the release.
- **After it:** the theme's header file asks for new Jetpack Boost critical CSS after every layout release, and the checklist asks for a Pagely cache clear. The last two releases cleared no cache and served old pages for a while. Both need the second line below.
- **Undo:** paste the saved template back, and undo step 7 with it.

KK's yes: ______________________  Date and time: ______________________

KK's yes to clearing the caches: ______________________  Date and time: ______________________

## Sitting two, week of January 4

Finish both policy rechecks before asking KK. For steps 9 and 10, no command in this repo applies the change. **Unknown, find out first:** which tool will write it. The WordPress screen is the post editor in code view. The pull request does not name it.

### 9. AI minister post, 13084

From [#1439](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1439). **This step can be skipped.**

- **What a visitor will notice:** the November 25 update at the top becomes "What changed since this piece" and links to page 3 of the mandate letter.
- **Do this:** replace one paragraph, the first. This prints the new one: `jq -r '.targets[0].edits[0].replacement_html' fixes/issue-1437-policy-records.json`
- **Save first:** the whole stored post, privately. #1439 could read only the public page, because the signed-in read failed.
- **Compare first:** `https://kriskrug.co/wp-json/wp/v2/posts/13084?_fields=id,slug,date,modified_gmt,link` shows slug `bc-deleted-its-ai-minister` and `modified_gmt` `2026-11-25T19:12:55`. The old paragraph starts "Update, November 25" and appears once.
- **Stop if:** the time or the paragraph differs, or the recheck found a newer decision. **Unknown, find out first:** whether the stored paragraph has `class="wp-block-paragraph"`. The prepared text has it, because it was copied from the public page. If the stored one does not, leave it out.
- **Check signed out:** the address and date are the same, the link opens page 3, and only that paragraph changed.
- **Undo:** put the saved post back, if nobody else has edited it since.

KK's yes: ______________________  Date and time: ______________________

### 10. Data centre post, 13028

From [#1439](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1439). **This step can be skipped.**

- **What a visitor will notice:** the fifth paragraph becomes "What changed since this piece", with links to clause F, the City's budget memo and the Public Compute Project.
- **Do this:** replace one paragraph. This prints the new one: `jq -r '.targets[1].edits[0].replacement_html' fixes/issue-1437-policy-records.json`
- **Save first:** the whole stored post, privately.
- **Compare first:** `https://kriskrug.co/wp-json/wp/v2/posts/13028?_fields=id,slug,date,modified_gmt,link` shows slug `vancouver-ai-data-centres-public-benefit` and `modified_gmt` `2026-11-30T14:43:57`. The old paragraph starts "The City's November 18 minutes" and appears once.
- **Stop if:** the time or the paragraph differs, or staff have reported to Council since.
- **Check signed out:** the address and date are the same, all three new links open in the right place, and the reading guide link and the November 19 consultation note are still there.
- **Undo:** put the saved post back, if nobody else has edited it since.

KK's yes: ______________________  Date and time: ______________________

## Sitting three, week of January 25

### 11. New post: Can You Paint Wool With Six Grey Strokes?

From [#1440](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1440). The [roadmap](ROADMAP-2026-11-12.md#editorial-order-one-source-package-at-a-time) gives it the week of January 25 and asks for a try-out before anyone recommends it for a workshop.

- **What a visitor will notice:** a new post with a short painting exercise.
- **Do this:** the first line checks the package. The second creates a WordPress draft and never publishes. KK reads the draft and publishes it by hand.

  ```bash
  scripts/notion-to-wp/.venv/bin/python scripts/notion-to-wp/create_local_wp_draft.py content/drafts/2026-12-15-paint-wool-in-jspaint/post.md --dry-run
  varlock run --inject vars -- scripts/notion-to-wp/.venv/bin/python scripts/notion-to-wp/create_local_wp_draft.py content/drafts/2026-12-15-paint-wool-in-jspaint/post.md --execute
  ```

- **Save first:** nothing on the site is replaced. The second line also creates any category or tag that does not exist yet.
- **Compare first:** the dry run returns `"slug_check": "skipped_offline"`. Look up `https://kriskrug.co/wp-json/wp/v2/posts?slug=paint-wool-in-jspaint` and the same address with `pages` signed out. Then verify the exact slug against all signed-in post and page statuses, including drafts and trash.
- **Stop before creating a draft if:** either lookup is incomplete, anything already uses the slug, or KK wants a featured image. The package has none. If a draft already exists, verify it with KK before proceeding.
- **Check signed out:** verify the published post's identity, slug and canonical URL. Check its links, including the return link to the portrait. Write the canonical URL here: ______________________
- **Undo:** if step 12 is live, undo it first. Then switch the post back to draft.
- **The clock:** the roadmap says WordPress shows times an hour early since November. Publish by hand and do not schedule.

KK's yes to the draft: ______________________  Date and time: ______________________

KK's yes to publishing: ______________________  Date and time: ______________________

### 12. Portrait post, 12870

From [#1440](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1440). It waits until step 11 is public. **This step can be skipped.**

- **What a visitor will notice:** a "Try the hat" paragraph after the two stills, ending in a link to the new post.
- **Do this:** insert one paragraph. This prints it: `jq -r .insert_html fixes/issue-1438-portrait-exercise.json`. At its end, add the words "Try the full six-stroke exercise", linked to the address from step 11. No command in this repo makes this change. **Unknown, find out first:** which tool will write it. The WordPress screen is the post editor in code view.
- **Save first:** the whole stored post, privately.
- **Compare first:** `https://kriskrug.co/wp-json/wp/v2/posts/12870?_fields=id,slug,date,modified_gmt,link` shows slug `claude-painted-my-portrait-ms-paint` and `modified_gmt` `2026-09-27T18:09:24`. The paragraph that starts "So the video has a seam in it" appears once. The new one goes straight after it.
- **Stop if:** the identity, timestamp or paragraph differs, "Try the hat" already appears, or step 11 lacks a verified public canonical URL. Check for the separate #1464 edits above. Compare the stored body with the saved copy immediately before writing.
- **Check signed out:** the address, date, credits, gallery, video and existing Autolume link are intact. The links between portrait and exercise work in both directions.
- **Undo:** put the saved post back, if nobody else has edited it since.

KK's yes: ______________________  Date and time: ______________________

## After each sitting

- Record what went live, with times and addresses, on the issue that owns it: #1410 for About and the media kit, #1436 for Home, #1437 for the policy posts and #1438 for the exercise.
- Mark 1.7.9 as live in the [theme ledger](../../theme/kk-aurora/CHANGELOG.md) in a small pull request, and mention the footer row.
- Leave release day out of the before and after numbers.

## Not on this sheet

- **Sitemap and robots.txt.** [#1385](https://github.com/WalksWithASwagger/kriskrug-wp/pull/1385) merged on December 26, and the repo has no record of it going live. It has [its own handoff](../../fixes/issue-1371-canonical-sitemap.md), under #1371. That handoff asks for approval through #1114, which is closed, so KK needs to say where the approval goes.
- **LinkedIn Featured.** The bio and CV link for KK's profile waits for step 5 and stays with #1410.
