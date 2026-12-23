# Pairing rules for this event

Type: grilling
Status: resolved
Blocked by: 01, 02

## Question

Which Swiss rules does this weekend's event follow: FIDE Dutch or USCF? Which tiebreakers rank standings, in what order? How is a bye scored, and is each player allowed one? How does the color rule work? Should we use a third-party engine, or write our own?

## Answer

- **Rule set:** USCF Swiss rules.
- **Bye:** goes to the lowest-rated eligible player. Unrated players are excluded from bye eligibility.
- **Unrated players for pairing:** an unrated player is not given a rating of 800. For pairing purposes only, an unrated player is treated as 800.
- **Tiebreakers:** the USCF default order: Modified Median, Solkoff, Cumulative, Cumulative of Opposition.
- **Rematches:** limited as much as possible, but not forbidden.
- **Color rule:** the USCF default, as confirmed by the user.
- **Engine:** bbpPairings, as recommended by the research and confirmed by the user.

Sources: [FIDE Dutch and USCF Swiss rules](01-fide-dutch-and-uscf-swiss-rules.md), [Swiss pairing engines for .NET](02-swiss-pairing-engines-for-dotnet.md)
