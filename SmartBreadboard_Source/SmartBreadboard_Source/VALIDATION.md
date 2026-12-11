# Validation — RLC update, 10 November 2026

## Current release

- Inspected the existing project and ran all 13 baseline tests before editing; all passed.
- Added generic SI-base component values, independent R/C/L references, capacitor
  and inductor placement/editing, type-specific units and symbols. Only jumpers
  merge nets. The Selected line includes reference, value and both physical holes.
- **21 automated tests pass**, including the original 13, the exact 1 kΩ A5–A10 /
  100 nF B10–B15 / 10 mH C10–C15 acceptance example, move to F15, E15–G15
  reconnection/removal, 220 nF edit without geometry changes, shorts, cancellation,
  occupied holes, independent references, mixed disconnected sections and fallback.
- Unit-change tests check each supported scale, including 100 nF = 0.1 µF and
  10 mH = 0.01 H, without implicitly changing the stored component.
- The six Qt GUI tests also passed with `QT_QPA_PLATFORM=windows`, using native
  Windows widgets and QTest mouse events at 1280 × 720.
- Inspected the generated screenshots: `artifacts/rlc-connected-1280x720.png`,
  `rlc-open-leg-1280x720.png`, and the capacitor/inductor shorted examples. The coil,
  two-plate capacitor, junctions, selection and addresses are readable.
- Ran `python -m tests.native_smoke` through the real app entry point and styling.
  Qt reported a visible native Windows window at 1280 × 720 with three symbols and
  selection `C1 · 100 nF · B10–B15`. Inspected `artifacts/rlc-native-styled.png`.
- Rebuilt the one-folder Windows x64 executable and replaced the portable ZIP.
  ZIP integrity passed and the Windows Qt platform plugin is present.
  A transient file lock interrupted the first ZIP attempt; retry succeeded.
- Initially the desktop helper failed with `Node runtime not found`. On the later
  10 November retry, PC control worked. Launched the packaged EXE through the
  desktop helper and verified its RLC title and actual mouse/keyboard interactions.
- Built the exact R1 1 kΩ A5–A10, C1 100 nF B10–B15, L1 10 mH C10–C15 example
  through the packaged UI. Visually confirmed the series/parallel topology, symbols,
  labels, junction, selection highlighting and physical addresses.
- Moved L1 C15 to F15: L1 remained visible with its C10 connection preserved.
  Added E15–G15 and observed reconnection; deleted the jumper and observed separation.
- Edited C1 to 220 nF: its label changed without moving schematic geometry.
  Changed display units to µF and observed 0.22 with the placed value unchanged.
  Changed L1 from mH to H and observed 0.01 H, still labelled 10 mH on the schematic.
- Attempted to move C1 onto occupied A10: rejected, original placement preserved.
  Escape cancelled the move. Moved its B15 terminal to D10 and verified the SHORTED
  warning and visible bypass, then restored B15. Finally restored L1 to C15.
  Left the packaged app open with R1 1 kΩ, C1 220 nF and L1 10 mH in the connected circuit.

Current ZIP: `dist/SmartBreadboard-Windows-x64.zip`, 44,400,539 bytes.
SHA-256: `CC98946CC0EE514BE4B71B2927030CF3EE765FDD50A61A34C9E658A7A17867CD`.
The build script now tests, builds and creates this ZIP in one command.

Remaining checks: actual laptop display scaling/clean-machine portability and
physical ESP32 hardware. No Save/Open,
replay, simulation, waveform plots or communication were added.

## Previous release validation — 9 November 2026

The following records the original resistor/jumper release, not the current ZIP.

Environment: Windows 11 x64 (10.0.26200), Python 3.12.14, PySide6 6.8.3,
PyInstaller 6.12.0. The workspace was empty before implementation.

## Automated checks completed

` .\.venv\Scripts\python.exe -m unittest discover -s tests -v `

**13 tests passed.** Includes:

- Exact A: series strip connection, move across centre gap, E10–G10 jumper,
  jumper removal. Also exercised with Qt mouse events and editing buttons.
- Exact B: separate parallel branches, value edit, unchanged geometry and refs.
- Exact C: continuous independent rails, redundant positive-rail jumper paths,
  remove each in turn, negatives stay independent.
- Exact D: occupied hole rejection, same-hole rejection, cancel placement,
  cancel/invalid move preserving original, shorted resistor, deletion.
- All 420 addresses; every row's strip/gap rule; configurable rows and rail break;
  finite positive values; indirect resistor paths never merge nets; stable IDs.
- Branch junction and complex graph fallback; drawn conductors do not merge
  different model nets in chain, parallel, star, cyclic and shorted examples.
- Real Qt mouse events in the offscreen platform at 1280 × 720 client area.
  Every hole lies within the fitted viewport. Both views update after edits.

## Visual and native checks completed

- Inspected rendered parallel, branch and shorted diagrams in `artifacts/`.
  Fixed a fallback-note overlap and moved shorted-net labels clear of bypass wires.
- The Windows offscreen plugin initially rendered missing-font squares; explicitly
  registering the installed Segoe UI font in the test harness fixed screenshots.
  The normal native application renders system fonts correctly without this workaround.
- Launched the source app on the Windows desktop, used native mouse clicks to
  place R1 A5–A10 and R2 C5–C10, and visually verified pending-hole highlighting,
  single-resistor output, parallel branches, labels and selection highlighting.
- Built the final one-folder package successfully. Warnings were optional POSIX
  modules and Python import internals; no missing required Qt dependency was reported.
- Verified bundled `_internal/PySide6/plugins/platforms/qwindows.dll`.
- Launched `dist/SmartBreadboard/SmartBreadboard.exe` as a visible native window.
  Verified empty startup, resistor mode, native two-click placement of R1 A5–A10,
  and its labelled 10 kΩ schematic output. Left the packaged window open.
  The first launch inherited an explicitly
  hidden launcher setting; relaunching normally displayed the app correctly.

Package: `dist/SmartBreadboard-Windows-x64.zip`, 44,399,704 bytes.
Uncompressed folder: approximately 114 MB. Zip SHA-256:
`C982BCEE966B2F860C7F484C67DFD6C552192BADEB4E2A17A373A1128FF3F0C4`.

## Still to check on the laptop

Extract the complete zip on the actual Windows x64 laptop and launch the EXE.
Check display scaling, mouse/trackpad comfort, zoom and the full demo sequence.
This PC already has development runtimes, so a clean-machine dependency test has
not been performed. The native desktop walkthrough covered placement/parallel;
the complete editing/rail cases were automated, not each manually repeated in
the packaged app. ARM Windows and touch input have not been tested.

Known scope limits: no project saving, simulation, hardware recognition or serial
communication. Complex graph layouts deliberately use matching net labels instead
of fully routed wiring. Very dense physical placements can visually overlap;
the Selected dropdown remains available to choose each component reliably.
