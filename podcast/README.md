# The Podcast (audio version of the course)

Narration scripts (`*.txt`) — the lessons rewritten for the ear: plain spoken sentences, numbers and
symbols spelled out, no tables. Each becomes one MP3 episode.

- `intro-script.txt` → `00-intro.mp3` (welcome)
- `episode-01-script.txt` → `episode-01.mp3` … through `episode-17.mp3`

## Regenerating the audio

Produced from the scripts with [`edge-tts`](https://pypi.org/project/edge-tts/) and `ffmpeg`:

```bash
python3 scripts/gen_audio.py            # generate any missing/invalid episodes
python3 scripts/gen_audio.py --force    # regenerate all of them
python3 scripts/gen_audio.py --voice en-US-AndrewNeural   # try a different voice
```

Default voice: **`en-GB-SoniaNeural`** (same as the sibling courses). To change it for good, edit the
`VOICE` default in `scripts/gen_audio.py`. List options with `edge-tts --list-voices`.

## Listening without regenerating
Any of these read a script aloud: your phone's read-aloud (iPhone Spoken Content / Android Select-to-Speak),
a free text-to-speech website, or Microsoft Edge's "Read aloud".
