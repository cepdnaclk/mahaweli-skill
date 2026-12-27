# Drama format

A short drama series that teaches. Each episode runs 75 to 100 seconds, carries one concept, and ends on a cliffhanger that students can only settle by using the concept in class.

The test for every episode: if the concept could be taken out and the story would still work, the story is wrong.

## Season plan

One lecture is one season of up to five episodes. A whole course can share one longer mystery. Fill `templates/season-plan.md`. It needs:

- **The season question**: one mystery that runs through every episode, such as "Who is 20?". Settle the answer before writing episode 1. It is for the lecturer only.
- **The lead**: normally the cast's Asker. They tell the story. Say what they want and what they stand to lose.
- **The others**: two to four of the cast, each with a reason to be suspected or trusted.
- **The mystery object**: something seen in every episode, such as a note or an umbrella. It has a colour that nothing else important wears.
- **The clue list**: each clue, where it is planted and where it pays off.

If the season already exists, read its plan and earlier episodes first. Names, looks, places, clues and the answer stay the same. Update the plan after each episode.

## Episode beats

| Beat | Seconds | What happens |
| --- | --- | --- |
| 1. Hook | 0-12 | A place, a time, and a problem with a deadline |
| 2. Trouble | 12-25 | The failure the concept explains, seen on screen, hurts the lead |
| 3. Turn | 25-40 | Something unexplained happens and a clue arrives |
| 4. Working it out | 40-62 | The lead uses the clue; the concept is shown step by step, large and clear |
| 5. Payoff | 62-70 | It works, and we see why |
| 6. Cliffhanger | 70-90 | A new clue asks the class question, and the mystery gets bigger |
| 7. Card | last 5 | The season question, and "Answer the note before the next episode." |

- The clue is a real hint about the concept, not the full answer.
- The concept gets at least a third of the episode: what is wrong, the fix moving, and why it is safe.
- The cliffhanger question can be solved from the lecture and is never answered in the video.
- The guess comes at the clue. There is no pause card; the first question in the discussion pack does that job.

## Story rules

The tone rules in `story-bible.md` apply, and:

- Everyday stakes: a demo, a deadline, a friendship, a secret.
- No romance between a student and a lecturer. Any other romance is light, mutual, and between adults of similar age.
- Don't copy the plot, characters or scenes of a real drama.
- Spoken lines, not written ones: short sentences, contractions, particular details. No morals, slogans or wise sayings.
- People act. They don't stand and explain to each other.

## Voice

Motion records one synthetic voice per film, in English. So the lead tells the story in the first person and the past tense, as if to a friend. Others speak through notes, messages and what they do. The lead may read a note aloud.

- 11 to 13 lines, about 170 to 200 words, one line a shot, each under 300 characters.
- The lead keeps the same voice all season.
- For several voices, or Sinhala or Tamil lines, use Azure Speech instead (`voices.md`).

## Script layout

```
# <Course code> S<season> E<n>: <Episode title>

Season question: <...>
Concept in one line: <what the student should understand by the end>
Class question: <the cliffhanger>
Answer (lecturer only): <the answer, and why>

| Shot | Place and light | What we see | Line | Beat |
| --- | --- | --- | --- | --- |

## Notes for the lecturer
- What was simplified: <...>
- Likely wrong answers to the class question: <two or three>
- Clues planted / clues paid off: <...>
- Link to the lecture: slide(s) <numbers>
```

## Check the concept

Run every example in code before the script is final. Check each state that will be on screen: values, links, heights, order. Check that the cliffhanger example really raises the question it asks. An AVL example whose height doesn't change after the repair, for instance, can't be used to ask whether a node above is now out of balance. Tell the user about any mistake found in the source.

## Staging

- 12 to 14 shots, most of 5 to 9 seconds. Change the place, the distance or the light at almost every cut.
- Start wide on a place with one thing that draws the eye, such as a single lit window.
- Mix three kinds of shot: people in a place, a close-up of an object, and the concept filling the frame.
- Motion's characters are faceless. Show feeling through posture, a turn of the head, distance, a pause, light, weather and sound. Don't write a line that needs a facial expression.
- Give each character one strong colour and shape, so they are known from behind or in silhouette.
- Light tells the story: cold for trouble, warm for safety, a change of light at the turn.
- Show the concept with the story's own things, such as paper notes on a window, trays or tickets. Each item keeps its place and moves from the old state to the new one. No person, bubble or caption covers a number.
- Red means wrong, green means fixed, blue marks what to look at. Say it by shape or position too, not colour alone.
- Labels 36 px or larger on a 1920 x 1080 frame. Keep the bottom fifth clear for captions.
- Quiet score, no beat. Rain, room sound and birdsong set the place. Few sound effects, never under speech.

## Look before handing over

Look at stills from every shot, then full-size stills of every shot with a person. Fix, and look again.

1. Does each person stand or sit naturally? Hand depth in Motion is in metres: a wrong value folds the figure up.
2. Is the mystery object clear in the shot that depends on it?
3. With the sound off, can a stranger follow the story?
4. Is every number and link right at that moment?
5. Is any word covered, faint or cropped?
6. Does a colour, light or label give away the class question?
7. Do the cast, places and objects match earlier episodes?

Tell the user that stills were checked, and that the voice and the movement were not heard or watched. If no still can be made, say so.
