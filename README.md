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
| Choose | See how many members must agree | Meeting numbers, notice date, offers side by side | |
| Sign | See every promise with its exact words | Read the PDF, confirm each promise, see what is missing | See the confirmed promises |
| Move out | See what is still open | Six checks before anyone leaves | |
| Rent | Mark what came, what did not, and what they pay themselves | The whole building at a glance | Say what was paid, with the bank reference |
| Build | Add dated photos | Delay, penalty, "what if the builder stops" | Work stages |
| Keys | Check the flat size, list repairs | Occupancy certificate | Mark repairs done |

Guided tours: one each for the committee, a family and the builder, three steps each. A step ticks only when the building's own record shows it was done. The two-minute demo follows the same story ([docs/DEMO-SCRIPT.md](docs/DEMO-SCRIPT.md)).

Also: Ask Vachan by voice or text in English, Hindi and Marathi, an evidence file, a letter to the builder, calendar reminders and a history that shows if an old line was changed.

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

- The four agreements, six court cases and the 2019 state directions are real and linked. Two of the agreements are drafts with blanks.
- The practice building uses real promises. Its payments are only what the visitor types.
- The street on the landing page is a 3D set we built and rendered with Blender (`film/`). It is not any real society. The city behind it (old blocks with water tanks and grilles, newer towers, a site with a crane) is modelled in `film/far/` and rendered into the same pictures.
- On the map, buildings and streets are OpenStreetMap's. A red pin is on the society's own building only where the public map has it; otherwise it marks the neighbourhood and says so.
- `vachan/real.py` runs our sums on the real cases, and the landing page shows the answers live.
- The reader is tested on short clauses that copy the wording and scanning errors of the published agreements, not yet on a full agreement from start to finish.
- The AI reader has been tested with stand-in answers only, not with a live key.
- No society has used Vachan yet.
- Vachan is not legal advice.

Team Mariners
