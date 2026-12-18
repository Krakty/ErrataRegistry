<!-- SPDX-License-Identifier: MIT -->
# Errata Registry

A public index of Haiku and HaikuPorts bug reports, fixes and regression tests in [Errata](https://github.com/Krakty/Errata) and [Errata Ports](https://github.com/Krakty/ErrataPorts), the development forks of RenkuOS and RenkuOSPorts.

**[Browse tickets](issues.csv) · [Browse published changes](fixes.csv) · [Read development reports](reports/) · [First report](reports/2026-12-17.md)**

## Start with the evidence

| What went wrong | What changed | Recorded result |
|---|---|---|
| BFS repair freed blocks belonging to its own log | [Account for allocations during repair](https://github.com/Krakty/Errata/commit/1141828e68) | Seven missing allocations per round became zero in three rounds. |
| A package download exhausted its destination | [Check space before writing](https://github.com/Krakty/Errata/commit/770ed61b0f) | A 200 MiB download was refused on a 64 MiB volume. A 1 MiB download succeeded. |
| PDFWriter unloaded while its dialogs were still open | [Close child windows with their parent](https://github.com/Krakty/ErrataPorts/commit/12dae4be7) | All three failing close sequences passed in the build environment and after installation. |

## Look up a ticket

Open the CSV and use GitHub’s table filter. Search for a stable ID, a keyword, or a topic branch. Follow the commit link for the patch and its history. Some topics end in a test or licence update, so the implementation may be one or more commits earlier.

| Prefix | Source | Entries in the 17 December 2026 snapshot |
|---|---|---:|
| H- | [Haiku Trac](https://dev.haiku-os.org/) | 3,990 |
| P- | [HaikuPorts issues](https://github.com/haikuports/haikuports/issues) | 455 |
| E- | Errata investigations | 7 |

The prefix matters. [H-13800](https://dev.haiku-os.org/ticket/13800) concerns Debugger memory use. [P-13800](https://github.com/haikuports/haikuports/issues/13800) led to the [address selection fix](https://github.com/Krakty/Errata/commit/a453044ff5) in the operating system.

## What the counts mean

The initial snapshot contains 347 Source and 58 Ports topics reachable from the published integration heads. Several branches can address one ticket. A test can cover several tickets. Some entries are feature requests or reports we could not reproduce.

**Evidence recorded** means a triage or test record exists. **Fix integrated** requires a reviewed change. In the topic table, **record** identifies a documented association, **test reference** points to a test topic and **branch name only** is an inference. Blank fields indicate missing information. An upstream maintainer decides when an upstream ticket closes.

The [daily report](.github/workflows/daily.yml) compares the public integration heads with the previous report. It runs at 14:17 UTC and skips unchanged days. The reviewed CSV snapshot is dated independently. Reports link to published commits and distinguish recorded results from tests that still need to run.

## Attribution

Ticket titles and identifiers come from the linked upstream trackers. The snapshot omits comments, attachments, raw logs, machine details and unpublished branches. Individual source files and packages retain their own terms. See [Errata licensing](https://github.com/Krakty/Errata/blob/renkuos/integration/License.md) and [Errata Ports licensing](https://github.com/Krakty/ErrataPorts/blob/ports/integration/LICENSE.md). The MIT licence in this repository covers the original tooling and documentation.
