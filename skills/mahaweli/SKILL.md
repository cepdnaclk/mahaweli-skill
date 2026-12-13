---
name: mahaweli
description: Turn one lecture (slides, PDF or notes), with a choice of Sri Lankan casts, into up to five short story-driven videos for Perusall pre-class work, silent or voiced with Azure Speech, with Perusall seed comments and a one-page class plan. Use when the user wants a lecture turned into story episodes, "mahaweli" videos, or flipped-class video content.
---

# Mahaweli

Mahaweli turns one lecture into a short series of story episodes that students watch in Perusall before class. A recurring Sri Lankan cast meets a problem, students pause to comment their guess, the concept is explained through a local analogy, and a twist is left open for the class session to settle.

The class session is where the learning closes. Each episode opens a loop that only the class discussion shuts. Never resolve the twist inside the video.

Read `references/casts.md` and `references/story-bible.md` before planning. The first holds the cast library; the second holds the shared settings, the analogy bank, the look and the tone rules. Read `references/episode-format.md` before writing scripts. Read `references/voices.md` only in voiced mode.

## Inputs

One lecture: a slide deck, a PDF, lecture notes, or a mix. Read all of it, including speaker notes and figures. If the user gives more than one lecture, ask which one to start with; one run is one lecture.

Also note, if the user says so: the course name, the year of study, and anything the students have already covered. If not given, assume undergraduates who have done the previous lectures in the same course.

## Workflow

### Step 0: Choose the cast and the mode

Every episode uses four story roles (Asker, Explainer, Catch-spotter, Expert), and `references/casts.md` has several casts that fill them.

- If the user named a cast, or this course already has one from an earlier run in the conversation or project, use it and say which.
- Otherwise ask once, before the plan, with the cast names and one line each, and suggest the one that best fits the audience and topic: campus crew for undergraduates, startup office for working adults, home town for school leavers and public courses, tea estate for process, measurement and agriculture, coastal town for environment, networks and forecasting. Also offer "build your own" and mixing.
- If nobody is there to answer, use the suggested cast and say so at the top of the plan.

Then the mode:

- **Silent** (default): dialogue on screen as speech bubbles and captions, over Motion's score. Nothing to set up.
- **Voiced**: the characters speak, with Azure Speech voices, merged onto the MP4 that Motion exports, with a caption file. Needs the user's own Azure Speech key in the environment where the voice script runs; see `references/voices.md`.

Ask about the mode in the same question as the cast, unless the user already said, or the course has a mode from an earlier run. If nobody is there to answer, use silent.

Keep the same cast and mode for every lecture in a course unless the user changes them.

### Step 1: Plan, then stop

Read the lecture and propose a plan on one page. Do not write scripts or make videos yet.

The plan has:

- **Course and lecture**: name, and one line on what the lecture is for.
- **Cast and mode**: which cast, who plays each role, and silent or voiced.
- **Episodes**: no more than five. One concept each. Pick the concepts that students most often get wrong or that the rest of the lecture depends on, not simply the first five headings. If the lecture has more than five important concepts, say which ones are left out and why.
- For each episode, in a short table row:
  - the concept
  - the setting (from the cast's home settings or the story bible's general settings, or a new one in the same spirit)
  - what goes wrong in the opening scene
  - the guess question at the pause
  - the local analogy for the explanation
  - the twist, and the open question it leaves for class
- **Pre-class load**: number of episodes x about 3 minutes, plus commenting time.

End the plan by asking the user to approve it or change it. Wait for the answer. If the user changes something, update the plan and confirm once more only if the change is large (a different concept list). Small changes: go ahead.

### Step 2: Scripts

Write one script per approved episode, in the format in `references/episode-format.md`. Each script has the five beats, timings, on-screen text, speech bubbles, scene directions and a narration script.

Check every script before moving on:

- Total on-screen words fit the time: about 2.5 words per second of the beat they sit in, so roughly 400 words for a 3-minute episode.
- The concept is technically correct. Match the lecture's own terms and notation; where the lecture and a textbook disagree, follow the lecture and flag it to the user.
- The analogy holds up. Say in one line, in the script notes, where the analogy breaks down, so the lecturer can raise it in class.
- The twist is not answered anywhere in the episode.
- The tone rules in the story bible are kept, and the characters look and speak as `casts.md` describes them.

In voiced mode, also write each episode's cue sheet (`references/voices.md`), with the voices from the cast's voice map.

Show the user the scripts (or a short summary of each if they are long) before making videos, unless they have already said to go straight through.

### Step 3: Videos

Make one video per episode.

If the Motion artifact type is available, make each episode as its own Motion film, 16:9, titled `<Course code> L<lecture no.> E<episode no.>: <concept>`. Give Motion the style, palette and length in the request so it does not need to ask: flat illustration, the story bible's palette, about 180 seconds. Motion cannot add a voiceover; the dialogue goes on screen as speech bubbles and captions, over an original score. Put the pause beat on screen as a clear card ("Pause here. Comment your guess in Perusall.") and hold it for at least 6 seconds.

In voiced mode, make the voices first and time the film to them:

1. Run `scripts/mahaweli_voice.py render` on the cue sheet, where the Azure key is available, to get the clips and `timing.json`. If this workspace has no key or can't reach Azure, give the user the command to run and wait for their `timing.json`.
2. Make the Motion film with each speech bubble timed to `timing.json`.
3. After the user exports the MP4, run `mix` (or give them the command) to lay the voices over it and write the `.srt` captions.

Never ask for the Azure key in the chat or write it anywhere; if it's missing, tell the user where to set it.

Follow the Motion type's own instructions for everything else. They win where they differ from this file.

If Motion is not available, skip the videos, deliver the scripts and the outside-tool prompts (Step 4), and say plainly that the videos were not made.

### Step 4: The supporting pack

Produce, for the whole lecture:

1. **Perusall pack**: fill `templates/perusall-pack.md`. For each episode, two seed comments with timestamps taken from the script timings: the guess question at the pause, and a "what would you do?" question at the twist. Add the upload notes.
2. **Class plan**: fill `templates/class-plan.md`. One page: the open twists to settle, a slot for the common wrong guesses, and one group activity that uses the same cast and one of its settings.
3. **Narration scripts**: already in each script; collect them in one file per lecture so a person can record them in one sitting. In voiced mode, also hand over the cue sheets.
4. **Outside-tool prompts** (optional, short): for each episode, one scene-by-scene prompt for an AI video tool and one voice note per character, for the user who later wants a realistic look. Keep the cast's look consistent across prompts. Do not name or imitate real people.

## Delivery

Hand over the Perusall pack, the class plan and the narration scripts as one document for the lecture (a Docs artifact if available, otherwise a Markdown file). Give the Motion films' links. Remind the user, once, that the films export as MP4 from Motion, go to a public YouTube channel, and are added to Perusall by link; and that captions are only needed once there is speech: in voiced mode, upload the `.srt` from `mix` with each video.

## Things not to do

- Do not copy any other platform's named learning-design method or its wording.
- Do not use real university or company logos, crests or names, or real staff, student or public figures.
- Do not put real public figures, politicians or religious figures in the story.
- Do not resolve the twist in the video.
- Do not add a quiz to the pre-class work. Perusall scores engagement through comments; quizzes, if any, belong in the LMS and are out of scope.
