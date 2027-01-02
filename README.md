<div align="center">

# SanPyCADM

**SanPyCAD and SanPyCAD Brep in one app: code-first modeling with real B-rep solids, the full ocad library, and mesh speed where you want it.**

[![Download](https://img.shields.io/github/v/release/sprabhakar2006/sanpycadm?label=download&color=2ea44f)](https://github.com/sprabhakar2006/sanpycadm/releases/latest)
![Platforms](https://img.shields.io/badge/platform-macOS%20(Apple%20Silicon)%20%7C%20Windows-0a7bbb)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Video tutorials](https://img.shields.io/badge/YouTube-video%20tutorials-red?logo=youtube&logoColor=white)](https://www.youtube.com/@sanjeevprabhakar3837/videos)

[Download](#download) · [First model](#your-first-model) · [Examples](#examples-and-video-tutorials) · [B-rep or mesh](#choose-per-shape-b-rep-or-mesh) · [Features](#features) · [SanPyCAD](https://github.com/sprabhakar2006/SanPyCAD) · [SanPyCAD Brep](https://github.com/sprabhakar2006/sanpycad-brep)

<img src="docs/screenshot-project6.png" width="820" alt="SanPyCADM: the SanPyCADM Project6 script on the left, the finished flanged ball-valve body rendered live on the right">

<sub>SanPyCADM Project6, a flanged ball-valve body: script on the left, live 3D result on the right.</sub>

</div>

---

SanPyCADM is a desktop app for building 3D models with code. Type a script on the left, press **Render**, and the solid appears on the right. It combines the **ocad** geometry library from [SanPyCAD](https://github.com/sprabhakar2006/SanPyCAD) (600+ functions for sweeps, offsets, lofts, B-splines, hulls and more) with the exact B-rep kernel of [SanPyCAD Brep](https://github.com/sprabhakar2006/sanpycad-brep), so you no longer move shapes between two apps.

Shapes that can be exact solids **become exact solids automatically**: real fillets and chamfers, picking edges and faces, STEP export. When an exact result is impractical, such as a 20-turn thread, switch that one shape to a mesh and the boolean finishes in a fraction of a second.

It is a single download. Python, every library, the editor and the 3D viewer are inside, and it runs fully offline.

## Download

| Platform | Download | Open it |
|---|---|---|
| macOS (Apple Silicon) | [**SanPyCADM-mac-arm64.zip**](https://github.com/sprabhakar2006/sanpycadm/releases/latest/download/SanPyCADM-mac-arm64.zip) | unzip, double-click `SanPyCADM.app` |
| Windows 10/11 (x64) | [**SanPyCADM-win-x64.zip**](https://github.com/sprabhakar2006/sanpycadm/releases/latest/download/SanPyCADM-win-x64.zip) | unzip, open the folder, double-click `SanPyCADM.exe` |

All builds are on the [releases page](https://github.com/sprabhakar2006/sanpycadm/releases). The [Installing SanPyCADM](https://youtu.be/7fmilrXpGyI) video walks through it.

> **First launch.** The app isn't signed by Apple or Microsoft yet, so the first launch shows a warning.
> **macOS:** right-click `SanPyCADM.app` → **Open** → **Open** (once only).
> **Windows:** on the SmartScreen banner, click **More info** → **Run anyway**.

> **Intel Mac or Linux?** There's no prebuilt bundle yet; [run it from source](#run-from-source) instead.

## Your first model

Open the app and press **Render** (or <kbd>Ctrl</kbd>/<kbd>Cmd</kbd>+<kbd>Enter</kbd>) on this script:

```python
a = cube([30, 30, 10], center=True)
b = cylinder(r=8, h=40, center=True)
show(difference(a, b))
```

Both shapes are exact B-rep solids, so you can now click **Pick Edges/Faces**, select the edges of the hole and fillet them.

Now a real part. Choose **SanPyCADM Project5** from the **Examples** dropdown (one of 42, see [Examples](#examples-and-video-tutorials)): a multi-part housing built from sketched profiles, swept and extruded bodies, bolt holes and bosses, then finished with `fillet()` and offset fillets. Each stage is a few lines of script:

```python
s9  = difference(union([swp(s6), swp(s7)]), swp(s8), swp(c1))   # body with cut-outs
s25 = union([s3, s24])                                           # join the parts
e1  = [s25.edges()[i] for i in [29, 28]]                         # edges picked in the viewer
s25 = fillet(s25, e1, 1)
show(s25)
```

While a script runs, the line being executed is highlighted in the editor, so you can see where a slow step is. Press **Pause** to stop before the next line, edit the code, then **Resume** from that line; everything computed so far stays in memory.

## Choose per shape: B-rep or mesh

| Use | When |
|---|---|
| `swp(x)` | You need an exact B-rep: fillets, chamfers, edge and face picking, STEP export. |
| `as_mesh(x)` | You want speed: long swept solids, threads, springs. Booleans run on [manifold3d](https://github.com/elalish/manifold) and the result is flat-shaded, as in SanPyCAD. |

SanPyCADM never switches to a mesh behind your back: shapes stay exact B-rep unless you write `as_mesh()`, and `difference()` uses the mesh boolean only when an operand is a mesh. If an exact operation fails or is slow, the console says so, and you can tweak the model:

- **Fewer slices.** `swp(x, slices=60)` keeps the 60 most important sections of a long sweep (spread out, with extra where the shape changes fast), which often turns a failing or very slow build or cut into a quick, valid one. `slices=0` keeps every section.
- **Flat-faced solid.** `swp(x, faceted=True)` builds the solid from flat triangle faces, which OpenCASCADE reads in seconds. It is still a B-rep, but not a smooth surface.
- **Mesh for that shape.** `as_mesh(x)` on both operands runs the fast mesh boolean.

## Examples and video tutorials

The **Examples** dropdown in the toolbar loads **43 ready-made models**. Most come with the 2D sketches they were built from, so you can render one and then read how it was built:

| Example | What it shows |
|---|---|
| `drill` | A twisted drill bit from `p_line3d(helix(...))` |
| `3d_knot` | A closed 3D knot: a `helix()` wave wrapped around a circle with `extrude_wave2path()`, drawn as a round tube with `p_line3d(path, d, 1)` |
| `cup` | A turned cup: `prism()`, `split()` and offset lines |
| `hollow_cylinder_with_star` | `solid_line_vector()` extrusions, plane cuts and a star cut-out |
| `split_demo` | Cutting a solid with `split(..., keep="top")` |
| `wavy_box` | A wavy-walled box: a `sinewave()` surface wrapped around a rounded path with `wrap_surface_around_path`, offset to a shell, split by a plane and filleted |
| `hook` | A hook from a split sphere with sketched cuts, `fillet()` and `fillet_smooth()` round the lip, then `resize_solid()` to the final size |
| `SanPyCADM Project3` | A plate with a pocket and a pattern of sketched holes, with `fillet()` and `chamfer()` on picked edge lists |
| `SanPyCADM Project5` | A multi-part housing: swept body, bolt holes, bosses, `fillet()` and offset fillets, built step by step |
| `SanPyCADM Project6` | A flanged ball-valve body: a spherical shell with three bolted flanges built from sketched profiles, extruded on their sketch planes, joined with `union`/`difference`, then rounded with `fillet()` and finished with `chamfer()` |
| `SanPyCADM Project7` | A flat plate from one sketched outline (`clean_profile()`) with sketched holes |
| `SanPyCADM Project8` | Two stacked extrusions with a pattern of sketched holes |
| `SanPyCADM Project9` | A swept multi-body bracket: `sweep_sec2path` sections joined with `swp` and `union`, its edges rounded with `fillet()`, `fillet_ball()` and `fillet_variable()` before the slots and holes are cut with `difference` |
| `SanPyCADM Project10` | A multi-body part: unions of extruded sketches, many sketched cut-outs and pockets, then `fillet()` and `chamfer()` on picked edge lists |
| `SanPyCADM Project11` | A bent, split and filleted bracket: `split()` with a plane, a `surface_line_vector` arm joined by `union`, large `fillet()` radii, then rows of sketched slots cut with `difference` |
| `SanPyCADM Project12` | A pipe fitting: a cylinder joined to a swept branch and a flange with `union`, bores cut with `cylinder` and `difference`, and the junction blended with `fillet_variable()` on picked edges |
| `SanPyCADM Project13` | A woven lamp shade: 20 tapered strands swept along a `bezier()` curve with `swp()`, rotated around the axis and mirrored to cross, on a ring base. Pure script, no sketches; change `n` and `t` to restyle it |
| `SanPyCADM Project14` | A hollow knob: a `prism()` body with three sketched cut-outs, rounded with `fillet()` and `fillet_variable()`, then one face removed and the rest thickened into a 1 mm wall (`shell_from_faces` + `thicken_shell`) |
| `SanPyCADM Project15` | An extruded plate with sketched holes, a second plate on a side face (`surface_line_vector`) and a pipe swept along a path (`sweep_sec2path`), bored out with `difference` |
| `SanPyCADM Project16` | A block with two sketched slots, and a lug built on a side plane with sketched holes and a `cylinder` cut-out, joined with `union` |
| `SanPyCADM Project17` | A plate with a raised block whose top is trimmed by a curved surface (`surface_from_4_lines` + `split`), filleted on picked edges, with sketched pockets cut in |
| `SanPyCADM Project18` | A curved clip: a sketched section wrapped around a bent path with `wrap_around`, given a 2 mm wall (`surface_offset` + `solid_from_2surfaces`), cut by sketched profiles with `extrude_on_plane`, then rounded with `fillet()` and `fillet_variable()` |
| `bracket_arm` | A bracket arm from one T-section swept along one path, with sketched cuts on its faces and `fillet()` on picked edges |
| `pipe_elbow` | A 45-degree flanged pipe elbow: a circle swept along a sketched path, two bolted flanges, a bore, and fillets at the flange roots |
| `pipe_junction` | A pipe junction with a bottom flange, a curved branch to a top flange and side lugs, all from sketches, finished with `fillet_variable()`, `fillet()` and `chamfer()` |
| `mobile_stand` | A phone stand: one sketched side profile extruded across, cut by sketched profiles on its faces, then filleted |
| `car_seat` | A moulded car seat from freeform surfaces: a shell stitched from fitted surfaces, faces merged with `merge_faces()`, thickened with `thicken_shell(..., mitre=True)`, its creases rounded with `round_creases()`, and pads split to the seat surface and joined with `union` |
| `soap_dish` | A draining soap dish: a perforated insert with spikes resting on posts in a tray, each shell one `prism()` with every rounding in its 2D sketches |
| `cradle_block` | A cradle block from a 3-view drawing: base with an arch, two uprights with a round cradle, a through hole and pockets |
| `angle_bracket` | A 120-degree angle bracket with a rib, a slot and counterbored holes, from a drawing |
| `pipe_clamp` | A split pipe clamp with a bolted lug and a chamfered front, built from exact cylinders so the fillets hold |
| `gear_shaft` | A gear shaft: a turned shaft with a square end, an 18-tooth gear from a sketch with chamfered tooth ends, and centre holes in both ends |
| `cubes_rounded` | Four cubes joined with `union()` and every edge rounded; a small model for trying the feature tree |
| `hinge_assembly` | A hinge assembled from `hinge_base`, `hinge_leaf` and a pin, with an angle slider that opens it |
| `asm_table` | An assembly placed with plain positions: one leg used four times |
| `asm_linear_stage` | An assembly with a sliding joint |
| `asm_wheel_axle` | A wheel turning on an axle |
| `asm_bolted_plate` | A plate bolted down with two copies of the `bolt` example |
| `tap` | A threaded tap: `helix()` + `sweep_sec2path()` cutter, fast mesh boolean with `as_mesh()` |
| `brep_tap` | The same tap as an exact B-rep |

Every example is a plain `.py` file in the `examples/` folder, and the sketches that go with it (where it has any) are stored next to it as `<name>.py.sketch.json` and load automatically.

The **[YouTube channel](https://www.youtube.com/@sanjeevprabhakar3837/videos)** has step-by-step modeling sessions recorded in the app itself: the 2D sketch first, then the script written line by line, then Pick Edges/Faces and the fillets.

To get started, watch [SanPyCADM](https://youtu.be/39NmMVzsJkM), [Installing SanPyCADM](https://youtu.be/7fmilrXpGyI) and [SanPyCADM important concepts](https://youtu.be/EUdMx7DbYAY).

| Video | Example in the app |
|---|---|
| [SanPyCADM Project 2](https://youtu.be/uJZ9jHFqYiQ) | not included |
| [SanPyCADM Project 3](https://youtu.be/7K8bWrsFq4w) | `SanPyCADM Project3` |
| [SanPyCADM Project 7](https://youtu.be/s36XOSCyl9Y) | `SanPyCADM Project7` |
| [SanPyCADM Project 8](https://youtu.be/fBgigryKavI) | `SanPyCADM Project8` |
| [SanPyCADM Project 9](https://youtu.be/XPLlQ9QJJwA) | `SanPyCADM Project9` (the video rounds the slots with offset fillets; the example now rounds the edges with `fillet()`, `fillet_ball()` and `fillet_variable()` before cutting) |
| [SanPyCADM Project 10](https://youtu.be/KFkZM5buWSI) | `SanPyCADM Project10` |
| [Application variable fillet. SanPyCADM Project14](https://youtu.be/X0tqnVrLbXI) | `SanPyCADM Project14` |
| [hook](https://youtu.be/KUJ8qi3B2Aw) | `hook` |
| [Wavy box](https://youtu.be/O3v4jYTYfwQ) | `wavy_box` |

The other examples don't have a video yet.

## How a model usually comes together

1. **Sketch the profile.** Open **2D Sketch**, draw the outline with lines, arcs, tangent arcs and rounded corners, and click **Send to SanPyCAD**. The profile lands in your script as a variable such as `sec1`. To sketch on an existing part, use **Sketch on Face**.
2. **Make it 3D.** `linear_extrude()`, `prism()`, sweeps along a path or a `helix()`, lofts between sections.
3. **Combine.** `union()`, `difference()`, `intersection()`, `hull()`, `split()`. Parts that meet exactly face to face, such as a part cut in two or the equal sectors of a wheel, join much faster with `union([a, b], touching=True)`; if they overlap or leave a gap, they are joined the normal way.
4. **Refine.** Click **Pick Edges/Faces** and pick the edges in the 3D view; the probe tool writes the edge list and the fillet into the script, for example `e1 = [part.edges()[i] for i in [12, 15]]` and `part = fillet(part, e1, 2)`. `chamfer()`, `fillet_variable()` and offset fillets work the same way.
5. **Check and export.** Set a material and print the mass properties, measure, add dimensions, open **GD&T** for a full drawing with front, top and side views, then export STEP, STL, OBJ, SVG or DXF.

## Features

### Automatic B-rep conversion
Stacks of closed cross-sections (from `prism`, `swp`, `sweep_sec2path` and friends) are converted to real B-rep solids when they reach `show()`, `color()`, `union`, `difference`, `intersection`, `hull`, `split`, `fillet` or `chamfer`. Anything that can't be converted safely, such as open sections (surfaces) or ragged data, keeps working as a point list or mesh and is flagged in the console.

### A geometry library built for the hard parts
The full ocad library by Sanjeev Prabhakar, including `fillet_by_offset`, `suggest_fillet_dir`, `extrude_on_plane`, `sweep_placed_sec2path`, `boundary_edges_tri` and `mesh_erode`. Fillets, sweeps, offsets, B-spline and Bezier curves, hulls, projections and intersections.

### Pick Edges / Faces
Click edges and faces in the 3D view to get their indices, hover a chip to highlight it, lock a selection, and auto-pick seams, then apply fillets and chamfers straight from the selection. Edges light up as you move the mouse over them, and clicking one selects it and shows its number, for example `part.edges()[12]`. Tick **Select connected loop** to pick a whole joint or rim with one click: on a joint between two parts it follows the joint all the way round, including tiny edges.

If an OCCT fillet fails, the error now names the edges that don't fit and roughly how large a radius each can take, and `fillet(shape, edges, r, on_fail="skip")` or `on_fail="shrink"` can round what works or retry smaller.

**When a fillet fails**, the app lists the other fillet methods with their chances, best first. Click one to put it in the script and render. If it fails too, the list comes back without it. The chances come from tests on 57 difficult fillets.

`fillet_variable(shape, edges, r)` rounds every edge at `r` where it fits and, on the edges that can't take it, uses the largest radius that does, with smooth transitions between them. The console lists the radius each edge chain got. On a closed loop of edges, `loops=True` rolls a shrinking ball round it: the full radius where that fits, smaller only in the tight corners.

### Offset fillet with live preview
For corners where an OCCT fillet won't work, use **Offset fillet (live preview)** inside the Pick Edges/Faces panel. Pick the edge chain, set an offset for each of the two faces, and the 3D view shows the two offset lines (cyan and orange) with arrows pointing away from the edge, before anything is built. Flip a side with one click, let it detect an outer edge (cut) or inner corner (add) automatically, and remove self-crossing loops at corners. **Apply** writes the `fillet_by_offset(...)` code into the script.

`fillet_by_offset` also works on surface models (open shells), not only on solids.

For a closed loop of edges, `f = fillet_by_offset(edges, solid, 2, as_solid=1)` followed by `solid = union([solid, f])` rolls a ball round the joint and stitches the new face in. It often works where `fillet()` can't. Give it every edge of the loop and use one call per loop. Where the radius is bigger than a tight inside corner, the fillet keeps its full radius and runs straight over the corner, meeting in a line there; where it can't, the radius shrinks in the corner, and the console says how far. Loops with sharp corners still go the older, slower way. Walls made of many small strips may stop with an error that lists the other methods; try `fillet_smooth` there.

`union()` now stops with an error instead of returning a result that has lost most of the solid.

### Round many creases at once: round_creases
`round_creases(shape, edges, r)` rounds a whole set of creases with rolling-ball fillets of one radius in a single call, without booleans. It is built for freeform parts (lofted, swept or fitted surfaces), where `fillet()` fails or leaves seams where fillets meet:

```python
e2 = [s10.edges()[i] for i in [39, 40, 41, 43, 42, 44, 50, 49, 3]]  # <- probe list tool: e2
s11 = round_creases(s10, e2, 30)
```

- Outside (convex) creases cut material away and inside (concave) creases fill it in; round each kind in its own call.
- Where three rounded edges meet it builds a spherical corner patch; where two meet it mitres them; a rounded edge ending at a sharp corner runs out into the faces beyond.
- Where a crease flattens out towards a corner, the fillet narrows to a point at that corner. If that can't be built at one corner, only that end stops short.
- It cleans up the selection: tiny edges (much shorter than the radius) that join two picked edges are rounded too, and a picked edge whose open end can't be capped is left sharp. The console names each one by its edge index.

Two helpers prepare freeform shells for it:

- `thicken_shell(shell, amount, mitre=True)` turns a stitched shell into a solid with mitred (sharp) outside corners, ready to be rounded. Add `light=True` to build its side walls with far fewer control points: later booleans, `round_creases()` and `split()` on the solid run faster. Edges that `round_creases()` makes afterwards are numbered differently, so it is off by default.
- `thicken_shell(shell, [2, 3])` thickens both ways at once: 2 along the surface normal and 3 against it. Use `both=True` for the same amount each way. Walls cut with a line of points (`surface_line_vector`) can be thickened too: hidden joints in such a surface are smoothed first.
- `thicken_shell()` and `union()` of three or more copies of a part simplify surfaces that have far more control points than they need (they move by less than 0.001 mm, and faces and edges keep their numbers). Unions of repeated freeform parts can be several times faster. The modelling guide has a chapter of rules for fast, trouble-free models.
- `coplanar_faces(shell)` lists faces that lie in one plane and touch, and `merge_faces(shell)` merges them, so a seam between them isn't treated as a crease.

The `car_seat` example uses all of this.

<img src="docs/screenshot-car-seat.png" width="820" alt="SanPyCADM: the car_seat script on the left, the moulded car seat with its rounded creases rendered on the right">

<sub>The `car_seat` example: a freeform shell thickened, its creases rounded with `round_creases()`, and padded.</sub>

### Fillets on tight creases: fillet_smooth
`fillet_smooth(edges, sol, r)` rounds an edge chain (open or a closed loop) with a radius-`r` fillet where `fillet()` and `fillet_by_offset` fail, for example the crease of a union whose path bends tighter than `r`:

```python
e1 = [sol2.edges()[i] for i in [119, 120, 121, 124]]  # <- probe list tool: e1
sol3 = fillet_smooth(e1, sol2, 0.5)
```

- It builds a smooth filler from exact circular arcs between the two offset lines, adds it on inside (concave) edges and cuts it away on outside (convex) edges.
- Where the crease bends more tightly than a ball of radius `r` can follow, it shrinks the ball just enough there and grows it back gradually. The console gives the smallest radius used and where.
- It suits creases between the same two faces. Where a face beside the crease changes and the angle between the faces jumps, use `round_creases()`.
- Edges that form several separate runs are done one run after the other.
- `verbose=True` prints progress.

`offset_edge(edges, sol, d)` returns the line offset across the surface from an edge chain by `d`: a positive `d` walks across one adjacent face, a negative `d` across the other.

### Fillets fillet() can't do: fillet_ball
`fillet_ball(shape, edges, r)` rounds edges by rolling a ball of radius `r` along them. It works the ball's path out from the faces itself and doesn't use OpenCASCADE's fillet code, so it handles edges `fillet()` refuses: ones that end at tiny edges, on sloped faces or in other awkward spots.

```python
e4 = [s10.edges()[i] for i in [221, 220, 212, 229]]  # <- probe list tool: e4
s10 = fillet_ball(s10, e4, 1)
```

- Called the same way as `fillet()`. Edges that follow on smoothly from a picked one are rounded too, inside and outside edges can be mixed, and where three picked edges meet in a corner it puts a round, ball-shaped corner there.
- Where an edge bends more tightly than the ball, the radius shrinks just there, and the console says where and to what size.
- If a place can't be rounded, the error lists each one with its position. `verbose=True` prints more detail.
- `SanPyCADM Project9` uses it on the bracket's edges, alongside `fillet()` and `fillet_variable()`.
- It is slower than `fillet()`: seconds to minutes, depending on the part. Use `fillet()` first and `fillet_ball()` where it fails. It works best on a part with tens of faces, so fillet pieces before the unions and differences that join them rather than at the end.

### Solids from any sketches: loft_sections
`loft_sections(sec1, sec2_3d, ...)` makes a solid through two or more closed outlines straight from the 2D Sketch, whatever number of points each has, wherever each starts and whichever way it runs. The outlines are matched by shape, so a corner stays a corner and a round stays round. `swp([sec1, sec2_3d])` uses it by itself when the sections have different numbers of points; `smooth=True` gives one smooth surface through three or more sections.

### Real curves from drawn outlines: smooth_polygon
A curve in a sketch is a list of points, and `polygon()` joins them with short straight lines, so `rotate_extrude()` and `linear_extrude()` make a narrow face from each one. `smooth_polygon()` turns every such stretch into one real curve, and points on an arc into an exact arc. Straight sides and corners stay as they are. The solid has far fewer faces, no ring lines, and edges that are easy to pick and fillet.
```python
s2 = rotate_extrude(smooth_polygon(sec2))
```

### Feature tree
**Tree** in the toolbar lists the script as modelling steps. Click a step to go to its line, type a new number (a fillet radius, an extrude height) to change it in the script and re-render, show the model as it was at that step, or switch the step off and on. The script stays the only copy of the model: the tree just reads and edits it. In the 2D sketcher, **Properties > Shape dimensions** lists an outline's side lengths and fillet radii so you can change them after drawing. See the [feature tree and sketch editing guide](docs/feature_tree_and_sketch_editing_guide.pdf).

### Draft and holes
`draft(solid, faces, angle)` tilts walls so a part can leave its mould; `pull=` sets the direction and `neutral=` the height that keeps its size. It works on flat, round and conical walls, including those of `swp()` and `linear_extrude()` solids. Free-form walls, such as a smooth outline carried straight up, work too while they stand upright. `hole(solid, points, size="M6")` drills holes straight into a face, by diameter or ISO metric size (M1.6 to M24), through or blind, with an optional counterbore, countersink or cut thread. `cbore` and `csink` together make a step drill, with a countersink at the top or the bottom of the counterbore, or both, also on sloping faces. See the [draft and hole guide](docs/draft_and_hole_guide.pdf).

### Assemblies
```python
base = part("hinge_base.py", material="steel")
leaf = part("hinge_leaf.py", material="aluminium")
pin = part(rotate([-90, 0, 0], cylinder(r=2, h=40)), material="brass")
a = param("hinge angle", 90, 0, 180)                          # a slider in the viewer
joint("fixed", pin.edges()[2], base.edges()[4])
joint("revolute", leaf.faces()[23], pin.faces()[0], angle=a)
asm = assembly(base, leaf, pin)
show(asm)
```

`part()` takes another script or a solid, `joint()` lines up a face, edge or point of one part with another, and `param()` adds a slider that changes the number in the script. Drag it, or click its name and use the arrow keys (Shift for ten steps, Ctrl, or Option on a Mac, for a tenth). The play button beside a slider runs the mechanism by itself, and **Save** writes the motion to a video or an animated GIF. `joint("path", (ball, [0, 0, 0]), (ring, points), distance=d)` moves a part along a curve, and a ball rolls as it goes. `interference(asm)` returns any clashes, `bom(asm)` prints a parts list with masses, and `export_step(asm, "x.step")` writes one STEP file with a named solid per part. Joints are applied in order, one after another; there is no simultaneous constraint solver. See the [assemblies guide](docs/assemblies_guide.pdf).

### Mould parting line
`parting_line(shape, direction)` finds the parting line of a two-half mould that opens along `direction`, from the exact surfaces. `show()` draws it as a thick line in its own colour, with a legend entry and a toolbar toggle.

### Operation colours and machined faces
The palette toggle in the viewer colours the faces each operation made (fillet, round_creases, chamfer, difference, split, union, thicken_shell and others), one colour per operation, with a legend that switches each one on or off. `machined(part, faces)`, or **Mark machined** in the Pick Edges/Faces panel, marks faces as machined; they show in their own colour behind a separate toggle. Both are display only: geometry and face order don't change.

### Materials and mass properties
`materials()` lists the built-in materials (steel, aluminium, brass, ABS, PLA and more, each with a density and display colour). `material(part, "steel")` assigns one to a solid and colours it in the view; pass `density=` (g/cm³) for anything else. `mass_properties(part)` prints the volume, surface area, mass, centre of mass and moments of inertia to the console, and returns them as a dictionary.

### Extruding a sketch both ways
`extrude_on_plane(sec, sec_plane, [15, 5])` extrudes a sketch both ways at once: 15 out of the plane and 5 behind it. Use `extrude_on_plane(sec, sec_plane, 15, both=True)` for the same height each way.

### Profile checks
`linear_extrude()`, `prism()`, `rotate_extrude()` and `extrude_on_plane()` warn in the console when a 2D profile is open or crosses itself, the usual cause of spiky end caps. `clean_profile(sec)` trims the overshoot and closes it, and `check_profile(sec)` reports the problem on its own.

### Sketch, variables and GUI Functions
- The **2D Sketch** panel and **Sketch on Face** send profiles into your script. Tools that take a typed value (offset, arcs, tangent arcs, circles, polygons) preview their result as you type, with the alternatives drawn dashed.
- **Extend freely** in the 2D Sketch carries a line, arc or polyline on in its own direction, by mouse or by a typed length, with nothing needed in its path. Duplicate points (a spot clicked twice, or a fillet or trim starting on an existing point) are removed automatically, and **Zoom to fit** always works again.
- The **Variables** panel lists everything in memory, jumps to the line that defined it, and previews any variable as a line or points in the 3D view.
- **GUI Functions** run many library functions from small panels and write real code into the editor.
- The **Find function** palette (<kbd>Cmd</kbd>/<kbd>Ctrl</kbd>+<kbd>K</kbd>) searches by task.

### A notebook-style kernel
Variables persist between renders, so a slow step can run once, be commented out, and everything after it iterated on for free. **Pause** stops a Render before its next line and **Resume** carries on from there after you edit the code. If a line gets stuck, **Stop / Restart Kernel** interrupts it; your 2D sketches are kept and sent back to the new kernel. <kbd>Tab</kbd> completes function names and <kbd>Shift</kbd>+<kbd>Tab</kbd> shows a signature and docs.

**Fast re-renders.** Render again and any line whose code and inputs haven't changed gives back its earlier result instead of being worked out again, and the shape on screen reuses its display mesh. A script with nothing changed re-renders in about a second, even when it took minutes the first time (`SanPyCADM Project9`: about 2 minutes, then under a second). After an edit, only the edited line and the lines that use its result run again; comments and spacing don't count as changes. The console says how much was reused. End a line with `# nocache` to make it always run; **Stop / Restart Kernel** forgets everything saved.

### 3D viewer and touch screens
Drag to orbit, scroll to zoom towards the cursor, right-drag to pan. On a touch screen, pinch with two fingers to zoom towards the pinch and drag with two fingers to pan. A point grid passed to `show()` that is an open surface (rows running edge to edge, e.g. from `surface_from_4_lines()`) is shown as a surface.

### Measure, dimension, draw
Measure vertices and edges and place labelled dimensions in the 3D view. **Section** cuts the model open in X, Y, Z or your view direction; pull or tilt the plane with the arrows in the 3D view, or type a position. It changes only the display. Both measuring tools also work on the cut itself: wall thickness, hole diameters and the distance between centres, worked out on the real shape. For engineering drawings (views, sections, dimensions, datums and geometric tolerances) use **GD&T** (below).

### GD&T Drafter: full drawings with datums and tolerances
Click **GD&T** in the toolbar to send the shapes you `show()` to the bundled **GD&T Drafter**. It opens in your browser with front, top, side and isometric views (true hidden lines), section views with hatching, and tools to place dimensions, datums, geometric tolerance frames and notes, to ISO GPS or ASME Y14.5. Export the finished sheet as PDF, DXF or SVG, or save the drawing together with its STEP model as a `.gdt.json` project. It runs locally; nothing is uploaded. The drafter itself lives in the `gdt_drafter/` folder and also runs on its own.

### Get models in and out
Export STL, OBJ, STEP, SVG and DXF. Scripts are plain `.py` files, openable in any editor.

**OpenSCAD files** open as real solids: click **Open** and pick a `.scad` file, or write `import_scad("C:/models/part.scad")`. Holes become true cylinders, and point-list polyhedra get smooth faces, so you can fillet the edges and save a STEP file with `export_step()`. OpenSCAD must be installed on the same computer; `hull()`, `minkowski()` and `text()` come over with flat faces.

## SanPyCADM, SanPyCAD and SanPyCAD Brep

| | **[SanPyCAD](https://github.com/sprabhakar2006/SanPyCAD)** | **[SanPyCAD Brep](https://github.com/sprabhakar2006/sanpycad-brep)** | **SanPyCADM** (this repo) |
|---|---|---|---|
| Geometry | triangle mesh from point lists | exact B-rep | both: exact B-rep by default, mesh per shape on request |
| Engine | ocad + manifold3d | build123d on OpenCASCADE | ocad + build123d + manifold3d |
| Script style | Python or OpenSCAD-style | Python | Python |
| Moving shapes between apps | send to Brep | receive from SanPyCAD | not needed |

## Known limitations

- No OpenSCAD-text mode and no `fo()`.
- Mesh import (`import_mesh`, `import_profile(s)`) and the mesh `resize` are not ported yet; for B-rep solids use `resize_solid()`.
- Exact B-rep cuts with long, nearly touching multi-turn threads are unreliable in OpenCASCADE; use `as_mesh()` for those.
- Mesh results cannot be filleted or exported as exact STEP.
- `round_creases()` uses one radius per call and doesn't mix outside and inside creases; a crease that bends more tightly than the ball can follow (very large radius on a small part) may leave a visible step at the corners.
- `fillet_ball()` is much slower than `fillet()`, and on large parts built from many booleans (hundreds of faces) it can take many minutes or fail to merge a fillet; fillet the pieces before joining them.
- Builds aren't signed or notarized yet, hence the first-launch warnings.

## Run from source

For development, or on an Intel Mac or Linux:

```bash
git clone https://github.com/sprabhakar2006/sanpycadm.git
cd sanpycadm
pip install -r requirements.txt
python app.py
```

Requires Python 3.10 or newer. The geometry kernel ships pre-built under `backend/_protected/`. Without `pywebview` the app opens in your default browser instead of its own window.

<details>
<summary><b>Building the downloadable bundle</b></summary>

```bash
pip install pyinstaller
python packaging/build_bundle.py
```

This produces `dist/SanPyCADM.app` (macOS) or `dist/SanPyCADM/` (Windows, Linux), plus a zip, with Python and every dependency inside. PyInstaller can't cross-compile, so build each platform on that platform. Pushing a `v*` tag runs `.github/workflows/build-installers.yml` on GitHub's macOS and Windows runners. Each zip is added to the release as soon as it is built, and the release is marked latest once both are there.

The packaged app keeps its settings and log (`SanPyCADM.log`) in `~/Library/Application Support/SanPyCADM` on macOS and `%APPDATA%\SanPyCADM` on Windows. The log is the first place to look if something misbehaves.

</details>

## Documentation

- [Modelling guide](docs/SanPyCADM_modelling_guide.pdf): 136 pages, from a first part to assemblies, with worked examples and nine step-by-step projects
- **Find function** palette in the app (<kbd>Cmd</kbd>/<kbd>Ctrl</kbd>+<kbd>K</kbd>), and `brep_function_reference_guide.pdf` in this repo
- **[YouTube channel](https://www.youtube.com/@sanjeevprabhakar3837/videos)**: step-by-step modeling sessions; the finished models are in the [Examples](#examples-and-video-tutorials) dropdown
- Hover the **build123d ready** badge in the status bar to see the build123d and OpenCASCADE versions

## Credits

Created by **Sanjeev Prabhakar**. The ocad geometry library does the modeling work: every primitive, fillet, offset, sweep and hull. SanPyCADM is the editor, viewer, sketcher and B-rep layer around it.

The packaged app currently bundles **build123d 0.13.0** and **OpenCASCADE (OCCT) 8.0.1** (via `cadquery-ocp-novtk 8.0.1.1.0`). Hover the "build123d ready" badge in the status bar to see the versions of the running install.

Built with [build123d](https://build123d.readthedocs.io/) / OpenCASCADE, [manifold3d](https://github.com/elalish/manifold), [CodeMirror](https://codemirror.net/) and [Three.js](https://threejs.org/).

## License

[MIT](LICENSE)
