# Map: Swiss pairing tool for the club

## Destination

A Swiss-only tournament pairing tool that a tournament director can use to run this weekend's ~20-player club event: enter players with a rating, generate each round's pairings by rating, record results, and see standings. Done when every decision needed to build and run it is locked.

## Notes

- Stack (set by the user): ASP.NET (.NET) backend with Entity Framework Core, PostgreSQL, Angular with Angular Material, all services dockerized.
- Scope: Swiss format only. No user accounts. A rating is entered per player when they join and is used only for pairings.
- Hosting: Docker for now. Self-host packaging and AWS EC2 come later (out of scope here).
- Timing: the club event is this weekend. Tickets are ordered by what the event needs first.
- Skills to consult: `domain-modeling` (creates `GLOSSARY.md` and `docs/adr/` lazily), `grilling` for HITL tickets, `prototype` for the director screens.

## Decisions so far

<!-- one line per resolved ticket: gist + link -->

- [Navigation and stand-in pages](issues/08-navigation-and-stand-in-pages.md): tabs are Account, Tournament, Study, Shop, Donate; no Aura tab (aura will show on Account later); only Tournament is a working page; the rest are stand-ins, and Account shows even when logged out.

- [Architecture and Docker layout](issues/07-architecture-and-docker-layout.md): one ASP.NET container serves the Angular frontend and API; PostgreSQL in its own container; schema via EF migrations; run with `docker compose up` and opened on localhost; EC2 later.

- [Director access](issues/06-director-access.md): no login; anyone at the computer can run tournaments; several can run at once; each can be opened, closed, and resumed.

- [Round and result workflow](issues/05-round-and-result-workflow.md): director submits a round's results to generate the next pairings; byes and drop-outs take effect next round; corrections lock once the following round's results are in; late entries and withdrawals allowed, with 0 points for missed rounds.

- [Pairing rules for this event](issues/03-pairing-rules-for-this-event.md): USCF rules; byes go to the lowest-rated eligible player, excluding unrated; unrated is treated as 800 for pairing only; USCF tiebreaker order; rematches limited but allowed.

- [Player entry and rating](issues/04-player-entry-and-rating.md): rating is optional and defaults to 800 (unrated players too); ratings are fixed once entered.

- [FIDE Dutch and USCF Swiss rules](issues/01-fide-dutch-and-uscf-swiss-rules.md): the two systems differ on odd-player drops, bye selection (rating vs score), rematches, and tiebreak defaults; 25 differences flagged.

- [Swiss pairing engines for .NET](issues/02-swiss-pairing-engines-for-dotnet.md): run bbpPairings v6.0.0 (Apache-2.0) in a Docker sidecar with a small C# TRF bridge; no permissive pure C# Dutch engine exists.

## Not yet specified

- Manual pairing overrides by the director. Not yet specified: the round workflow decided regeneration, not manual edits.
- Standings export or printed reports: now covered by the export ticket, not fog.
- Docker details still open: environment config and first-run database setup.

## Out of scope

- **Aura rating** (Elo-style, 1300 starting point, USCF calibration, site-wide auto-scaling): deferred. Ratings are only typed in per player for pairings. Stand-in treatment is decided in the navigation ticket.
- **User accounts and login**: deferred.
- **Round-robin, bracket, and other formats**: deferred. Swiss only.
- **Studies** (opening, tactics, and annotation books with self-publishing): deferred. Stand-in treatment is decided in the navigation ticket.
- **Shop, affiliate links, donation page**: deferred. Stand-in treatment is decided in the navigation ticket.
- **AWS EC2 hosting and self-host packaging**: deferred.
