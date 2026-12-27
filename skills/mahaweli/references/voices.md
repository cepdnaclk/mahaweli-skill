# Voices

## Narrated mode: Motion's own voice

Where the session has a tool that records a voice for a Motion film, Motion can narrate the film, with captions. Follow Motion's own page on recording. What to plan for:

- English only, in one of Claude's synthetic voices, and one voice for the whole film. No separate voice per character.
- Suits a drama told by its lead, or a film with a narrator.
- An exported file may not include the voice, and only the owner and their organization hear it from the film's link. Export one film and play it before making a full set.
- The lecturer can also record their own voice on the film's page, where the microphone is offered.

## Voiced mode: Azure Speech

Use this for a different voice per character, for Sinhala or Tamil lines, or when an export must carry the voice. The rest of this file is about this mode.

The voices are made separately and merged onto the MP4 that Motion exports, from a film with no voice of its own. The script that does it is `scripts/mahaweli_voice.py`. It needs Python 3.8+ and ffmpeg, and nothing else.

## Setup (once, by the user)

1. Create an Azure Speech resource and note its key and region (for example `southeastasia`). The neural voices include a monthly free allowance, which covers a normal course.
2. Put the key and region in the environment of the machine where the script will run:
   - macOS or Linux: `export AZURE_SPEECH_KEY=...` and `export AZURE_SPEECH_REGION=...` in the shell profile
   - Windows: set them as user environment variables
   - a cloud workspace: whatever secrets setting it offers
3. That machine must be able to reach `<region>.tts.speech.microsoft.com`.

**Never ask the user to paste the key into the chat, and never write it into a file, the cue sheet, the skill or a repository.** If the key isn't set, the script stops and says so. Tell the user where to set it; don't offer to hold it for them.

To check the voices in the cast's voice map exist, run:

```bash
python3 scripts/mahaweli_voice.py voices
```

It lists the US and UK English, Sinhala and Tamil (Sri Lanka) voices on the user's Azure account (add `--locales` to change the list).

## How voiced mode changes the workflow

**Scripts (Step 2).** Write the dialogue to be spoken, not only read: short sentences, contractions, names in full the first time. Sinhala or Tamil lines go in Sinhala or Tamil script, not romanised, so Azure pronounces them properly, with an English caption beside them on screen. Keep them to a word or a short phrase.

**Cue sheet.** From each approved script, write `cues.json`, one cue per speech bubble, in order:

```json
{
  "episode": "CO321 L3 E1: Publish/subscribe",
  "rate": "-5%",
  "gap": 0.4,
  "voices": {
    "Nimali":    {"voice": "en-US-AvaMultilingualNeural",    "gender": "F"},
    "Arun aiya": {"voice": "en-US-AndrewMultilingualNeural", "gender": "M"}
  },
  "cues": [
    {"id": "b1-1", "scene": "scene", "who": "Nimali", "text": "Aiyo, my sensor readings vanished again."},
    {"id": "b1-2", "scene": "scene", "who": "Arun aiya", "text": "Same broker? Show me the topic name."},
    {"id": "b3-1", "scene": "explanation", "who": "Arun aiya", "t": 52.0, "text": "See, it's like the bus-stand announcer."},
    {"id": "b3-2", "scene": "explanation", "who": "Nimali", "lang": "si", "text": "හරි, දැන් තේරෙනවා."}
  ]
}
```

- `voices` comes from the cast's voice map in `casts.md`, unless the user changes a voice.
- A cue without `t` starts `gap` seconds after the previous line ends. Give `t` to pin a line to a moment, such as the start of a beat; the script warns if it would overlap the line before.
- `lang` is `en` (the default), `si` or `ta`. Sinhala and Tamil lines use the character's own `si`/`ta` voice if the map has one, otherwise the Sri Lankan voice of the same gender.
- Leave the pause beat silent: no cue inside it.

**Order of work (Step 3).** In voiced mode the audio is made first and the film is timed to it:

1. Run `render` on the cue sheet. It makes one WAV per bubble and `timing.json` with each line's start and length.
   ```bash
   python3 scripts/mahaweli_voice.py render cues.json --out voice/E1
   ```
2. Make the Motion film with each speech bubble shown from its `start` for its `seconds` in `timing.json`, and each scene long enough for its lines. The pause card still holds at least 6 seconds.
3. The user exports the film from Motion as MP4.
4. Run `mix` to lay the voices over the film, keep Motion's score quietly underneath, and write the caption file:
   ```bash
   python3 scripts/mahaweli_voice.py mix voice/E1/timing.json --video E1.mp4 --out E1-voiced.mp4
   ```
   `--score 0.35` sets the music level under the voices (0 to 1).

Steps 1 and 4 run wherever the key is: on the user's computer, or in a workspace that has the key and can reach Azure. If the workspace Claude is in can't reach Azure or has no key, write the cue sheet, give the user the two commands to run, and make the film from the timing.json they send back.

To test timing and mixing without a key, add `--dry-run` to `render`: it makes placeholder tones of about the right length instead of speech.

## Outputs per episode

- `E1-voiced.mp4`: the film with voices and score
- `E1-voiced.srt`: captions, one per line, with the speaker's name. Upload it with the video where the platform takes captions (YouTube does; Perusall shows only captions the video's owner uploaded).
- `E1-voiced-speech.wav`: the voices alone, for anyone who wants to remix

## Notes

- Azure has no Sri Lankan English voice. The voice maps use standard American English voices, which sound close to neutral; the user can swap any of them after listening. To help the user choose, render a short sample per candidate voice (one cue sheet each, so a missing voice fails on its own) and play them back together.
- If a voice name in the map doesn't exist on the user's account, Azure returns an error naming it. Run `voices`, pick the nearest match, and update the map.
- Later, a different service (for example cloned voices) only needs a different `render`; the cue sheet, timing and mixing stay the same.
