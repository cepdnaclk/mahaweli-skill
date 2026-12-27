# Cast library

Every episode needs four story roles. Each cast below fills them with different people, so the episode format works the same whichever cast is picked.

| Role | What they do in an episode |
| --- | --- |
| **Asker** | Runs into the problem and asks the question the audience is thinking. Gets things wrong in reasonable ways. |
| **Explainer** | Walks through the concept, usually through the local analogy. Patient, a bit of humour. |
| **Catch-spotter** | Practical. Says "but what if…", which sets up the twist. |
| **Expert** | Gives the formal definition or the bigger picture, briefly. Asks back more than tells. |

Two or three characters per episode is enough. The Expert is used sparingly.

Keep one cast for a whole course, so students get to know the characters. A different course can use a different cast.

---

## 1. Campus crew (default)

A hill-country university by a river. Best for undergraduates.

- **Asker: Nimali**, first year. From a small town, goes home by bus on long weekends. Backpack, hair tied back, printed handout in hand.
- **Explainer: Arun aiya**, final year. Works part-time on a lab project. Checked shirt, laptop under the arm, sandals. Starts with "see, it's like this".
- **Catch-spotter: Rizna**, second year, Nimali's friend. Runs the batch group chat and a small online shop. Hijab in plain colours, tote bag, notebook full of lists.
- **Expert: Dr. Perera**, lecturer. Half-sleeve shirt, glasses on a cord, whiteboard marker. Warm, a bit old-school.

Home settings: canteen, hostel corridor, lab before a deadline, library steps, river walk, campus bus stop.

## 2. Startup office

A small software and electronics company in Colombo, in a converted house with a jak tree in the yard. Best for working adults, final-year students, and industry-facing courses.

- **Asker: Kavindu**, graduate trainee, three months in. Eager, a little nervous in client meetings. Lanyard, oversized hoodie, energy drink.
- **Explainer: Tharshini akka**, senior engineer and team lead. Calm under pressure, draws on whatever paper is nearest. Kurta top, reading glasses pushed up, a mug that says "it works on my machine".
- **Catch-spotter: Fazil**, product manager. Thinks like the customer, asks "what happens when it rains / the power goes / the user does something silly". Polo shirt, phone always buzzing.
- **Expert: Mr. Gunawardena**, the founder, ex-telecom engineer. Shows up with stories from "the old days". Grey hair, sarong on Fridays, never in a hurry.

Home settings: the open-plan room, the stand-up by the whiteboard, the client's factory floor, the server cupboard, the office van stuck in traffic, a tea break on the back verandah.

## 3. Home town

A family and their neighbours in a market town. Best for school leavers, foundation courses, public awareness MOOCs, and anyone who'd find a campus setting unfamiliar.

- **Asker: Sahan**, 17, A/L student, wants to do engineering. Fixes everyone's phones, not always successfully. School uniform or a cricket T-shirt.
- **Explainer: Mala nanda**, his aunt, a schoolteacher who lives next door. Explains with whatever is on the kitchen table. Cotton saree, pen behind the ear.
- **Catch-spotter: Ravi mama**, three-wheeler driver, Sahan's uncle. Knows every shortcut in town and how every machine actually breaks. Cap, towel over the shoulder.
- **Expert: Dr. Selvarajah**, retired engineer down the road, tends his garden. Patient, dry wit. White verti and shirt, a magnifying glass for his plants.

Home settings: the kitchen, the front verandah in a power cut, the three-wheeler, the town market, the kade, the tuition class, the bus stand, the temple or kovil festival as a community event.

## 4. Tea estate

A hill-country estate with its factory, line rooms, weighing points and a small clinic. Best for agriculture, food science, operations, sensors and IoT, and anything about measurement and process.

- **Asker: Priya**, field officer trainee, newly posted. Notebook, gumboots, rain jacket.
- **Explainer: Murugan**, factory supervisor, 25 years on the estate. Knows the machines by sound. Overalls, flask of plain tea.
- **Catch-spotter: Dilani**, estate accountant. Sees everything in numbers, and spots when the numbers don't add up. Neat blouse, calculator, umbrella.
- **Expert: Mr. Wijeratne**, estate manager, trained as an agricultural engineer. Walks the estate every morning. Bush shirt, walking stick he doesn't need.

Home settings: the weighing point, the withering troughs, the factory floor, the line rooms, the estate office, the clinic, the misty road down to town.

## 5. Coastal town

A fishing harbour, a small boatyard and the town around it, in the south or east. Best for environmental topics, logistics, communication networks, data and forecasting.

- **Asker: Nadeesha**, young IT officer at the fisheries cooperative. Laptop bag, sunglasses, sandals with sand in them.
- **Explainer: Anton**, boat mechanic and radio enthusiast. Fixes engines and antennas alike. Vest, grease on his hands, transistor radio.
- **Catch-spotter: Fathima**, runs the fish auction and the ice plant. Fast, sharp, misses nothing. Headscarf, ledger, whistle.
- **Expert: Captain Silva**, retired navy officer, now runs the harbour's weather station. Precise, kind. White shirt, binoculars.

Home settings: the harbour at dawn, the fish auction, the ice plant, the boatyard, the cooperative office, the weather station, the beach road.

---

## Default voices (voiced mode only)

Azure Speech voices for each character, used when the user picks voiced episodes (see `voices.md`). Azure has no Sri Lankan English voice. The defaults are standard American English voices, which sound close to neutral; the English (India) voices were tried and judged too strongly accented. The newer "Multilingual" voices (Ava, Emma, Andrew, Brian) sound the most natural. Keep a cast in one accent. British voices (en-GB-SoniaNeural, en-GB-RyanNeural, en-GB-ThomasNeural) are an alternative, but check that a second British female voice exists on the account first. Within a cast, every character has a different voice. Sinhala and Tamil lines use `si-LK-ThiliniNeural` / `si-LK-SameeraNeural` and `ta-LK-SaranyaNeural` / `ta-LK-KumarNeural` by the character's gender.

| Cast | Character | Gender | Voice |
| --- | --- | --- | --- |
| Campus crew | Nimali | F | en-US-AvaMultilingualNeural |
| | Arun aiya | M | en-US-AndrewMultilingualNeural |
| | Rizna | F | en-US-EmmaMultilingualNeural |
| | Dr. Perera | M | en-US-GuyNeural |
| Startup office | Kavindu | M | en-US-BrianMultilingualNeural |
| | Tharshini akka | F | en-US-AvaMultilingualNeural |
| | Fazil | M | en-US-AndrewMultilingualNeural |
| | Mr. Gunawardena | M | en-US-GuyNeural |
| Home town | Sahan | M | en-US-BrianMultilingualNeural |
| | Mala nanda | F | en-US-EmmaMultilingualNeural |
| | Ravi mama | M | en-US-AndrewMultilingualNeural |
| | Dr. Selvarajah | M | en-US-GuyNeural |
| Tea estate | Priya | F | en-US-AvaMultilingualNeural |
| | Murugan | M | en-US-AndrewMultilingualNeural |
| | Dilani | F | en-US-EmmaMultilingualNeural |
| | Mr. Wijeratne | M | en-US-GuyNeural |
| Coastal town | Nadeesha | F | en-US-EmmaMultilingualNeural |
| | Anton | M | en-US-BrianMultilingualNeural |
| | Fathima | F | en-US-JennyNeural |
| | Captain Silva | M | en-US-GuyNeural |

Voice names change over time. Before the first voiced run, list the voices on the user's account (`python3 scripts/mahaweli_voice.py voices`) and replace any name that isn't there with the nearest voice of the same gender. A custom cast gets its own rows, chosen the same way.

## Build your own cast

If the user wants their own cast, ask for, or propose from their hints:

- the setting (a sentence)
- a name, one line of personality and one line of look for each of the four roles
- the home settings (five or six places)
- in voiced mode, a voice for each character (see "Default voices")

Check the custom cast against the tone rules in `story-bible.md` before using it. Write it out in the same format as above and show it to the user. If they want to keep it, offer to add it to this file.

## Mixing

The user may also swap single characters between casts (for example, the campus crew with Murugan as the Explainer on a field trip). Allow it when the story makes sense of it, and say how the swapped character got there.

## Naming and language

- Names across the casts are Sinhala, Tamil, Muslim and Burgher, spread across roles. Don't put one community always in the helper role or always in the expert role.
- Sri Lankan English throughout. Light, natural use of words such as "aiya", "akka", "nanda", "mama", "machang", "ane", "aiyo", "no?" at the end of a sentence. One or two per scene at most, never as a joke on how anyone speaks.
- Sinhala and Tamil words are spelt in plain English letters, as people type them in chats.
