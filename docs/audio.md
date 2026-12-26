# Audio

## MOE recordings (headwords and example sentences)
Ministry of Education, CC BY-ND 3.0 TW: copied unaltered, never stored in git.
1. `python3 tools/fetch_audio.py --table` downloads the ministry's id table `kautian.ods` (needed first: the old
   entry numbers point to other words; see `tools/sutian.py`). Fetch it before `make db` too: `tools/build_db.py`
   takes in the headwords the older export lacks from it (see `ATTRIBUTION.md`).
2. `make app` writes the lists `app/dist/audio-needed*.txt`.
3. `python3 tools/fetch_audio.py` downloads `sutiau-mp3.zip` (words) and `leku-mp3.zip` (sentences) and copies only
   the needed files to `app/dist/audio/{w,s}/`. Then `make app` again so cards get their ▶ button.
The workflow does all this and carries on without sound if the MOE site is unreachable.

## Native-speaker recordings
- `record.html` (published with the site) lets a speaker record dialogue lines on a phone and send a zip.
- `python3 tools/import_recordings.py file.zip [--force]` (needs ffmpeg) trims silence, normalises loudness, writes mono
  64 kbit/s MP3 to `course/audio/lessons/L057-03.mp3`, records speaker and date in `course/audio/recordings.yaml`,
  and saves flagged lines in `course/audio/flags.yaml`.
- These clips are **committed** (`.gitignore` has an exception for `course/audio/lessons/*.mp3`). They are not under the
  course licence: used with the speaker's permission in this app only (`LICENSE-CONTENT.md`).

## Synthetic voice (26 Dec 2026)
The owner chose OmniVoice-Taigi-SuiSiann by ear on lessons 1 and 進修 71 (one Taiwanese female voice, fed with the lesson's
Tâi-lô). `tools/tts.py` makes one clip per dialogue line of the lessons, 進修 and 文學.
- **Automatic:** the workflow *Lesson voice* (`voice.yml`) runs when a lesson changes, makes only the missing clips on
  up to 16 free runners (1 to 2 minutes a line), stores them on the branch `lesson-audio` and rebuilds the site. If
  lines are left it starts itself again.
- **Never out of date:** the clip's name carries a hash of the text read. An edited line plays word by word until its
  new clip is there.
- **Order:** native recording, then the ministry's recording of the same sentence, then the synthetic clip.
- **Limits:** one voice for all speakers; not checked by a native speaker, so not a reference for a tone. Numbers in a
  line must be written in Tâi-lô. To replace every clip (better model), change `VOICE` in `tools/tts.py`.
- **Licence:** non-commercial only (see `ATTRIBUTION.md`).
