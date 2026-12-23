# Resume note: Swiss pairing tool

Start here. This note is for you, not for the tools.

## Show what to work on next

Run this from anywhere:

    python3 /home/richard-sullivan/Projects/Chess-Rizz/.scratch/swiss-pairing/frontier.py

It prints the **frontier** (tickets you can work on now), the blocked tickets, and the resolved ones.

## Resume the planning session

In a new Claude Code session, run:

    /wayfinder /home/richard-sullivan/Projects/Chess-Rizz/.scratch/swiss-pairing/map.md

Then name the ticket you want, for example "resolve Director access". A new session does not remember this one, so the map and this note are the memory.

## Where things are

- Map (the index of decisions and open questions): `.scratch/swiss-pairing/map.md`
- Tickets (one per question): `.scratch/swiss-pairing/issues/`
- Research notes: `.scratch/swiss-pairing/research/`
- Glossary (domain terms): `GLOSSARY.md` in the repo root

## Decided so far

- USCF Swiss rules. Byes go to the lowest-rated eligible player, excluding unrated. Unrated players count as 800 for pairing only.
- USCF tiebreakers, in order: Modified Median, Solkoff, Cumulative, Cumulative of Opposition. Rematches are limited but not forbidden.
- Color rule: USCF default. Engine: bbpPairings.
- Player rating is optional and fixed once entered.
- Round workflow: the director submits a round's results to generate the next pairings. Byes and drop-outs take effect next round. Corrections lock once the following round's results are in. Late entries and withdrawals are allowed, with 0 points for missed rounds. Byes default to a half point, set when the tournament is created.
- Director access: no login. Anyone at the computer can run tournaments. Several can run at once, and each can be opened, closed, and resumed.
- Stack: ASP.NET backend with Entity Framework Core, PostgreSQL, Angular with Angular Material. One ASP.NET container serves the frontend and API, PostgreSQL runs in its own container, and everything runs in Docker. The club runs it with `docker compose up` and opens it on localhost. EC2 comes later.
- Navigation tabs: Account, Tournament, Study, Shop, Donate. Only Tournament is a working page; the others are stand-ins. No Aura tab; aura will show on the Account tab later.

## Still to do

1. **Director screens prototype** (hands-on, in its own session).
2. **Tournament export, import, and report** needs the format for the software file and the human-readable report.
3. **Docker details:** environment config and first-run database setup.

## Out of scope for now

Aura rating, user accounts and login, round-robin and bracket formats, studies, shop, donations, and AWS/self-host deployment. Details are in the map.
