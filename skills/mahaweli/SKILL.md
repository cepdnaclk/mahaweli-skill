---
name: mahaweli
description: Turn one lecture (slides, PDF or notes) into up to five short story videos with a Sri Lankan cast, as a K-drama style mystery series or as classic explainer episodes, with discussion questions for Perusall, an LMS, YouTube, WhatsApp or class, and a one-page class plan. Use for story, drama or "mahaweli" videos, or flipped-class video content.
---

# Mahaweli

Mahaweli turns one lecture into a short series of story episodes that students watch before class, on Perusall or wherever the course shares its videos. A recurring Sri Lankan cast meets a problem, the concept gets them out of it, and a question is left open for the class session to settle.

There are two formats:

- **Drama** (default): a mystery series. One lecture is a season, each episode is 75 to 100 seconds, the lead tells the story, and each cliffhanger is a class question. The rules are in `references/drama.md`.
- **Classic**: three-minute episodes in five beats, with a pause card, dialogue between characters and a local analogy. The rules are in `references/episode-format.md`.

The class session is where the learning closes. Each episode opens a loop that only the class discussion shuts. Never resolve the twist or cliffhanger inside the video.

Read `references/casts.md` and `references/story-bible.md` before planning. The first holds the cast library; the second holds the shared settings, the analogy bank, the look and the tone rules. Read `references/drama.md` before planning a drama, or `references/episode-format.md` before writing classic scripts. Read `references/voices.md` before choosing or making voices, and `references/sharing.md` before writing a pause card or the discussion pack.

## Inputs

One lecture: a slide deck, a PDF, lecture notes, or a mix. Read all of it, including speaker notes and figures. If the user gives more than one lecture, ask which one to start with; one run is one lecture.

Also note, if the user says so: the course name, the year of study, and anything the students have already covered. If not given, assume undergraduates who have done the previous lectures in the same course.

## Workflow

### Step 0: Choose the format, the cast and the voice

**Format.** Use drama unless the user asks for classic or for dialogue between characters, or the course already runs in classic.

**Cast.** Every episode draws on four story roles (Asker, Explainer, Catch-spotter, Expert), and `references/casts.md` has several casts that fill them.

- If the user named a cast, or this course already has one from an earlier run in the conversation or project, use it and say which.
- Otherwise ask once, before the plan, with the cast names and one line each, and suggest the one that best fits the audience and topic: campus crew for undergraduates, startup office for working adults, home town for school leavers and public courses, tea estate for process, measurement and agriculture, coastal town for environment, networks and forecasting. Also offer "build your own" and mixing.
- If nobody is there to answer, use the suggested cast and say so at the top of the plan.

**Voice.**

- **Narrated** (default for drama): Motion records one synthetic English voice for the whole film, with captions. Nothing to set up. If the session has no tool that records a voice, use silent and say so.
- **Voiced**: each character speaks, with Azure Speech voices, merged onto the MP4 that Motion exports, with a caption file. Needs the user's own Azure Speech key in the environment where the voice script runs.
- **Silent** (default for classic): words on screen as speech bubbles and captions, over Motion's score.

**Sharing.** Ask where the videos will be shared: Perusall, an LMS, YouTube, a WhatsApp or other class group, in class, or not decided yet. Read `references/sharing.md`: the answer sets the words on the pause card, the discussion questions and the sharing notes, and nothing else.

Ask about the format, cast, voice and sharing in one question, and only for what the user hasn't said or the course hasn't settled in an earlier run. If nobody is there to answer, use the defaults.

Keep the same format, cast, voice and sharing for every lecture in a course unless the user changes them.

### Step 1: Plan, then stop

Read the lecture and propose a plan on one page. Do not write scripts or make videos yet.

**Drama:** fill `templates/season-plan.md`, with no more than five episodes. Choose concepts by the rule under Episodes below, and add the pre-class load. The plan holds the mystery's answer, so mark it for the lecturer only.

**Classic:** the plan has:

- **Course and lecture**: name, and one line on what the lecture is for.
- **Cast and voice**: which cast, who plays each role, and narrated, voiced or silent.
- **Episodes**: no more than five. One concept each. Pick the concepts that students most often get wrong or that the rest of the lecture depends on, not simply the first five headings. If the lecture has more than five important concepts, say which ones are left out and why.
- For each episode, in a short table row:
  - the concept
  - the setting (from the cast's home settings or the story bible's general settings, or a new one in the same spirit)
  - what goes wrong in the opening scene
  - the guess question at the pause
  - the local analogy for the explanation
  - the twist, and the open question it leaves for class
- **Pre-class load**: number of episodes x their length (about 90 seconds for drama, 3 minutes for classic), plus commenting time.

End the plan by asking the user to approve it or change it. Wait for the answer. If the user changes something, update the plan and confirm once more only if the change is large (a different concept list). Small changes: go ahead.

### Step 2: Scripts

Write one script per approved episode, in the layout given in `references/drama.md` or `references/episode-format.md`.

Check every script before moving on:

- The words fit the time: about 2.5 a second, so 170 to 200 for a drama episode and roughly 400 for a 3-minute classic one.
- The concept is technically correct. Match the lecture's own terms and notation; where the lecture and a textbook disagree, follow the lecture and flag it to the user. Work every example by running it in code, and check each state that will be on screen.
- The twist or cliffhanger example really raises the question it asks.
- The analogy, if there is one, holds up. Say in one line, in the script notes, where the analogy breaks down, so the lecturer can raise it in class.
- The twist or cliffhanger is not answered anywhere in the episode.
- The tone rules in the story bible are kept, and the characters look and speak as `casts.md` describes them.

In voiced mode, also write each episode's cue sheet (`references/voices.md`), with the voices from the cast's voice map.

Show the user the scripts (or a short summary of each if they are long) before making videos, unless they have already said to go straight through.

### Step 3: Videos

Make one video per episode. In a new season or course, make the first episode alone and get it approved before the rest.

If the Motion artifact type is available, make each episode as its own Motion film, 16:9, titled `<Course code> L<lecture no.> E<episode no.>: <concept>`, or the episode's own title for a drama. Read Motion's newest instructions, with its pages on people, voice and looking at the film. The approved plan and script settle the style, palette, length and sound, so give those answers and don't ask again.

- **Drama**: stage it by `references/drama.md`.
- **Classic**: flat illustration, the story bible's palette, about 180 seconds. Put the pause beat on screen as a clear card ("Pause here.", then the platform's wording from `references/sharing.md`) and hold it for at least 6 seconds. Change the framing at least every 10 seconds, and in the explanation let the concept fill at least two thirds of the frame rather than sit on a board beside the characters.

In narrated mode, record the lines first with the session's voice tool, then time each shot and action to the clips.

In voiced mode, make the Azure voices first and time the film to them:

1. Run `scripts/mahaweli_voice.py render` on the cue sheet, where the Azure key is available, to get the clips and `timing.json`. If this workspace has no key or can't reach Azure, give the user the command to run and wait for their `timing.json`.
2. Make the Motion film, with no voice of its own, with each line timed to `timing.json`.
3. After the user exports the MP4, run `mix` (or give them the command) to lay the voices over it and write the `.srt` captions.

Never ask for the Azure key in the chat or write it anywhere; if it's missing, tell the user where to set it.

Look at stills from every shot before handing a film over, by the checklist in `references/drama.md` (it serves both formats), and fix what fails. Say what was checked and what was not.

Follow the Motion type's own instructions for everything else. They win where they differ from this file.

If Motion is not available, skip the videos, deliver the scripts and the outside-tool prompts (Step 4), and say plainly that the videos were not made.

### Step 4: The supporting pack

Produce, for the whole lecture:

1. **Discussion pack**: fill `templates/discussion-pack.md` for the platform chosen in Step 0. For each episode, two questions with timestamps taken from the script timings: for a drama, one at the clue and one at the cliffhanger; for classic, the guess question at the pause and a "what would you do?" question at the twist. Add that platform's sharing notes from `references/sharing.md`.
2. **Class plan**: fill `templates/class-plan.md`. One page: the open twists or cliffhangers to settle, a slot for the common wrong guesses, and one group activity that uses the same cast and one of its settings.
3. **Narration scripts**: already in each script; collect them in one file per lecture so a person can record them in one sitting. In voiced mode, also hand over the cue sheets. For a drama, also hand over the updated season plan, as a separate document for the lecturer only.
4. **Outside-tool prompts** (optional, short): for each episode, one scene-by-scene prompt for an AI video tool and one voice note per character, for the user who later wants a realistic look. Keep the cast's look consistent across prompts. Do not name or imitate real people.

## Delivery

Hand over the discussion pack, the class plan and the narration scripts as one document for the lecture (a Docs artifact if available, otherwise a Markdown file). Give the Motion films' links. Remind the user, once, that the films export as MP4 from Motion and can be shared anywhere, with the steps for their platform; and that an exported film should be played once before sharing. In narrated mode, check that the voice is in the file: Motion says at Export if it won't be. If it is missing, the lecturer can record their own voice on the film's page, where that is offered, or use voiced mode. In voiced mode, upload the `.srt` from `mix` with each video.

## Things not to do

- Do not copy any other platform's named learning-design method or its wording.
- Do not use real university or company logos, crests or names, or real staff, student or public figures.
- Do not put real public figures, politicians or religious figures in the story.
- Do not resolve the twist or cliffhanger in the video, or reveal a season's answer in the film or the discussion questions.
- Do not add a quiz to the pre-class work. The questions are there to start an argument, not to be marked; quizzes, if any, belong in the LMS and are out of scope.
