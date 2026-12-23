# Swiss pairing engines for .NET

Type: research
Status: resolved
Blocked by: none

## Question

Is there a maintained, permissively licensed Swiss pairing engine (Dutch system) that a C#/.NET app can call or port, such as JavaFo or a similar open-source engine? Compare it with writing our own pairing logic: license, maintenance, correctness against FIDE Dutch test cases, and integration effort. Findings go in `.scratch/swiss-pairing/research/02-swiss-pairing-engines-for-dotnet.md`.

## Answer

Use bbpPairings v6.0.0 (C++, Apache-2.0, implements the 2025 Dutch rules) as an external pairing engine in a Docker sidecar, with a small C# reader and writer for the TRF format. No maintained, permissively licensed pure C# Dutch engine exists. JaVaFo is not recommended: it has no license file, its last release is from 2018, and it follows 2016-era rules. Permissive ports (chesspairing in Go, @echecs/swiss in TypeScript) can be revisited later. Unverified: bbpPairings' FIDE endorsement status and whether it builds on Linux.

Full findings: [research notes](../research/02-swiss-pairing-engines-for-dotnet.md)
