# mahaweli

A Claude skill that turns one lecture into a short series of story episodes for flipped classes run on [Perusall](https://perusall.com).

Students watch the episodes before class. Each one follows a small, recurring Sri Lankan cast, picked from a library of casts, as they run into a problem that the lecture's concept gets them out of. It ends on a question that is deliberately left open. The class session picks up from there.

The name comes from the Mahaweli, the river that runs past the University of Peradeniya.

## Two formats

| | Drama (default) | Classic |
| --- | --- | --- |
| What it is | A mystery series. One lecture is a season | Separate story episodes in five beats |
| Length | 75 to 100 seconds an episode | About 3 minutes an episode |
| Who speaks | The lead tells the story | The characters talk to each other |
| How it ends | A cliffhanger, which is the class question | An open twist |
| Voice | Narrated in Motion by default | Silent by default |

In a drama, each clue is a hint about the concept, and students need the concept to work out what happens next. The rules are in `skills/mahaweli/references/drama.md`.

## What you give it

One lecture: a slide deck, a PDF, notes, or a mix.

## What you get back

- **A one-page plan first.** Up to five concepts, one episode each. For a drama this is a season plan, with the mystery, its answer, the clues and a cliffhanger for each episode. For classic, it has the setting, the guess question, the analogy and the twist. Nothing else is made until you approve it.
- **Scripts**, one per episode, with notes for the lecturer: what was simplified, the likely wrong answers, and the slides it maps to.
- **Videos**, made as animated films with Claude's Motion artifact type (16:9, exportable as MP4). They can be narrated, voiced or silent (see below).
- **A Perusall pack**: seed comments with timestamps for each episode (one at the clue or the pause, and one at the cliffhanger or twist), plus upload notes.
- **A one-page class plan**: settling the open questions, going through the common wrong guesses, and a group activity with the same cast.
- **Optional prompts** for outside AI video and voice tools, if you want a more realistic look later.

## How to use it

1. Attach a lecture and say "Run mahaweli on this lecture." You get a drama series. For the three-minute format, add "use the classic format".
2. Pick a cast and a voice, or accept what it suggests.
3. Read the season plan and change what you like. For a drama, this page holds the answer to the mystery, so don't share it with students.
4. Approve the scripts, then the first episode. The rest are made after that.
5. Export each film, play it once to check the voice, and put it into Perusall with the seed comments.
6. Use the class plan to settle the cliffhangers in class.

## The casts

Every episode uses four story roles: the **Asker**, who runs into the problem; the **Explainer**, who works through it with a local analogy; the **Catch-spotter**, who sets up the twist; and the **Expert**, for the formal part. You pick a cast to fill them, and keep it for the whole course:

| Cast | Setting | Suits |
| --- | --- | --- |
| Campus crew (default) | A hill-country university by a river | Undergraduates |
| Startup office | A small tech company in Colombo | Working adults, industry-facing courses |
| Home town | A family and neighbours in a market town | School leavers, foundation and public courses |
| Tea estate | Estate, factory and clinic in the hills | Process, measurement, agriculture, IoT |
| Coastal town | A fishing harbour and boatyard | Environment, networks, forecasting |

You can also build your own cast or swap characters between casts. The full cast library is in `skills/mahaweli/references/casts.md`; settings shared by all casts, the analogy bank, the palette and the tone rules are in `story-bible.md` beside it.

No real university or company names, logos or people appear, and the stories avoid stereotypes and ragging.

## Voices

- **Narrated**: Motion records one synthetic English voice for the whole film, with captions, where your Claude session offers it. Nothing to set up. An exported file may not include the voice, so export one film and play it before you make a full set.
- **Voiced**: each character speaks with an Azure Speech voice, with Sinhala and Tamil (Sri Lanka) voices for the odd local line. Azure has no Sri Lankan English voice, so the defaults are US English voices that sound close to neutral. The voices are merged onto the MP4 exported from Motion, and a caption file is written for YouTube.
- **Silent**: words on screen, over a music score.

For voiced mode: you need your own Azure Speech resource; its neural voices include a monthly free allowance that covers a normal course. Set the key and region as environment variables where you run the voice script, never in a file:

```bash
export AZURE_SPEECH_KEY=...
export AZURE_SPEECH_REGION=southeastasia
python3 skills/mahaweli/scripts/mahaweli_voice.py voices
```

The script needs Python 3.8+ and ffmpeg, nothing else. Details are in `skills/mahaweli/references/voices.md`.

## Install

**claude.ai**

Do this in a web browser on a computer, not the mobile app.

1. Download `mahaweli.zip` from the latest [release](../../releases).
2. Upload it in Claude. Where depends on which layout your account has:
   - **Plugins in the sidebar** (newer layout): click Plugins (or go to claude.ai/plugins), then Add > Upload plugin, and choose the zip.
   - **Customize in the sidebar** (older layout): go to claude.ai/customize/skills, click +, then Create skill > Upload a skill.
3. Attach a lecture and ask: "Run mahaweli on this lecture."

If you already have an older version, upload the new zip in the same place. It replaces the old one.

If you see neither option, turn on "Create and edit files" (called "Code execution and file creation" in the older layout) under Settings > Capabilities. On Team and Enterprise plans, an admin may need to allow skills for the organization.

**Claude Code and other agents that support skills**

```bash
npx skills add cepdnaclk/mahaweli-skill
```

Or copy `skills/mahaweli/` into `~/.claude/skills/`.

## Putting the videos into Perusall

Export each film as MP4, upload it to a YouTube channel as public (Perusall can't import private videos), and add it in Perusall under Library > Add content > Video. Play each exported file once before uploading, to check that the voice is in it. Paste the seed comments at the timestamps given in the Perusall pack.

## Status

Early. Motion's characters are faceless, so the drama format shows feeling through posture, light and sound. It's being tested on an undergraduate computer engineering course at the University of Peradeniya. Feedback and pull requests are welcome, especially new settings and analogies for other disciplines.

## Licence

MIT. See [LICENSE](LICENSE).

Made by Roshan Ragel, Department of Computer Engineering, University of Peradeniya.
