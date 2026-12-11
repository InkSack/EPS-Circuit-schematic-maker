# Smart Breadboard — RLC EPS prototype

Native Python/PySide6 Windows app for Alex's University of Surrey EPS project.
Starts empty and works offline. Build a circuit on the breadboard; the schematic
is generated output. No ESP32, simulation, voltage source or ground is assumed.

## Run in VS Code (PowerShell)

Open this folder, then run:

```powershell
.\.venv\Scripts\python.exe -m smartbreadboard
```

The prepared environment is local to this PC. On a fresh development PC, install
64-bit Python 3.12, open this folder in VS Code, then:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m smartbreadboard
```

No activation or execution-policy change is needed. VS Code's supplied launch
configuration also runs the module with this interpreter (Python/debugpy extension required).

## Controls

- **Resistor:** choose value and Ω/kΩ/MΩ, then click two free holes.
- **Capacitor:** choose pF/nF/µF/F, then two free holes (non-polarised).
- **Inductor:** choose µH/mH/H, then two free holes.
- **Jumper:** click two free holes. Insulated crossings never connect.
- **Select:** click a lead/body or use the Selected list if items overlap.
- Selecting R/C/L loads its value and units into the editor. The Selected line
  shows its reference, value and both physical addresses, e.g. `C1 · 100 nF · B10–B15`.
- Enter a value and **Apply to selected** to edit it. Each placement type remembers
  its own draft value. Applying a value is disabled when the selected type differs
  from the value editor's type. Unit changes convert the number, not the quantity:
  100 nF becomes 0.1 µF; 10 mH becomes 0.01 H. They do not edit a placed component
  until Apply is clicked. Values are stored in ohms, farads or henries.
- **Move A/B:** click the new hole; the old position stays until a valid click.
- **Escape:** cancel an unfinished placement or move. **Delete:** remove selection.
- Hover a hole to highlight its built-in strip; the bottom bar names its net.
- **Fit**, **+**, **−**, Ctrl+wheel and scrollbars are available in both panes.
  Drag the divider to allocate more room to either view.
- **New board** clears the session after confirmation. This release does not save
  projects; placements exist only while the app is open.

## Board and schematic assumptions

30 rows, A–E and F–J separate in each row. Four continuous, independent rails.
Rail addresses are `L+1`, `L-1`, `R+1`, `R-1` through row 30. The +/− labels
are labels only. One lead per physical hole; bodies and wire crossings are insulated.

Node labels such as `L05` mean a net rooted in the left strip of row 5, and
`L+:0` means the first left positive rail segment. Jumpers merge nets;
resistors, capacitors and inductors never do. This displays physical connectivity,
not DC equivalents or simulation. Open circles identify terminals and solid dots mark branches.
Parallel R/C/L components get separate branches; shorted components have a visible bypass.
Resistors use zigzags, capacitors two plates and inductors coils. On the breadboard,
their bodies are respectively tan rectangles, blue discs and purple windings.
Chains and simple stars use orthogonal wiring. Complex graphs use separate
symbols with explicit matching net labels, stated above the diagram, so no
crossing can imply a false connection. Value changes do not change geometry.
Large circuits may require zoom/scroll and topology edits can rearrange the layout.

## Tests and portable build

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m PyInstaller --clean --noconfirm SmartBreadboard.spec
```

Or run `powershell -ExecutionPolicy Bypass -File .\build.ps1` to test, build and ZIP.
Pinned versions are in `requirements-dev.txt` and `requirements.txt`.
The spec explicitly includes `qwindows.dll`; PyInstaller's Qt hooks collect the
other required DLLs and plugins. No external images or fonts are required.

Output: `dist\SmartBreadboard\SmartBreadboard.exe` and, with `build.ps1`,
`dist\SmartBreadboard-Windows-x64.zip`. Copy the **whole**
`dist\SmartBreadboard` folder including `_internal`, extract it on the laptop,
and double-click the EXE. Python and VS Code are not needed on the target.
Build on Windows x64 for Windows x64; check on the actual laptop before the demo.
This unsigned prototype has not been tested on a clean laptop or ARM Windows.

## Two-minute demonstration

1. Place R1 = 1 kΩ, A5–A10; C1 = 100 nF, B10–B15; L1 = 10 mH, C10–C15.
   Show R1 in series with the parallel capacitor/inductor branches.
2. Select L1, move B/C15 to F15. L1 stays connected at C10; its other end is separate.
3. Place a jumper E15–G15 to restore the parallel branch; select/delete it to open again.
4. Select C1 and apply 220 nF. Only the value label changes, with geometry preserved.
5. Optionally place a capacitor or inductor A20–C20 to show its shorted warning/bypass.

## Code map and future hardware boundary

- `model.py`: immutable placement records, board definition, transactional editing,
  and full union-find net rebuild. `BoardLayout(rows=..., rail_breaks=...)` is the
  single source for layout/connectivity; e.g. `(("L+", (15,)),)` breaks that rail after row 15.
  `Component.value` is the SI base value; `Circuit.place(kind, a, b, value)` supports
  resistor/capacitor/inductor/jumper. The original resistor `ohms=` placement keyword
  and resistor `.ohms` read property remain available for compatibility.
- `schematic.py`: topology-to-diagram layout, independent of Qt.
- `views.py`: breadboard and schematic QGraphicsView renderers.
- `app.py`: controls and model operations.
- `tests/`: original acceptance cases A–D, mixed RLC acceptance, units and Qt mouse tests.

Confirmed hardware placements can call `Circuit.place`, `move`, `set_value` and
`remove`, then refresh the UI on the Qt thread. A resistance measured between
nodes may be an indirect path: it must never be passed off as a confirmed single
component placement. No serial protocol or automatic recognition is designed here.

See `VALIDATION.md` for what was actually run on this PC.
