<p align="center"><img src="web/icon.svg" width="72" alt=""></p>
<h1 align="center">Vachan</h1>
<p align="center"><b>Every promise your builder made, in one place.</b><br>For families and societies whose building is being redeveloped.</p>

![Vachan](docs/hero.jpg)

## The problem

When an old building is redeveloped, families give up their homes on the strength of one long agreement. It promises rent, a bigger flat and a finish date. When the rent stops or the work stalls, few people can say exactly what was promised, what came and what is due.

In Chembur, 22 families left in 2014. By April 2026 their unpaid rent was ₹7,35,07,670 ([Bombay High Court, 16 October 2026](https://www.livelawbiz.com/pdf_upload/2026/10/19/maruthi-co-operative-707342.pdf)).

## What Vachan does

| Stage | Family | Committee | Builder |
|---|---|---|---|
| Home / Desk | My home: what is due, the five papers to keep (points 18.4, 18.6, 18.8, 12), questions with answers | | Desk: one bank reference for the whole month, the record so far, answers to families, RERA number |
| Choose | See how many members must agree | Seven steps before signing with the dates the 2019 directions set; meeting numbers, notice date, offers side by side | |
| Sign | See every promise with its exact words | Read the PDF, confirm each promise, see what is missing | See the confirmed promises |
| Move out | See what is still open | Six checks before anyone leaves | |
| Rent | Mark what came, what did not, and what they pay themselves | The whole building at a glance | Say what was paid, with the bank reference |
| Build | Add dated photos | Delay, penalty, "what if the builder stops" | Work stages |
| Keys | Check the flat size, list repairs | Occupancy certificate | Mark repairs done |

Guided tours: one each for the committee, a family and the builder, three steps each. A step ticks only when the building's own record shows it was done. The two-minute demo follows the same story ([docs/DEMO-SCRIPT.md](docs/DEMO-SCRIPT.md)).

Also: **Ask Vachan AI**, on every page, answers questions about the whole process from the Maharashtra government's 2019 directions and the real cases, and names the point it used; inside a building it answers from that building's agreement and record. Voice or text. An evidence file, a letter to the builder, calendar reminders and a history that shows if an old line was changed.

**Find your building, anywhere in India.** Suggestions come as you type, grouped by town and state (Photon, from OpenStreetMap; our server asks it when the browser cannot). Building outlines and heights come from Overture Maps, which joins OpenStreetMap, Google Open Buildings and Microsoft's outlines, so most Indian buildings are on it, about three times what OpenStreetMap alone has in Chembur. Tap a building for its name, address, floors, height and where the outline comes from, then "Use this building". Where a browser cannot draw 3D, search and details still work.

**Languages.** English, Hindi and Marathi throughout. Gujarati, Bengali, Tamil, Telugu and Kannada for the first screens, the map and the chat; the rest of the app stays in English in those languages until a native speaker checks it. Ask Vachan answers in all eight.

**First time? Three ways in.** The start page asks one question: set up my building, see a demo first, or I got a link. Setting up is four steps (find the building, add the agreement, check the promises, send the links). Inside a new building the committee sees the same steps as a checklist that ticks itself from the building's own record, with a "Do it now" button that opens the right screen and lights up what to press.

**Walk me through it.** One seven-step guided tour on a real published agreement: add it, check a promise, tick a move-out check, then as a family mark a month and ask a question, then as the builder say a payment went out, then open the evidence file. Each step ticks only when the record shows it was done, and the thing to press glows. The three short tours for one side are still there.

**Demo buildings across India.** Real societies from public court orders and news reports in Mumbai, Pune, Gurugram (Chintels Paradiso), Ahmedabad (Patel Baug, Avkar Lakshmi), Chennai (Green Gardens) and Bengaluru (SNN Raj Etternia, on the map only, because 972 homes is too many to draw). Each opens in one tap and keeps only what its paper says. Where a published source gives another state's consent rule, the meeting check uses it: Gujarat 75% of members, Tamil Nadu two-thirds of owners. Everywhere else Vachan shows Maharashtra's rule and says so.

**The whole journey** on the landing page: twelve steps from the first meeting to the last repair, each with what the 2019 directions ask and what Vachan does there.

## How a promise is read

```mermaid
flowchart LR
  A[Agreement PDF or text] --> B[Fixed rules]
  A --> C[AI, if a key is set]
  C --> D{Are its words and number in the agreement?}
  D -- no --> X[Thrown away]
  D -- yes --> E[Promise with exact words and clause]
  B --> E
  E --> F{Committee says it is right?}
  F -- yes --> G[Counted in the sums]
```

AI never does the sums. `vachan/money.py` works out every date and rupee.

## Run it

```
python dev_server.py      # http://localhost:8000
npm test
```

No packages to install. On Vercel, add Upstash keys to save real buildings and a Gemini or Groq key for the second reader (`.env.example`).

## What is real, and what is not proven yet

- The Gujarat and Tamil Nadu consent rules are taken from news and blog reports of court orders, not from the Acts themselves. Check the Acts before relying on them.
- Demo map pins outside Mumbai are placed on the neighbourhood or city, not on the exact building.

- The four agreements, six court cases and the 2019 state directions are real and linked. Two of the agreements are drafts with blanks.
- The practice building uses real promises. Its payments are only what the visitor types.
- The street on the landing page is a 3D set we built and rendered with Blender (`film/`). It is not any real society. The city behind it (old blocks with water tanks and grilles, newer towers, a site with a crane) is modelled in `film/far/` and rendered into the same pictures.
- On the map, streets are OpenStreetMap's and building outlines are Overture Maps' (release 2026-12-16, kept online until about 15 Feb 2027; change `OVERTURE` in `web/js/map.js` to the next release). Pale buildings have no height on the public maps; we never guess one.
- The 2019 directions are Maharashtra's. Other states have their own rules; the record, sums and proof work for any agreement.
- Gujarati, Bengali, Tamil, Telugu and Kannada text has not been checked by native speakers yet.
- Buildings and streets near the red pins are OpenStreetMap's. A red pin is on the society's own building only where the public map has it; otherwise it marks the neighbourhood and says so.
- `vachan/real.py` runs our sums on the real cases, and the landing page shows the answers live.
- The reader is tested on short clauses that copy the wording and scanning errors of the published agreements, not yet on a full agreement from start to finish.
- The AI reader has been tested with stand-in answers only, not with a live key.
- No society has used Vachan yet.
- Vachan is not legal advice.

Team Mariners

## Google Maps (optional)
With a Google Maps key, "Find your building" lists Google Maps' own matches and fills in the name, full address, area, PIN code and map point. Tapping a building on the Google map fills in its address. Without a key, the open map (OpenStreetMap, Overture, Photon) is used as before.
1. In Google Cloud, make a project and add a billing account (Google's free monthly usage only applies with billing on).
2. Turn on: Maps JavaScript API, Places API (New) and Geocoding API.
3. Make an API key. Restrict it to websites `https://vachan-lake.vercel.app/*` and to those three APIs.
4. In Vercel, add it as the environment variable `GOOGLE_MAPS_API_KEY` and redeploy.
Google Maps does not give floors, flat counts, the builder or the year built; people fill those in.
