# Swiss pairing engines for a .NET app: research findings

Scope: can a C#/ASP.NET app call or port an existing, permissively licensed FIDE Dutch pairing engine, or should it write its own? Dutch system only (C.04.3). Every claim has a source URL. Items marked **UNVERIFIED** could not be confirmed from a primary source during this research.

Research date context: today is 2026-12-23. Current Dutch rules are the version applied from 1 February 2026.

## 1. Key findings

1. **bbpPairings (Apache-2.0) is the strongest candidate.** It is a C++ command-line engine, it implements the 2025 Dutch rules (effective 2026), and its latest tagged release is v6.0.0. Source: https://github.com/BieremaBoyzProgramming/bbpPairings and https://github.com/BieremaBoyzProgramming/bbpPairings/releases
2. **JaVaFo is not a good dependency.** It is a Java jar by Roberto Ricca with no formal license file. Its own terms say "free of charge" with conditions, which is not an OSI license. Its latest version (2.2) is from September 2018. It implements the older Dutch rules. Source: https://www.rrweb.org/javafo/JaVaFo.htm
3. **No maintained, permissively licensed pure C# Dutch engine was found.** The only .NET package found wraps the bbpPairings executable (Sandberg.Chess.TRF), and it shows no license on NuGet. Source: https://www.nuget.org/packages/Sandberg.Chess.TRF
4. **Permissive Dutch engines exist in other languages** (Go, TypeScript) that could be ported to C#: gnutterts/chesspairing (Apache-2.0) and @echecs/swiss (MIT). Both are golden-tested against bbpPairings and/or JaVaFo. Sources: https://github.com/gnutterts/chesspairing and https://github.com/echecsjs/swiss
5. **No official FIDE Dutch test-case file was found for download.** The handbook text for C.04.3 does not mention test cases or a free checker. Source: https://handbook.fide.com/chapter/C0403202602
6. **Recommendation:** for this weekend's ~20-player event, shell out to the bbpPairings binary from the backend (Docker sidecar or bundled binary), with a thin C# TRF writer/reader. Use it as the differential oracle for any later in-house C# engine. See section 5.

## 2. Comparison table

| Candidate | Language | License (verified how) | Latest release / activity | Dutch rules version | FIDE status (verified?) | Correctness evidence | .NET integration effort |
|---|---|---|---|---|---|---|---|
| **bbpPairings** (BieremaBoyzProgramming) | C++ CLI | **Apache-2.0**. LICENSE.txt: "Copyright 2016-2026 Jeremy Bierema" and "released under the Apache License, Version 2.0." Source: https://github.com/BieremaBoyzProgramming/bbpPairings/blob/master/LICENSE.txt | v6.0.0 "Switch to 2025 Dutch rules (effective date in 2026)." Also v5.0.1 fixed Burstein; v5.0.0 changed GPL to Apache 2.0. Release year not visible in cached page. Source: https://github.com/BieremaBoyzProgramming/bbpPairings/releases | 2025 rules, effective 2026 (per v6.0.0 release notes and README) | Third-party claims only: a SwissSys manual says the Dutch engine is "FIDE-endorsed" (https://docs.chessroster.com/swisssys/app-docs/user-guide/pairings/bbppairings-engine/ does NOT say this; it says "The ruleset choice described here does not imply a new FIDE endorsement."). FIDE endorsed-program list not readable (see section 4). **UNVERIFIED** as FIDE-endorsed by FIDE itself. | Its own repo tests are used for cross-validation by gnutterts/chesspairing (https://github.com/gnutterts/chesspairing). The README says "It attempts to implement rules specified in the FIDE handbook." Burstein is NOT FIDE-endorsed per README. | Shell out. Write TRF-2026 input and parse output. Needs a Linux build (see section 5). |
| **JaVaFo** (Roberto Ricca, rrweb.org) | Java (jar), needs Java 7+ | **No license file. Terms on page:** "free of charge"; for commercial products "mention rrweb.org/javafo ... and drop a note to the author." Not an OSI license. Source: https://www.rrweb.org/javafo/JaVaFo.htm. Third-party projects call it "proprietary freeware" (secondhand; tessechess/core README: https://github.com/tessechess/core). | Version 2.2, first released 15 Sept 2018 (source above). A search snippet says it has not been updated since 1 Feb 2026 and will be removed (**UNVERIFIED**, secondhand). | Page describes "the 2016 Dutch rules rewording" and "FIDE (Dutch) System" implementation. Does not claim the 2025/2026 rules. | Page does not claim JaVaFo itself is FIDE-approved; says it is "the pairing engine of a few" FIDE Endorsed Programs (source above). | Used as golden reference for chesspairing (7 scenarios). Source: https://github.com/gnutterts/chesspairing | JVM dependency, jar download from rrweb.org. Legally murky. Not recommended. |
| **Sandberg.Chess.TRF** (NuGet) | C# (.NET Standard 2.0/2.1) | **Not shown.** NuGet page shows no license expression or URL. Source: https://www.nuget.org/packages/Sandberg.Chess.TRF | v1.2.1, last updated 2/9/2024, ~1.2K total downloads. Project URL https://chess.stian.net/ | Dutch and Burstein via bbpPairings executable | Wrapper only, not an engine | Inherits bbpPairings behavior | Lowest friction for C#, but **unlicensed** and tiny. Use as a reference for TRF I/O, not as a dependency. |
| **chesspairing** (gnutterts) | Go | **Apache-2.0** ("Licensed under the Apache License, Version 2.0"). Source: https://github.com/gnutterts/chesspairing | 195 commits; no release or last-commit date visible on cached page | Dutch C.04.3 plus Burstein, Dubov, Lim, Double-Swiss, Team, Keizer, round-robin. Claims "all six FIDE-approved Swiss pairing systems." | Implements the systems; not a FIDE endorsement | Golden tests: 7 JaVaFo 2.2 scenarios; a stored Dutch corpus compared against bbpPairings 6.0.0 (source above) | Port source (Apache-2.0 permits it, keep notice). Go is not callable directly from .NET without a CLI. Strong candidate for porting logic + test corpus. |
| **@echecs/swiss** (echecsjs) | TypeScript (npm) | **MIT** (sidebar and README; LICENSE text not fetched). Source: https://github.com/echecsjs/swiss | 302 commits; no release shown | C.04.3 Dutch, C.04.4.1 Dubov, C.04.4.2 Burstein, C.04.4.3 Lim, C.04.5, C.04.6 | Says "Six FIDE-approved pairing systems are supported" (README) | Not verified in this research | Port source (MIT). Could also run via Node CLI in Docker. |
| **caissify-pairings** (PyPI) | Python | **UNVERIFIED** (search snippet reports MIT; PyPI page failed to load: https://pypi.org/project/caissify-pairings/) | Many versions 0.1.0–0.4.8 in search index | Dutch engine, "cross-validated against the FIDE-endorsed reference bbpPairings to full A.7 conformance" (per search snippet, **UNVERIFIED**) | Authors state not yet FIDE-endorsed (per search snippet, UNVERIFIED) | UNVERIFIED | Python CLI possible. Lower priority. |
| **swissdutch** (PyPI) | Python | **UNVERIFIED** (page failed to load: https://pypi.org/project/swissdutch/) | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | Not evaluated further |
| **pairforge** (lucasjansportbrewcold) | JavaScript | **None stated** (no LICENSE file). Source: https://github.com/lucasjansportbrewcold/pairforge | No release; 19 commits | Targets "FIDE Handbook C.04.3, regels van 2017" (2017 rules) | None | Claims byte-for-byte match with JaVaFo 2.2 | Do not use: no license, old rules. |
| **tessechess/core** | TypeScript | **Apache-2.0** ("Core is released under the Apache License 2.0"). Source: https://github.com/tessechess/core | 65 commits; no release shown | No native Swiss. Shells out to bbpPairings or JaVaFo. | n/a | n/a | Useful reference for a shell-out design with TRF. Round-robin only natively. |
| **EloSwiss** (smacken) | .NET (C#) | License file exists; type not shown (**UNVERIFIED** which). Source: https://github.com/smacken/EloSwiss | 178 commits; no release | Not Dutch; a rating-based head-to-head ladder with playoffs | None | None | Not a Dutch engine. Not useful for this purpose. |
| **JavaPairing** (SourceForge) | Java | GPLv3 per search snippet (**UNVERIFIED**; https://sourceforge.net/projects/javapairing/) | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | Not recommended: GPL and Java. |
| **Swiss-Manager / Vega / Tornelo / UTU** | Commercial/closed | Closed-source commercial products (not verified here) | n/a | Use JaVaFo as Dutch engine per FIDE endorsed list (per search snippet; **UNVERIFIED** against the list itself) | Endorsed as programs, not engines | n/a | Not usable as libraries. Out of scope for a library. |

## 3. Test cases and FIDE documents

- **Current Dutch rules:** C.04.3 applied from 1 February 2026, approved by the Council on 28/10/2025. Source: https://handbook.fide.com/chapter/C0403202602. The earlier version (applied 1 July 2025) is at https://handbook.fide.com/chapter/C0403202507.
- **C.04.4 (other systems):** the handbook lists C.04.4 subsections for Dubov, Burstein, and Lim, with versions effective 1 February 2026. Source: https://handbook.fide.com/chapter/OtherApprovedPairingSystems202602 (navigation only). The FIDE summary of the 2025 Dutch update credits Roberto Ricca and the SPP Department. Source: https://www.fide.com/news/3022
- **Deprecation of other systems:** a search snippet says C.04.4 use is "deprecated unless a FIDE-endorsed program with a free pairing checker exists" (**UNVERIFIED**; text not seen on the fetched page).
- **Test cases:** no downloadable FIDE Dutch test-case file was found. The SPP site has an "FIDE Dutch extras" page and "Pairing Guidelines for Programmers" (https://spp.fide.com/fide-dutch-extras/, **not fetched**; the site returned a maintenance notice during this research at https://spp.fide.com/?p=135). Check that page directly for test material.
- **Worked example:** Mario Held, "Mastering the Dutch 2026" (https://tec.fide.com/wp-content/uploads/2026/07/Mastering_the_Dutch_2026.pdf). Useful as a hand-checked example for an integration test, not a test suite. Not fetched in full during this research.
- **FIDE endorsed programs list:** the official C04Annex3 EPLIST PDF (https://www.fide.com/FIDE/handbook/C04Annex3_EPLIST.pdf) could not be read (compressed PDF, text not extracted). **FIDE-endorsement status of bbpPairings and JaVaFo is therefore UNVERIFIED against FIDE's own list.** Some third-party sources say bbpPairings is the "FIDE-endorsed reference" and that JaVaFo is "the pairing engine of a few" endorsed programs (https://www.rrweb.org/javafo/JaVaFo.htm).

## 4. Name correction

The research brief named "Roberto Dominguez" as JaVaFo's author. Every source found names **Roberto Ricca** (rrweb.org, FIDE SPPC secretary). Source: https://www.rrweb.org/javafo/JaVaFo.htm

## 5. Integration options

| Option | What it means | Docker | License risk | Effort | Verdict |
|---|---|---|---|---|---|
| **A. Shell out to bbpPairings CLI** | Backend writes TRF-2026 file, runs `bbpPairings` binary, parses output | Easy: build the C++ engine in a container image | Low (Apache-2.0; keep LICENSE and NOTICE) | Low to medium: TRF writer and parser, process call | **Recommended for this weekend** |
| **B. Port a permissive engine to C#** | Port chesspairing (Go, Apache-2.0) or @echecs/swiss (TS, MIT) logic | Pure .NET, no extra container | Low, with attribution | High: Dutch matching (blossom/weights) is non-trivial; must be validated | Later, after A is working |
| **C. Write our own C# engine from the rules** | Implement C.04.3 from scratch | Pure .NET | None | Highest; correctness risk before an event | Not for this weekend. Use bbpPairings as oracle for differential tests |
| **D. JNI or JVM call to JaVaFo** | Call the Java jar from .NET | Needs JRE in image | Unclear license; old rules | Medium | Reject |
| **E. Sandberg.Chess.TRF NuGet** | Reuse wrapper | Same as A | Unlicensed on NuGet | Low | Use only as a reference, not a dependency |

Notes for option A:
- bbpPairings is documented as a Windows-bundled engine in SwissSys; a Linux build from the GitHub source was **not verified**. Check the upstream build instructions before committing to a Docker image.
- The TRF format version is important: bbpPairings v6.0.0 release notes say it adds "initial support for TRF-2026" (https://github.com/BieremaBoyzProgramming/bbpPairings/releases).

## 6. Recommendation

1. **Use bbpPairings v6.0.0 (Apache-2.0) as a CLI sidecar for this weekend's Swiss event.** Build it in a Docker image, and have the ASP.NET backend write a TRF file, invoke the binary, and parse its output. Keep the Apache-2.0 LICENSE and NOTICE in the image.
2. **Do not use JaVaFo** (no OSI license, Java dependency, 2018 release, 2016-era rules).
3. **Do not depend on Sandberg.Chess.TRF** (no license on NuGet, very few downloads). Write a small TRF reader/writer in C# instead, using the TRF spec and Sandberg's code only as a reference.
4. **Before relying on the result for real pairings, verify:**
   - the bbpPairings FIDE endorsement claim against the official endorsed list (EPLIST PDF, or spp.fide.com once it is back up);
   - the Linux build;
   - the 2026 Dutch rule set choice (the SwissSys docs describe "FIDE 2026+" vs "pre-2026" rulesets, which matters for tiebreak and acceleration rules).
5. **Later:** if an in-house C# engine is wanted for self-hosting without a binary, port chesspairing (Apache-2.0) and use bbpPairings as the differential oracle on a large random corpus.

## Sources

- bbpPairings repo: https://github.com/BieremaBoyzProgramming/bbpPairings
- bbpPairings LICENSE.txt: https://github.com/BieremaBoyzProgramming/bbpPairings/blob/master/LICENSE.txt
- bbpPairings releases: https://github.com/BieremaBoyzProgramming/bbpPairings/releases
- JaVaFo page: https://www.rrweb.org/javafo/JaVaFo.htm
- Sandberg.Chess.TRF NuGet: https://www.nuget.org/packages/Sandberg.Chess.TRF
- chesspairing (Go): https://github.com/gnutterts/chesspairing
- @echecs/swiss: https://github.com/echecsjs/swiss
- pairforge: https://github.com/lucasjansportbrewcold/pairforge
- tessechess/core: https://github.com/tessechess/core
- EloSwiss: https://github.com/smacken/EloSwiss
- SwissSys bbpPairings docs: https://docs.chessroster.com/swisssys/app-docs/user-guide/pairings/bbppairings-engine/
- FIDE C.04.3 (Feb 2026): https://handbook.fide.com/chapter/C0403202602
- FIDE C.04.4 navigation: https://handbook.fide.com/chapter/OtherApprovedPairingSystems202602
- FIDE 2025 Dutch update news: https://www.fide.com/news/3022
- FIDE endorsed list (unreadable): https://www.fide.com/FIDE/handbook/C04Annex3_EPLIST.pdf
- Mastering the Dutch 2026: https://tec.fide.com/wp-content/uploads/2026/07/Mastering_the_Dutch_2026.pdf
