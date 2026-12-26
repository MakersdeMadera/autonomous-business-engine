# Story videos

One short video before each act, so the whole table is up to speed. First made for The Last Heartbeat (26 Dec 2026), in English and Spanish. For review, not in the app yet. The finished files are in the project's shared folder, not here.

## Rules
- A video may only show or say what the act's opening text already reads to the whole table. Never a clue, never a hint at who did it.
- The act one opening of The Last Heartbeat also holds the consent rule (nobody touches a guest without permission). It is not in the video, so the app must keep showing that text.
- Under a minute. No recognisable faces: masks, shadows and objects, so one set of pictures serves both casts.
- The end card says "Made with AI" / "Hecho con IA".

## How one is made
1. Start pictures: `gpt_image_2_6`, high, 2k, 16:9 (2 credits each).
2. Moving shots: `magi_2`, 1080p, 5 s, from the start picture (12.5 credits each).
3. Narrator: `elevenlabs_v4` in English, `seed_audio_1_5` in Spanish. Check the recording against the script with a transcription.
4. Cut with `build.py` (ffmpeg and Pillow). It places each shot on the sentence it belongs to, using the time of that sentence in the recording. `voice.py` finds the pauses. Both expect the clips, sound and fonts beside them.

One story in two languages cost 222 credits.
