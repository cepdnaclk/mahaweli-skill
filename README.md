# mahaweli

A Claude skill that turns one lecture into a short series of story episodes for flipped classes run on [Perusall](https://perusall.com).

Students watch the episodes before class. Each one follows a small, recurring Sri Lankan cast, picked from a library of casts, as they run into a problem, stop to let students comment their guess in Perusall, work through the concept with a local analogy, and then hit a twist that is deliberately left open. The class session picks up from there.

The name comes from the Mahaweli, the river that runs past the University of Peradeniya.

## What you give it

One lecture: a slide deck, a PDF, notes, or a mix.

## What you get back

- **A one-page plan first.** Up to five concepts, one episode each, with the setting, the guess question, the analogy and the twist for each. Nothing else is made until you approve it.
- **Scripts**, about three minutes per episode, in five beats: scene, pause, explanation, twist, open end. Each script has notes for the lecturer: where the analogy breaks down, the likely wrong guesses, and the slides it maps to.
- **Videos**, made as animated films with Claude's Motion artifact type (16:9, exportable as MP4). Dialogue is on screen as speech bubbles and captions. There is no voiceover; a narration script is included for anyone who wants to record one.
- **A Perusall pack**: seed comments with timestamps for each episode (the guess question at the pause, and a "what would you do?" question at the twist), plus upload notes.
- **A one-page class plan**: settling the open twists, going through the common wrong guesses, and a group activity with the same cast.
- **Optional prompts** for outside AI video and voice tools, if you want a more realistic look later.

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

## Install

**claude.ai**

1. Download `mahaweli.zip` from the latest [release](../../releases).
2. In Claude, go to Customize > Skills and upload it.
3. Attach a lecture and ask: "Run mahaweli on this lecture."

**Claude Code and other agents that support skills**

```bash
npx skills add cepdnaclk/mahaweli-skill
```

Or copy `skills/mahaweli/` into `~/.claude/skills/`.

## Putting the videos into Perusall

Export each film as MP4, upload it to a YouTube channel as public (Perusall can't import private videos), and add it in Perusall under Library > Add content > Video. Paste the seed comments at the timestamps given in the Perusall pack.

## Status

Early. It's being tested on an undergraduate computer engineering course at the University of Peradeniya. Feedback and pull requests are welcome, especially new settings and analogies for other disciplines.

## Licence

MIT. See [LICENSE](LICENSE).

Made by Roshan Ragel, Department of Computer Engineering, University of Peradeniya.
