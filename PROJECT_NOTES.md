# Project notes (state as of 20 Oct 2026)

Migrated from a long Claude Project conversation. In that conversation lessons were written with four Assimil
course files as a model for pacing and structure only (kept in the git-ignored `reference/`).

## Status
- **Underlines off by default** (1 Dec 2026): the blue (Taigi only) and red dotted (false friend) underlines in lesson text and their legend appear only when Settings › "Underline Taigi-only words & false friends" is On (`prefs.cogul`, `<html data-cogul>`, set by `applySkin()`; not synced). Word-card pills, chips and vocabulary-table colours are unchanged.
- **Dictionary database** (17 Nov 2026, branch `dict-db`): `make db` also takes in the ministry's current table `data/raw/moe-audio/kautian.ods` when it is there (`tools/fetch_audio.py --table`, now run before `make db` in the workflow; without it the build is as before). From the 14 Oct 2026 table: 1,506 new headwords (816 主詞目, 690 臺華共同詞) and 218 the old export had without a reading (一下仔, 月底, 放尿, 烏白講), with 1,162 senses and 1,230 examples, 394 more 又唸作/俗唸作/合音唸作 readings, and the 異用字 (table `alt_hanji`). Old readings are never changed: the 5 headwords where table and export disagree are listed in `data/build/moe-diff.txt`. The 臺華共同詞 (屬性 5, 公司, 健保, 刻薄) were mislabelled kind `proverb`: now kind `shared`, counted as words for cutting, Other splits and compositions (`cards.py`) and the accents table. Frequency ranks, the core list, the Bridge and the books' `cv` notes stay exactly as before: `freq_align.py` splits and ranks only the older export's words (shared words and table headwords keep the raw count of their reading, no rank); Practice › Characters keeps its 614 characters in the same order and groups and lists the 11 new ones (met only in shared or table headwords) after them. `tools/verify_words.py` checks (Hàn-jī, Tâi-lô) pairs (TSV, `--kaic`, `--hanlo`, `--lessons`) against the database and prints suspects by class.
- **Lessons 22–49 lengthened** on 27 Oct 2026 (smoother length curve, 122 never-taught words): handover in `docs/lessons-22-49-lengthening.md`, curve in `course/pacing.md`.
- **Lessons:** all 100 written (`course/lessons/`), following `course/syllabus.yaml`. Lesson 0 is
  `000-reading-tailo.md`. Review lessons: 7, 14, …, 98.
- **Part 2, 進修 Perfectionnement** (in progress): 70 longer lessons in varied genres, P1–P70 published (complete story), P71–P72 stand-alone lessons on common prose words. Spec, method and handover: `docs/perfectionnement-plan.md`.
- **Themes:** seven domains done: `people` (242 words), `health` (Body and health, 212), `food` (128), `home` (160), `clothing` (49), `nature` (281), `places` (233); draft domain for every core word in `docs/themes-classification-draft.tsv`. The Themes part of Practice is to become a thematic vocabulary dictionary: `docs/themes-taxonomy.md`.
- **Coverage** (after lesson 100): top 100: 100 %, top 300: 97 %, top 1,000: 88 % (72 % after 63). The plan's 95 % target for the top 1,000 was not reached. Plan for lessons 64–100: `docs/course-plan.md`.
- **Part 3, 文學 Literature** (bonus, proof of concept 10 Nov 2026): `course/literature/NN.yaml`, stored as 200 + N, shown as 文學 N. Short literary texts (13 short stories so far: 文1–3 proof of concept 10 Nov 2026, 文4–13 on 12 Nov 2026), each teaching 10 Taigi-only characters not used by lessons 1–100, 進修 or an earlier 文學 lesson (`chars:` field: character, reading, English, hint; shown as a New characters section). Order: characters the owner's books use most first, then MOE frequency (the ordering is worked out privately; only the lessons are public). No second wave. Not native-checked. From 文4 on: each new character is used at least twice in the story and once in the exercises; the stories and exercises use no Taigi-only character not yet taught; exercise sentences are new (not dialogue lines) and at least 80% of the median dialogue-line length; words already declared elsewhere are left out of new_words. 文4–13 also work in about 65 of the 129 frequent core words the course never used (tools/untaught.py 3000), and 文13 is a bridge to 1984 (vocabulary of public life).
- **Card ids never disappear** (17 Nov 2026): `app/published-card-ids.txt` lists every word-card id a published page has had; `build_app.py` looks each one up, so a word saved on a device or opened from the private module keeps opening when an example list or a lesson changes (紅目, 潭, 潭仔 had dropped out with the ministry's table). After publishing, add the new page's ids: `python3 tools/published_ids.py app/dist/index.html`, commit the file. Same day: `english.course_pairs()` reads `course/literature` (a 文學 gloss no longer reaches homophones: 悲 pi "pond"), and a headword added from the ministry's table borrows the Mandarin equivalents of the same word in the older dictionaries (外國人, 舊厝, 廣場 had lost them).
- **Lessons › 台語字** (17 Nov 2026; switch "Lessons | 台語字" on the Lessons tab, `#jitai`): the same list as Practice ›
  Characters, read with each character's English meaning, Mandarin counterpart (pinyin, tappable), words and a public
  example: 204 lesson lines, 307 MOE examples/phrases quoted unaltered (English ours, labelled), 111 sentences written
  for the list (labelled "not checked by a native speaker"), 37 reading only; an MOE sentence folded under a lesson
  line as "Dictionary example". After the list, 24 characters Mandarin also writes but Taigi uses its own way (啥 箍 夯
  啉…). The list is pinned (`course/chars_order.txt`): 635 since the HSK-variant fix appended 摃 挵 嬭 舖 桮 蹔 闇 鍼 噁 裌.
  404 character meanings written from the MOE definitions (`course/glosses_en.tsv`, `moe-sense`). With the private
  module, the owner's book line comes first. Docs: `docs/taigi-chars.md`.
- **Characters** (Practice, 10 Nov 2026): 614 Taigi-only characters (MOE headwords not in HSK, absent or nearly absent from CC-CEDICT words), by MOE frequency, in groups of 25 with reading, up to 3 example word cards (English written for the word preferred), first lesson that uses it, flashcards per group. `tools/taigi_chars.py`, run by `make app`.
- **Grammar sheets:** 39 structures in 7 groups (`course/grammar.yaml`).
- **App tabs:** Lessons, Practice (溫習: Vocabulary by theme, Characters, Grammar, Drills = tone changes + Bridge, Cards; merged 20 Oct 2026), Podcast, Video, Music, Settings, plus a hidden
  Exam tab that exists only when this device's token can read the private repo.
- **Audio:** MOE headword and example recordings are fetched at build time by the workflow. Native-speaker
  recordings: tooling done (`record.html`, `tools/import_recordings.py`), **no clips imported yet**.
  Since 26 Dec 2026 each dialogue line has a synthetic voice (`tools/tts.py`, workflow *Lesson voice*, `docs/audio.md`).
- **Podcast tab:** 《隔壁 ê 戇人》, show notes from the RSS feed, audio streamed from SoundOn.
- **Video tab:** 《市井豪門》 (FTV drama, official YouTube uploads), episodes listed in `course/video.yaml` (EP1 so far),
  played in YouTube's embedded player. Transcripts are private. See `docs/video.md`.
- **Music tab** (21 Oct 2026): album 《樹枝孤鳥》 (伍佰 & China Blue, 1998), 9 official music videos listed in
  `course/music.yaml`, same player as Video. Timed lyrics and word cards come from the private module (first song:
  〈樹枝孤鳥〉). See `docs/music.md`.

- **Mandarin is tappable everywhere** (17 Nov 2026): every Mandarin text the app shows (the cards' MOE definitions and
  example translations, lesson lines' Mandarin, grammar headings, podcast notes, Han text after "Mandarin " in notes) is
  cut into words; a tap opens the 華語 · Mandarin sheet (pinyin + CC-CEDICT senses, "‹ Back" to the card it came from).
  One implementation: `tools/zh_words.py` (cut + table, also used by the private module) and `zhLine()` in the
  template. Since 17 Nov 2026 (second version) the cut is the Shūjià reader's model: the most probable cut by jieba's
  word frequencies (MIT, `make data`), traditional text looked up under its simplified forms, words of two or more
  characters only CC-CEDICT's; and the pinyin is chosen per sentence (得 de/dé/děi, 地 de/dì, 著 zhe/zháo, 為 wéi/wèi,
  長 cháng/zhǎng, 還 hái/huán…, rules over the computed cut, CC-CEDICT readings only): the sheet shows the reading in
  that sentence on top, the other readings below. **Automatic, not checked by a person**: on 200 random definitions
  read by hand, 4 wrong cuts and 11 wrong readings before the last rule fixes (the first version: 5 and 25).
  The page carries one table of the words used with an integer score each (`DATA.zh`, ~1 MB) and the readings that
  differ from a word's default (`DATA.zhx`, ~2 KB): +7.8 % page size against `main`. No per-text cut: the browser
  repeats the build's cut (`make app` fails if it would differ). Texts stay unaltered (MOE: CC BY-ND).
  The card's "Mandarin" equivalents list keeps its own pinyin. Not tappable: theme vocabulary's Mandarin column and
  grammar/podcast-chapter lists (inside tappable rows/buttons), the review card's 華語 line.
- **Mandarin sheet, Shūjià's dictionary improvements** (26 Nov 2026): words CC-CEDICT lacks come from Shūjià's
  Wiktionary file (`data/raw/shujia/wikt.txt`, pinned and checked in `data/fetch.sh`; English Wiktionary via
  kaikki.org, CC BY-SA 4.0). One counts as a word of the cut only if jieba's dictionary has it and Wiktionary gives it a
  modern sense (not a name, not only literary / archaic / dialect / slang, not a wish like 身體健康; not number +
  measure word); its sheet says "Wiktionary" and adds "Or, literally" (the sense by its parts: 很多 → 很 + 多).
  Cross-references ("variant of / see / used in X[pinyin]") show X's senses after them, and X is tappable in the
  sheet ("‹ Back" to the word before); Han words in any English sense are tappable. 只 after a number reads zhī.
  Table 14,272 → 15,156 words (737 from Wiktionary, 162 pieces of words now cut whole dropped); 1,240 of 13,628 texts
  cut differently; scores and the readings and their order of every word already there unchanged; word cards
  unchanged. Not taken: Shūjià's READ_MAIN (a character's reading inside words; wrong for stand-alone 都, 長).
  **The private module's `exam/zh.json` must be rebuilt** (the public table gained words).
  Same day, second pass: a rare (jieba under 100) two-character Wiktionary word, or a common one with an old / dialect sense, shows its literal sense first (他家 "his home", 常會, 多指: 367 words); a Wiktionary line lists Taiwan senses first and literary / archaic / dialect ones last (國曆 "(Tw) Gregorian Calendar" first). Cut, readings and cards unchanged. `tools/tone_drill.py`: the options are sorted before the seeded shuffle, so two builds give the same page.

## Repository rules
- Public repo: no exam papers, answers, recordings, transcripts, tokens or text derived from the ministry's exam
  material or from podcast audio; those live in the private repo.
- `reference/` (Assimil files, git-ignored): only counts and pacing ideas may leave it, never text or storylines.
- Never commit generated data (`data/raw`, `data/build`, `app/dist`, `*.db`) or ministry audio.
- MOE dictionary text is CC BY-ND: quote unaltered, mark copied lines `source: moe`. Maryknoll/Embree glosses
  (non-commercial) never go into `course/`. `course/audio/` clips belong to the speaker.
- A push to `main` rebuilds and deploys the site. The Taigi is not native-checked.

## Writing lessons (fast loop)
Format `course/lessons/_template.yaml`; rules `course/README.md`, `docs/course-plan.md`. Per lesson:
`python3 -I tools/lint.py course/lessons/NNN.yaml` (0 errors; W/I warnings tolerated) and `make test`.
`make app` (Python 3.12) before a push. `tools/smoke.py` is a full regression run (clicks every token of every
lesson, no single-lesson option, slow): run it in the background after app/template changes, not per lesson.
Workflow that keeps cost down: plan a batch of lessons together, verify all candidate words with
`tools/lookup.py` in one pass, then draft dialogue only from verified words. Cross-references such as
"(lesson 40)" in notes must point to the lesson that declares the word in `new_words`; check them with a script
before committing. Language QC: `tools/qc_readings.py`, `tools/qc_glosses.py` and `tools/verify_words.py --lessons` (see `docs/perfectionnement-plan.md`) (lessons 64–76 had many guessed numbers, fixed on 20 Oct 2026).

## Decisions (why)
- Mandarin B2 learner: same-character words are taught as pronunciation; time goes to false friends and Taigi-only words.
- 100 lessons, review every 7th, second wave from 50, two exercises per lesson (`course/pacing.md`).
- Notebook look, always white, night mode manual (`design-decisions.md`).
- Progress stays in the browser; optional sync through a secret gist.
- Native-speaker clips are committed to `course/audio/lessons/` (git ignore has an exception for them).
- Course data is a `<script type="application/json">` block read with JSON.parse (6 Nov 2026): about 40 % faster to
  open than the same data as a JavaScript object. Every `<` in it is escaped as `\u003c` by build_app.py.
- Service worker: only the app page itself is the offline copy; recordings are cached whole and answer range
  requests (Safari plays audio only from 206 replies).
- Build fails soft: MOE audio and the podcast feed are optional, the site deploys without them.
- Every word card has English (`tools/english.py`): words not in `new_words` get a gloss from `course/glosses_en.tsv`;
  new words that fall back to automatic English are listed by `make app` (`app/dist/english-auto.txt`).
  Course English is matched on characters + reading (fixed 21 Oct 2026: homophones took each other's English).

## Open items
- Classify the vocabulary for Themes (in Practice), starting with a pilot domain. Optional: a native-speaker pass over lessons 64–100 (written 16–20 Oct 2026, not native-checked).
- Record lessons with a native speaker; lines she flags go to `course/audio/flags.yaml`.
- Sync/exam token expires about 12 Nov 2026 (30-day token); see `docs/sync-and-private-module.md`.
- The podcast feed URL is hard-coded in `tools/fetch_podcast.py` and also in the private repo's tools. Change all copies together.
- `tools/smoke.py`: full run on 10 Nov 2026 (173 lessons, 0 problems; takes about 50 minutes). It now also sweeps Characters, My lists and Music and checks that every page maps to a tab. Fixes made here are ported to the other apps through `PORTING.md`.
- Story 64–100: Sam stays several months in Tainan (51 said 'a few weeks'; 90 acknowledges it ran long), A-hun moves to Taipei (82–84), Sam returns to Taipei (90–92), colleague A-tshun (92–98), A-bîng's engagement (99), New Year's Eve reunion in Tainan (100). The A-kong/A-hun family surname is 林 Lîm (lessons 52, 98).
