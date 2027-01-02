# Matdesk — Material Library Stress-Test Backlog
**Engine:** public Matdesk v0.7.0, Linux x86-64.  
**Updated:** 2027-01-02 03:14 Cairo; 66 independently art-approved materials.  
**Scope:** real authoring and rendering friction, not general art-direction critique. A poor graph result is not automatically an engine bug.

## Confirmed engine bugs
MDL-17 was confirmed on public v0.7.0: its fix and MDL-01–16 are marked done by the engine maintainer on development branch agents/library-backlog; not yet in a public release. The exported PBR maps and native path-traced sphere remain correct. The DSL failures below are reproducible feature gaps, not crashes. Existing v0.6-era findings need re-testing against the current engine before being called current bugs.

## P0/P1 — high-value feature requests

### ~~MDL-01 — Field-driven smoothstep thresholds (P1)~~
> **Done.** Either edge of `smoothstep` may now be a gray field: `smoothstep(d, r, r+.01)`. Number edges give the same result as before. Where the edges meet or cross it is a step at `low`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed:** While constructing per-granule/per-pore varying radii, a field argument in `smoothstep` is rejected. Signature is `smoothstep(input:gray, low:number, high:number)`.
- **Minimal repro (`matdesk 1`):**
  ```
  graph DynamicSmoothstep()
  threshold = noise(5,4)
  field = noise(6,10)
  out result = smoothstep(field,threshold*.5,threshold)
  ```
  `matdesk --error-format json repro.matdesk --interface` exits 1: expected number; no field can stand here.
- **Workaround:** Normalize by `max(threshold,epsilon)`, then fixed-threshold smoothstep. This is sufficient for many radius masks but less general.
- **Proposal:** Accept number or gray field for low/high; define behavior for equal, reversed, and invalid per-pixel bounds. Preserve existing scalar behavior, SIMD paths and determinism. Add map-vs-scalar parity tests. Useful for material growth, wear and variable-size pores.

### ~~MDL-02 — Elementary periodic functions (P1)~~
> **Done.** Added `sin(x)` and `cos(x)` in radians and `atan2(y,x)`, the same on every machine. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed:** `sin` is not an operation in v0.7.0. Repro: `out result = sin(u()*6.283185307)` inside a graph; `--interface` exits 1: invalid operation sin. The initial ceramic attempt required a polynomial alternative. 
- **Proposal:** `sin`, `cos`, `atan2` and documented radians/deg, with periodic-coordinate and scalar/field parity. Especially valuable for arc, wave, spiral, radial/organic pattern construction by agents. Audit existing analogous operators first; no blanket request to recreate features.

### ~~MDL-03 — First-class scallop/fish-scale placement (P1)~~
> **Done.** Added `@Scales(columns,rows,joint,point)`: interlocking fish-scale tiles without a straight row seam, with `id`, `px`, `py`, `edge`, `row`, `column`; `point` turns them in four directions. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed:** The early fish-scale graph had false straight horizontal row seams. A correct independently authored 120×107mm interlocking scallop uses odd/even elliptical arc regions plus modulo-stable IDs and endpoint distance formulas. Current ceramic graph has 425 evaluated steps in 512 previews (including nested Crazing and normal/AO), and ~25 lines are just placement logic.
- **Proposal:** A documented `@Scales` / `@Scallops` generator with `id, px, py, edge, row, column`; controls for count, arc aspect, interlocking staggering, physical joint and orientation; periodic IDs and actual edge distance. Test known tessellation, no artificial row seams, changing physical aspect and 2×2 continuity. Review candidate graph before incorporating its original mathematical construction.

### ~~MDL-04 — Physical-unit helper for placement operators (P1)~~
> **Done.** Added `let across = round($surface.width/$pitch)`, a named fixed number (`round floor ceil even min max sqrt`), so a graph can take millimeters. `--steps` now lists how many pieces a region step has and their real width and height in mm. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed:** `@Hexagons(columns,pairs,joint)` expresses joint in tile widths; docs suggest pairs≈.58×columns, but no aspect param. Translating physical 250mm pavers and 3.6mm joints requires arithmetic and near-regular ratio selection. Rubber needed explicit 32mm pitch / 25mm diameter formulas.
- **Proposal:** Optional geometry helpers for nominal physical pitch/width, shape aspect and joint millimeters, or tool/metadata output of actual resulting per-piece dimensions. Preserve existing compact normalized parameters. Test against geometry anchors at multiple material surface aspects.

### ~~MDL-05 — Batch preview/export without reevaluating the same graph (P1)~~
> **Done.** Added `--batch DIR sphere=512 flat=512 pbr=1024 'low:final=1024 pitch=5'`, with `batch.json`. Every file is byte for byte what its own command makes. Same machine, 4 threads, four views plus 1K maps: scallop 1.80 s to 1.37 s, map lichen 1.88 s to 1.30 s. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed:** Separate CLI `--view sphere 512` and `--view flat 512` on current 425-step scallop graph each cook the graph. One measured 4-thread run: sphere 1.07s total / 0.53s node work / 37 MiB; flat 0.57s / 0.35s node work / 37 MiB. These are individual noncontrolled timings, not claims of benchmark regression. Native `--view quad` and `--final maps=FOLDER` already help and should be reused where appropriate.
- **Proposal:** One multi-output invocation with separate sphere/flat/oblique/tiled image files, optional 1K/2K PBR export and exact reusable cache. Material library QA currently needs distinct files and images. Support predictable export manifest. Avoid rebuilding existing MCP caching logic; leverage existing cache. Measure paired before/after and output parity.

## P2 — authoring and QA

### ~~MDL-06 — Renderer-aware preview defaults/controls~~
> **Done.** Added `--light even` (neutral gray dome, no window that burns out) and `--exposure STOPS` for the quick views and `look`. Defaults and maps are unchanged. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
The same physically black rubber can look washed-out silver at an overexposed near-specular light position or almost black at other angles. `--final` already has sky/lamp/exposure and displacement; fast `--view` has limited controls. Consider shareable neutral material preview lighting presets, standardized sphere thumbnail framing and optional exposure/roughness presentation controls in fast view. Do not force artistic previews or alter maps. The library uses sphere thumbnails, supplementary ground render remains valuable.

### ~~MDL-07 — Compressed particulate material primitive~~
> **Done.** Added `@PressedGranules(scale,mixed,angular,gap,pressed,filler)`. Example: `examples/pressed_cork.matdesk`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
Initial `@Aggregate` behaves as intended for stones embedded in binder, but gives too much binder for pressed cork; successful cork rework combines dense `@Chippings` and filler, compressed relief and independent fine cellular grain. A future `@PressedGranules` or broader existing primitive extension could expose granule size distribution, angularity, packing, pressure/flatness and interstitial fine material. This is new feature, not existing node bug.

### ~~MDL-08 — Seam diagnostics should distinguish intrinsic periodic geometry~~
> **Done.** Added `--seams SIZE [--json]`: per map the change across the border in 8-bit steps beside the mean and strongest change inside, and `cut`, which compares with the neighbouring tile, so joints on the border are not reported as cuts. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
The independent reviewer flagged normal-map x-edge/global-interior average ratio 4.585 at 512 for basalt hex tiles. At 1024 absolute edge jump 10.04 is lower than comparable legitimate interior vertical joints (10.7–12.27); at 2048 normal x seam ratio .522. Visual 2×2 clean. This is **not an engine seam bug**; it is a limitation of naive QA metrics. A robust seam test compares like-to-like local edges or reports absolute jump, resolution, expected periodic geometry and global ratio together. Preserve exact case for any future `look(check=...)`/QA metric changes.

## Related development discipline
- Real measured references before authoring, procedural graphs only; independent visual acceptance separately.
- Repeat maps byte-identically; seed and meaningful parameter edits must change appropriate channels, not unrelated channels.
- Keep actual confirmed defects, proposed ops and workflow suggestions in separate sections.
- Keep this authoring backlog distinct from the engine issue tracker; promote validated findings after maintainer review.

## Follow-up from continued stress test — 2027-01-01 18:51 Cairo

### ~~MDL-09 — Sub-percent granular flecks / spatter (P2)~~
> **Done.** Added `@Specks` for flecks and fibers down to .00005 of the tile, and `splatter(...,resample=fine)`, which keeps stamps smaller than a pixel. Covered area stays at 0.46 to 0.47% from 128 to 2048. `@Spatter` is unchanged. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed v0.7.0:** `@Spatter(seed=..., count=120, size=.0035, mist=.5)` rejects `size=.0035`: expected 0.01..=0.17. `--inspect Spatter` confirms largest drop minimum 1% of tile. On a 210mm recycled kraft sheet, a 1% largest drop is 2.1mm, larger than the intended tiny embedded flecks (sub-mm).
- **Workaround:** A sparse high-density Voronoi distance mask gated by per-cell shade creates sub-mm spots; use existing scatter operations where suitable. Doesn't provide the same diameter/distribution control as Spatter.
- **Proposal:** Allow smaller safe size on Spatter (if sub-pixel filtering is robust) or offer an explicitly scale-aware micro-inclusion/speckle scatter tool with physically meaningful size and density, robust min/max across resolutions. This is a reproducible range limitation, not a crash or defect.
- **Positive validation:** The new open-weave hessian graph produces true `opacity.png` in addition to six PBR maps, all 2048², deterministic 512 output. Default open areas 9.31% fully transparent, 80.63% fully opaque, remainder soft fiber edges. This is functioning capability, not a missing feature.

### ~~MDL-10 — Stable full-coverage Voronoi crystal regions (P1/P2; 2027-01-01 19:03 Cairo)~~
> **Done.** Added `voronoi(...,output=id)`, `output=x`, `output=y` and `id_regions(id)`: gapless regions whose identities do not change with resolution. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed v0.7.0:** Voronoi exposes `near, second, gap, smooth, shade, facet, border`, but does not directly return a region map or stable cell-local coordinates. Galvanized zinc crystal/dendrite authoring required `flood_fill(smoothstep(border,.035,.060))` then `region_map` per crystal. Raster fill necessarily introduces a large background gap and can merge/split tiny labels as the resolution changes.
- **Minimal reproducible case:** 
  ```
  matdesk 1
  graph RegionResolutionProbe(seed: int=51)
  e = voronoi($seed+3,18,jitter=1,output=border)
  reg = flood_fill(smoothstep(e,.035,.060))
  out value = region_value(reg,what=index)/512
  ```
  Render `matdesk --bits 16 repro.matdesk value N N labels.png`, count unique nonzero grayscale values (distinct encoded integer IDs) and fraction zero. Actual same-seed results:

  | N | Nonzero labels | Background area |
  |---:|---:|---:|
  | 256 | 328 | 18.037% |
  | 512 | 324 | 18.042% |
  | 1024 | 328 | 18.029% |
  | 2048 | 326 | 18.038% |

  These are observed raster topology variations; not a determinism failure at a fixed resolution, and flood-fill is behaving as a raster-connected operation. The background is a deliberate authoring mask, not a Voronoi engine bug.
- **Existing workaround:** `nearest_source(smoothstep(border,.035,.060),region_map(...))` fills the artificial outline, yielding more credible contiguous zinc crystals. It does not make region identities resolution-independent.
- **Proposal:** A first-class Voronoi region output or documented exact lattice cell ID, center/local coordinates, domain orientation, support for stable `region_map` and wrapped cell identity without threshold gaps. Under same seed and density, verify no background, unchanged cell IDs/local frames across 256/512/2K, edge continuity, consistent per-cell random values. This would also help rocks, ceramic glaze crystals, aggregate, cells and natural pattern generation.



**Independent density-52 retest (2027-01-02):** the corrugated sheet audit exposed severe resolution sensitivity at high spangle count. Minimal v0.7.0 border mask at fixed seed, 52×52 sites: 512 produced only 104 wrapped components, one occupying 95.99% of foreground; 1024/2048 produced 2708/2706 components, largest ~0.073%. This isolates subpixel-mask connectivity leakage (expected raster flood fill) rather than unstable corrugation or a fixed-size regression. Candidate 9eda84f already solves the topology issue: integer voronoi output=id, nearest-sampled warp, id_regions gives exactly **2704** pieces both at 512 and 1024. [Minimal graphs, count script and proof](../qa/diagnostics/mdl10-density52/proof.json). This verifies the existing MDL-10 fix independently, not a new bug. Do not publish a candidate-only recipe or change original frozen graphs while official release is still v0.7.0. Dendritic visual morphology remains a separate art concern.

### ~~MDL-11 — Fast polygon mask evaluation and reusable stamp templates (P1 performance investigation, 2027-01-01)~~
> **Done.** Plain shapes are drawn about 6 to 11 times faster with identical bits. 512, 4 threads: soft polygon 0.318 s to 0.029 s, hard polygon 0.313 s to 0.029 s, disc 0.080 s to 0.013 s. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed v0.7.0:** During cream marble terrazzo authoring, five simple polygon stamp masks dominated the 512 preview cook in V4. In two sequential runs using `--threads 4 --timings --view flat 512`, with other local material renders stopped, V4 total 3.82 and 4.26 s; `Shape x5` alone 2.189 and 2.680 s. The alternative original V5 half-space masks (different silhouettes, not output-equivalent) took 1.19 and 2.26 s total. Another observed V4 pathtrace had 53.2 s map preparation at 1536 versus 18.0 s for V5, but those individual runs overlapped other work; do not treat them as a controlled speedup benchmark.
- **Minimal repro:** 
  ```
  matdesk 1
  graph ShapeProbe()
  out a=shape(polygon,.99,width=1.1,height=.73,sides=5,soft=.003,output=mask)
  out b=shape(polygon,.99,width=1.1,height=.73,sides=5,soft=0,output=mask)
  out c=shape(disc,.99,width=1.1,height=.73,soft=.003,output=mask)
  ```
  Run each output separately: `matdesk --threads 4 --timings repro.matdesk a 512 512 a.png` (repeat for b/c). In three sequential runs, Shape node times: soft polygon 0.968/0.750/0.676 s (median 0.750), hard polygon 1.345/0.600/0.646 s (median 0.646), disc 0.333/0.225/0.258 s (median 0.258). Shared cloud CPU measurements, not hardware-independent guarantees; masks are different geometry.
- **Workaround:** Build convex angular masks with `u()`, `v()`, half-space `min`/ `abs` inequalities and a narrow smoothstep, then reuse `packed_layout`, `stamp_regions`, `splatter`. No claim of exact polygon-node output parity.
- **Proposal:** Profile polygon-mask paths (especially hard mask/flat shape), look for per-pixel repeated trigonometric setup or distance calculations that are unnecessary for simple coverage; benchmark optimized analytic paths against existing reference pixel results. Investigate reusable lower-resolution stamp templates when appropriate, with opt-in semantics and explicit filtering to preserve current graph output. Do not trade numerical parity for speed without deliberate versioned behavior. Use the frozen library regression gate.
- **Related MDL-07 evidence:** A controlled same-seed `@Aggregate(size=.0533,sand=0,angular=.96)` mask at 512 had about 17.1%/30.9%/44.5% coverage for count 1400/2800/4500; `@Chippings(count=780,size=.0533,uneven=.30)` about 45.0%. These are actual expected packing outcomes, not defects; an explicit exposed aggregate coverage/size-distribution control or diagnostic would simplify reference matching.
- **Related MDL-08 evidence:** Honed terrazzo AO was nearly uniform. The 512 global seam ratio was 14.60 despite no visible repeat seam; 2048 measured mean AO edge differences only 0.01465/0.01416 on an 8-bit scale, interior mean ~0.00667/~0.00673. Report absolute differences beside ratios to avoid alarming on tiny denominators.


### ~~MDL-12 — Continuous quartersawn timber surface and medullary-ray anatomy (P2 feature/documentation request, 2027-01-01)~~
> **Done.** Added `@QuarterSawn`: one seamless board with rings, open vessels and ray flecks; `porous`, `rays`, `vessels` and `weathered` cover oak, maple, pine and grey boards. Examples: `quartersawn_oak`, `weathered_board`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed v0.7.0:** `@WoodGrain` is documented for placement coordinates from Planks/Herringbone, with `arch=0` for straight quarter-sawn grain. A continuous uninterrupted one-board material (no plank boundaries) must use a different periodic construction: feeding raw `u()/v()` ramps directly caused the engine's useful tile warning.
- **Minimal repro:**
  ```
  matdesk 1
  graph ContinuousQuarterSaw()
  surface(width=.28,height=.28,depth=.00065)
  g=@WoodGrain(id=1,px=u()-.5,py=v()-.5,seed=87,rings=57,arch=0,knots=0,ragged=.71,fibers=820,board=1)
  out base_color=gradient_map(g.fiber_tone,srgb(126,94,60),srgb(224,191,148))
  out height=g.height
  out roughness=.55
  out metallic=0
  out normal=normal(height,$surface.scale)
  out ao=1
  ```
  `matdesk repro.matdesk --view flat 512 result.png` succeeds but warns: `g.height: breaks the tile. The edges of normal, height do not meet... It happens inside WoodGrain, at sample. A ramp of u() or v() arrives here without coming round.` This is a correctly reported authoring limitation, not a crash or a claim that WoodGrain fails with its documented placement inputs.
- **Workaround:** Whole-repeat `fract(u()*N + periodic warp)` for annual rings, anisotropic periodic noise and warped Voronoi distance for longitudinal vessel pores; original scatter/stamp ray flecks for radial wood anatomy. Native previews of revised graph no longer emit the warning.
- **Proposal:** Document a supported seamless continuous radial/tangential timber workflow or provide a periodic single-board mode with coherent cell orientation. Consider a ring-porous oak/ash anatomy extension with localized earlywood vessels, medium/short cluster scale, ray-fleck direction and width/density, and differentiated optical/roughness response. Validate realistic anatomy with real reference photos, repeat across edges and fixed-engine determinism; do not classify imperfect art as an engine defect.


### ~~MDL-13 — Anisotropic material channels, export and preview (P1 feature request, 2027-01-01)~~
> **Done.** `out anisotropy` (0..1) and `out anisotropy_rotation` (share of a turn from u towards the top, the direction in which the highlight is stretched) are exported and shown by `--view` and `--final`. Strength 0 gives the same picture as before. Blender takes both as they are, with a UV tangent. Example: `brushed_steel`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed v0.7.0:** For No.4 satin brushed stainless steel, directional microgrooves and scalar roughness approximate the appearance, but true anisotropic specular lobes need a tangent direction and anisotropy strength (also useful for hair/fiber and brushed metals). Named generic graph outputs `anisotropy` and `anisotropy_rotation` are accepted by the DSL and exposed by `--interface --json`, but are not standard PBR export channels and do not affect the tested preview renderers.
- **Minimal repro:**
  ```
  matdesk 1
  graph AnisotropyProbe()
  out base_color=srgb(185,188,190)
  out roughness=.38
  out metallic=1
  out height=.5
  out normal=normal(height,.0001)
  out ao=1
  out anisotropy=.7
  out anisotropy_rotation=0
  ```
  `matdesk repro.matdesk --pbr 64 64 maps` produced six standard maps plus preview and metadata, **no anisotropy or rotation PNG**. `matdesk repro.matdesk anisotropy 64 64 aniso.png` succeeds as manual named-node export. Change only `anisotropy=.7` to `0`; compare actual outputs:
  - `--view sphere 256`: both PNG files SHA-256 `d82d1392110251ab1768a807b1e595ec781506883254e19316095043d59782d0` (identical).
  - `--final 256 256 ... shape=sphere maps=128 samples=24`: both SHA-256 `6137de0813f996735fa3eaecaf2e75a1f270cccf204a9536aab36543140174c3` (identical).
  This is a missing documented material semantic, not a broken supported feature; generic outputs can be individually rendered.
- **Proposal:** Define optional anisotropy strength and tangent rotation channels with documented conventions (including target-engine compatibility), export when explicitly present, implement anisotropic microfacet scattering in native fast and final renderers, and add reference scenes: identical roughness/color with different anisotropy strengths/rotations should visibly change highlight orientation/shape while zero reproduces legacy isotropic output exactly. Keep default/v0.7.0 graphs without anisotropy compatibility unchanged via the frozen regression suite. 
- **Workaround:** Directional fine normal and roughness fields, or separately configured anisotropic BSDF in destination renderer; document approximation rather than exaggerating physical height or baking highlights into albedo.


### ~~MDL-14 — Oriented compressed wood strands and reusable pile evaluation (P1/P2 feature/performance investigation, 2027-01-01)~~
> **Done.** Added `@WoodStrands(count,length,width,degrees,spread,splits,pressed)`, about 1 s at 1K because it builds no pile. Example: `strand_board`. Piles also take less time with identical bits: this probe 1.23 s to 0.93 s at 512 and 16.4 s to 10.9 s at 2048. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed v0.7.0:** `@WoodChips` is designed for randomly oriented split wood/bark piles; its documented parameters expose count, size, splinters, thick, soft, rough, fill, tall but not strand alignment, aspect distribution or pressed overlap compression. OSB is specifically a pressure-bonded stack of oriented elongated flakes (industry nominal strands 114–152mm long, ~12.7mm wide, ~0.6–0.7mm thick from https://awc.org/wp-content/uploads/2021/11/AWC_EPD_NorthAmericanOrientedStrandBoard_20200605.pdf#page=4). Actual EGGER/Kronospan sample photos show splintered fiber transitions, fine debris, varied pressed lips and occasional resin-darkened gaps.
- **Authoring experiment:** Custom oriented `scatter_layout` + `stamp_size` + strand-local grain splatter, plus a `@WoodChips` lower layer, gave the arrangement but remained visibly graphic (independent V2 7.5, V3 7.7, V5 7.7/10). Flattened physical WoodChips alone produced broad irregular chips more like decorative chip board (V4 6.9/10 for OSB). Deferred from approved library. These are artistic review diagnoses, NOT evidence of a defect in the existing pile generator.
- **Measured performance:** The physical chip variations were heavy: actual V4 and V5 `--final ... maps=1536` map preparation 108.1s and 104.0s respectively, with multiple renders running in the shared cloud; not a controlled hardware benchmark. Single-node reproducible probe:
  ```
  matdesk 1
  graph WoodChipsProbe()
  chip=@WoodChips(seed=73,count=1050,size=.215,splinters=5400,thick=.05,soft=.12,rough=.51,fill=.02,tall=.02)
  out height=chip.height
  ```
  `matdesk --threads 4 --timings repro.matdesk height 512 512 out.png`. Two sequential isolated runs: 4.58s / 2.80s total, around 151 MiB peak; Pile x3 cost 3.799s / 2.255s. Timings also list some 2048×2048 internal PackedLayout/Fractal nodes even at 512 output. Higher timings during overlapping jobs are not asserted as regressions. Fixed internal sampling may be intentional for stable cross-resolution pile geometry.
- **Proposal:** Add an oriented/pressed wood strand mode or dedicated primitive with length/width/thickness distributions, face-layer alignment/angular dispersion, local split fiber masks, compacted edge relief and resin filler/darkening. Investigate caching or reusing expensive pile/layout/geometry across preview/export and color-only parameter changes; preserve seed, wrap and output parity under the frozen regression suite. Do not simply lower internal sampling, since this could change existing materials. This complements MDL-05 and MDL-07.

- **Independent candidate retest (9eda84f):** Four original OSB authoring variants using the new `@WoodStrands` generator; V4 received 7.6/10 in independent photo comparison, not approved. Strand orientation and local grain are materially improved and 512² six-map exports at four threads took 0.692/0.895s, against 6.013/4.538s for the old V5 graph on the same machine (different recipes, not bitwise equivalent or a general engine speed claim). Native 2K maps, sphere and surface were generated. Remaining visual issue: some crossing fines resemble translucent brush marks. In the current node, `splinter` reports overlaid fine fragments while `tone/kind/px/py` describe the underlying primary strand. Consider an optional coherent winner/source-ID and local coordinates for fines as well as primary strands, with hard interior ownership and coverage only at antialiased edges; more irregular interrupted grain as a secondary improvement. This is a refinement request, not a regression in the new feature, and does not require meshes. Keep MDL-14 done and preserve default output. No candidate-only recipe or new baseline published.

### ~~MDL-15 — First-class broken-twill textile and heathered spun-yarn loft (P2 feature request, 2027-01-01)~~
> **Done.** `@Cloth(turn=8)` reverses a twill for herringbone and `crowd` packs the warp; defaults are bit-identical. Added `@SpunCloth` with lofted yarn, heathered fibers, neps and nap. Examples: `herringbone_tweed`, `raw_denim`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed:** Native `@Cloth(repeats=24,over=2,under=2,step=1,slub=.72,fuzz=.85)` provides a regular 2/2 twill with uniform positive phase step (1..8 per documented signature); it does not expose a periodic reversal interval or separate warp/weft yarn loft controls. The existing `@Herringbone` is piece placement for planar strips, not a textile broken twill.
- **Minimal test:** `graph ReversedTwillProbe(); cloth=@Cloth(seed=86,repeats=24,over=2,under=2,step=-1,slub=.72,fuzz=.85); out height=cloth.height` (place these statements on separate lines in a `matdesk 1` graph). Native export at 64² rejects `step=-1` with exit 1, `invalid_parameter: expected integer 1..=8`. `step=3` successfully exports (opposite cyclic 2/2 phase is possible with positive step). This is expected signature behavior, not an engine bug or a request to allow invalid values.
- **Authoring experiment:** Reference-backed 100% wool herringbone (nominal 10mm chevron width, 60mm tile, 96 threads). Analytic continuous 2/2 floats plus `@Fuzz` 42k then 54k hairs: V2 7.4/10, V3 7.7/10. Native `@Cloth` plus sampled alternating 8-end mirrored bands and 75k short hairs: V4 7.5/10, straight band transition seams, insufficient fiber loft and coherent heathered yarn coloring. Independent reviewer deferred all as wool; generic coarse cloth was closer, not published. Fuzz exists and works, so this is an art-specific limitation/authoring proposal, not a reported crash. Actual reference https://www.yorkshirefabric.com/products/grey-and-black-herringbone-harris-tweed and physical 1cm repeat https://fabworks.co.uk/products/hebe-dream-herringbone-yorkshire-tweed.
- **Proposal:** Add optional reversal period/phase to Cloth for continuous broken twill, preserving existing default output; provide a spun-yarn mode with soft continuous fiber halo at yarn edges, locally coherent short-fiber direction/loft and heathered warp/weft tone channels. Avoid forcing a resampled visible seam at the reversal band. Test periodic output, deterministic seed, channel semantics, and existing frozen baseline.

### ~~MDL-16 — Standardized transmissive material preview with background objects (P2 feature request, 2027-01-01)~~
> **Done.** Added `--light chart` for every quick view and `look`: a red ball and bars that nearly touch the glass and a blue ball and bars far behind it, uncovered around the object. Roughness blurs by distance, so your satin glass shows the near ones softly and loses the far bars, while an opaque surface shows neither. Thickness and IOR come from `surface(...)`; separate front and back roughness is not covered. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed:** `--view sphere` provides a checker and `--view plane --light behind` or native pathtrace wall with sky help against a bright background. With actual uniform satin glass transmission=1 and roughness ~0.542, all three native previews are mostly uniform gray; the valid highly diffuse transmission is hard to distinguish visually from an opaque diffuse surface. Native export is correct, no confirmed engine defect. Hammered-glass studies had the same need for structured optical testing.
- **Proof:** [Acid-etched satin glass](../materials/glass/acid-etched-satin-glass/) exports an actual 2048² transmission map constant 255. [Independent physical pane proof](../materials/glass/acid-etched-satin-glass/optical.webp) uses these native exported height, tint and roughness maps in a 5mm closed pane, one frosted face and clear rear, IOR 1.5, transmission=1. Colored spheres/checker at 0.11–0.16m behind pane retain diffuse silhouettes; uncovered objects remain distinct. [Reproduction script](../materials/glass/acid-etched-satin-glass/optical-proof.py) is supplemental Blender Cycles, not Matdesk native rendering.
- **Proposal:** Add a native glass preview fixture with contrast checker/text, colored simple targets at near-contact and farther distances, explicit closed-pane thickness/IOR and front/back roughness settings. Use a standardized setup to distinguish opacity from rough transmission, while retaining current native sphere and defaults. This augments MDL-05/06; preserve export/legacy render parity.

### ~~MDL-17 — Fast sphere preview diagonal shading discontinuity on shallow parallel ribs (confirmed preview defect, P1)~~
> **Done.** Cause: the shade that relief throws was switched off abruptly along the line where the sphere turns from the window; maps and mesh were fine. It now runs on without a jump, on the cube too. Covered by a test with your repro graph. Quick 3D views change slightly along that line; exports do not. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.
- **Observed:** Single-face B-flute kraft's native fast sphere displays hard diagonal staircase discontinuities crossing multiple continuous flutes. Reproduced with `--detail 4` and with the isolated constant-color analytic wave graph, so not paper texture, UV tile seams or noisy PBR maps. Native path-traced sphere from exported maps has clean continuous flutes. Exact mechanism is not yet diagnosed.
- **Minimal repro:** [8-line wave graph](../materials/paper/single-face-b-flute-kraft/preview-repro.matdesk).
  ```sh
  matdesk --detail 4 preview-repro.matdesk --view sphere 896 fast.png
  matdesk preview-repro.matdesk --pbr 1024 1024 maps
  matdesk preview-repro.matdesk --final 640 640 final.png shape=sphere maps=maps samples=24 yaw=28 pitch=16 sky=studio backdrop=off
  ```
- **Evidence:** [Fast sphere (left) vs path-traced sphere (right)](../materials/paper/single-face-b-flute-kraft/preview-repro-comparison.webp), and [actual material fast sphere](../materials/paper/single-face-b-flute-kraft/fast-sphere-diagnostic.webp). Fast preview artifacts survive increased detail; exported height visibly tiles continuously. This is a preview-specific observed defect, not a demonstrated export regression.
- **Proposal:** Isolate fast renderer sphere normal/UV interpolation or self-shadow discontinuities with the minimal graph. Add an image regression fixture for periodic high-frequency relief across triangle boundaries. Workaround: native `--final shape=sphere`, slower but clean.

### MDL-18 — Documented heightfield limitation for deep piled surfaces (out of scope, not an engine bug)
 > **Documented limitation, not a feature request.** Owner confirmed 2027-01-01 that Matdesk produces materials, not meshes. Heightfields cannot represent undersides, true sides or overhangs. Mesh generation is outside the scope of this project.
- **Observed:** Detailed mixed river gravel V2 7.7/10 and V4 7.8/10 failed independent realism against actual photographs of 8–16mm rounded river stones. V4 used native `@RiverPebbles` with `flat=.83`, mixed mineral colors, per-pebble protrusion and 10.5mm height encoding. Native final ground at actual displacement still shows vertically stretched color on near-vertical pebble fronts, and adjacent masked boundaries lack true rounded side surfaces and occluded undersides. Top view and scale are closer, but the actual heightfield does not represent overhangs. This is not a broken PBR export or the same issue as MDL-17.
- **Reproduction:** [Original V4 workbench graph, diagnostic only, NOT approved](../qa/diagnostics/river-gravel-relief.matdesk).
  ```sh
  matdesk river-gravel-relief.matdesk --pbr 2048 2048 maps
  matdesk river-gravel-relief.matdesk --final 896 896 full.png shape=ground maps=maps samples=48 yaw=30 pitch=26 sky=studio backdrop=off
  matdesk river-gravel-relief.matdesk --final 640 640 low.png shape=ground maps=maps samples=24 yaw=30 pitch=26 sky=studio backdrop=off displace=.35
  ```
- **Evidence:** [Actual native 1.0 vs 0.35 relief comparison](../qa/diagnostics/river-gravel-relief-comparison.webp) (left genuine height, right reduced). Lowering displacement reduces visible side stretch but starts reading as embedded, unnaturally flattened gravel. Existing native `@RiverPebbles` outputs mask/height/tone/kind/vein/grain; no actual per-pebble mesh output documented by `--nodes RiverPebbles`. `pile` and solid primitives already exist.
- **Usage guidance:** Use the existing material maps for suitable viewing distances, avoid representing deep individual objects as perfect geometry in close grazing views, and use separately modeled/scattered geometry in the destination DCC when required. Keep the native exports and frozen hashes unchanged; no engine feature or bug fix required.

**Independent candidate verification:** built commit `9eda84f` with Rust 1.100.0 and `cargo build --release --locked`, reran all 452 maps and reproduced the MDL-01 dynamic threshold acceptance and [MDL-17 fast sphere before/after](../qa/diagnostics/mdl17-candidate-before-after.webp) (public v0.7.0 left, candidate right). Candidate compatibility is verified for this exact commit/binary; no claim about a later build or release.

### MDL-19 — Independent dielectric clear coat over a directional base (P2 feature request, 2027-01-01)
- **Observed:** Cured 3K 2/2 twill carbon-fiber epoxy laminate has a smooth continuous clear resin reflection over the directional carbon filament reflection. Manufacturer photos and finish description: https://www.easycomposites.co.uk/high-strength-carbon-fibre-sheet and https://acpcomposites.com/shop/brands/acp-composites/carbon-fiber-high-gloss-woven-sheets. Four original 80mm repeats with 2mm nominal tow pitch were examined (balanced 200gsm fabric and nominal 200tex tow give approximately 500 tows/m per direction). Public v0.7.0 V3 7.0 and V4 7.2, while independently tested candidate 9eda84f V4 7.6/10. Candidate exports eight maps including actual anisotropy and rotation; directional response now visibly changes, closing MDL-13. The remaining picture looks like printed glossy plastic or a single diffuse anisotropic woven lobe, not the separate smooth clear epoxy reflection of real laminate. Not approved, and no new frozen baseline. Also relevant to coated wood, clear-lacquered metal, glazed composites and automotive paint, where a clear top layer is distinct from the base.
- **Minimal reproducible feature check on 9eda84f**, not a defect in a documented supported channel:
  ```
  matdesk 1
  graph CoatProbe(coat: number 0..1=1 "Coat weight")
  out base_color=srgb(43,43,43)
  out roughness=.47
  out metallic=0
  out height=.5
  out normal=normal(height,.0001)
  out ao=1
  out anisotropy=.8
  out anisotropy_rotation=.25
  out coat_weight=$coat
  out coat_roughness=.10
  ```
  `matdesk CoatProbe.matdesk --pbr 64 64 maps` exports the eight supported maps, no coat weight/roughness. `--view sphere 256` for coat=0 and 1 generated identical PNG SHA-256 `2d0d15322c3c0be54a046be532ace1395a24e3f49da03ad2875eace07f897caf`. Native `--final 256 256 ... shape=sphere maps=128 samples=16` produced identical PNG SHA-256 `74125fb9239db5511ae39fd728a16a8fff716d293036e12915ea197fa5ce84f3`.
- **Proposal:** Optional independent coat weight and roughness (and IOR/normal where appropriate) in the material semantic contract, PBR export/metadata and fast/final preview. A dielectric isotropic top-lobe with energy-consistent layered attenuation over directional base is the needed distinction; do not encode baked highlight brightness in base_color or force arbitrary height. Test coat=0 bit-identical to legacy and 512+2048 frozen fingerprints; positive coat changes only proper channels/appearance. Destination DCC can use a layered Principled BSDF if maps do not encode coat. User scope is surface materials only; no mesh feature is proposed.

### MDL-20 — More coherent knit stitches and purl-return relief (P2 art/feature investigation, 2027-01-02)
- **Observed:** Four independently authored Aran cable wool studies (native `@CableKnit`, 3 two-strand cables across 180mm, 44 courses per 200mm), fine- to medium-weight undyed wool. Actual references https://www.drakes.com/en-kr/products/ecru-wool-aran-jumper and https://www.glenaran.com/cowl-button-neck-aran-sweater . V3 7.4, V4 7.5/10; V4 reducing twist relief and adding 57000 fine short `@Fuzz` hairs softened surface but did not fix pointed leaf-like individual knit strokes and smooth ladder-like purl gutters. The cable arrangement is recognizable; the flaw is yarn-loop visual anatomy versus real continuous overlapping rounded loops and textured purl return arcs. Not a defect in the existing operation's documented behavior, and not a mesh request. Do not promote the material.
- **Direct authoring repro:** `@CableKnit(seed=81,cables=3,crossings=4,courses=11,strand=3,braid=0,rib=3,gutter=.75,smooth=.50,lift=.62,round=.63,mirror=1,turn=0,uneven=.48,stitch=.69,plies=.34,fuzz=.38,gauge=.77)` with 180×200mm surface. Native 2K and sphere output produced successfully. The exposed `holes` output is yarn/stitch height-like topology (not a physical opacity map); current cable generator purl background uses convex horizontal bump arcs. Qualitative art investigation, not a claim that knitting is impossible in the engine.
- **Proposal:** Optional knit morphology controls or new loop relief generator with coherent continuous rounded loop legs/return arc overlap, more convincing reverse purl topology, consistent per-yarn origin for tone/fibre and soft compressed overlap at the cable crossings; offer control of strand/yarn radii, stitch density/twist and loft independent from overall cable dome. Model surface relief, not an actual 3D garment/mesh; preserve legacy defaults and exact frozen fingerprints. Reference-test native macro and normal maps vs actual stockinette/purl/cable wool. Complements MDL-15 rather than reopening its completed broken-twill support.

### MDL-21 — Optional owner-consistent embedded aggregate and flatter exposed cross sections (P2 art/feature request, 2027-01-02)
- **Observed:** Exposed Aggregate Concrete art study V1–V8 did not pass. V5 7.8/10, V6 7.2/10. Native layered Aggregate produces occasional crisp crescent/ring/shell interior outlines even on a single invocation (not only the author's multilayer graph). The minimal [graph](../qa/diagnostics/aggregate-owner/repro.matdesk), [cropped native flat/mask/tone/height](../qa/diagnostics/aggregate-owner/native-owner-crop.webp) and [proof](../qa/diagnostics/aggregate-owner/proof.json) reproduce this on both official v0.7.0 and development candidate 9eda84f with identical decoded 1024 flat pixels. The existing library generator uses scattered overlapping small and large shapes and splatter layering; overlap is an existing design choice, not a newly confirmed engine regression.
- **Request:** Optional non-overlapping/consistent top-solid owner mode for embedded aggregate with matched mask, height, mineral/owner IDs, size and flat-cross-section exposure (cement is continuous, partly embedded grains). Keep existing Aggregate semantics/defaults and all historical fingerprints unchanged. Packed hand-authored masks avoid nested rings but current study lacks believable internal mineral face variety; do not simply flood-fill the dense mask, which merges stones.
- **Acceptance:** New mode stable at 512/2048, no artificial inner closed rims in ordinary embedded stones, coherent owner color/height at contacts, natural shallow washed finish, physically bounded profile. Separate opt-in semantics, not mesh generation. Current study remains deferred, no new approved graph or fingerprints.

### MDL-22 — Optional textile/leather sheen lobe and maps (P2 art/feature request, 2027-01-02)
- **Observed:** Suede Leather V2 independently 7.8/10, V3 7.9/10, despite improved dense short nap and tracking. Actual Gazana and Tannery photos show brighter velvety grazing response and nap-dependent appearance; V3 actual native sphere and map-only folded preview remain too diffuse. This is not a heightfield/mesh request.
- **Minimal evidence:** [repro](../qa/diagnostics/sheen-lobe/repro.matdesk) and [proof](../qa/diagnostics/sheen-lobe/proof.json): generic sheen_weight and sheen_roughness outputs compile but 0 versus 1 render exactly identical decoded final PNG samples (256² 24 samples), on official v0.7.0 and independently built candidate 9eda84f. Neither exports sheen maps in standard PBR mode. Not a documented supported channel or an engine bug.
- **Request:** Opt-in fiber/cloth sheen or diffuse retroreflection lobe with documented sheen weight and roughness (plus optional sheen color), native fast/final response and explicit export mapping where supported. Defaults zero preserve all existing graph outputs and hashes; validate against grazing light on one folded material with a single map changed from 0 to 1. No fake baked rim, mesh scope, or rebaseline of prior recipes. 
- Suede study deferred, no new approved graph/fingerprints. [Actual V3 detail](../qa/diagnostics/sheen-lobe/v3-detail.webp) and [map-only folded preview](../qa/diagnostics/sheen-lobe/folded-preview.webp).

### MDL-23 — Native preview support for exported subsurface map and thickness-aware diffuse translucency (P2 feature gap, 2027-01-02)

- **Observed:** Native transmission makes a useful effective translucent approximation for approved alabaster, wax paper and plant tissue, but real gypsum/skin/wax/leaves scatter diffusely rather than behave as rough glass. The engine guide lists subsurface as an optional exported map describing glow; both tested engines export it. Native fast and final renderer currently load roughness/metallic/transmission/opacity but not subsurface; no visible response was observed. This is a preview/semantic feature gap, not a changed-output regression or request for mesh generation.
- **Controlled evidence:** [tiny original probe graph](../qa/subsurface-native-probe.matdesk) and [SHA-256 comparison proof](../qa/subsurface-native-probe.json). On official v0.7.0 and candidate 9eda84f, vary only sss=0 versus sss=1 (out subsurface). 256×256 exported subsurface maps differ, but native backlit plane images and final wall rendering (256, 16 samples, rear lamp) are each byte-identical within and across both engines. No new material baseline is recorded for the probe. The current approved alabaster graph deliberately uses an effective transmission map and a separate approximate diffuse 8mm slab demonstration, not an unsupported SSS claim.
- **Request:** Render existing exported subsurface weight natively in fast/final preview via an opt-in diffuse/translucent lobe, with physically motivated optional mean-free-path/color and material/geometry thickness controls where available. Keep default/absent or zero map behavior bitwise unchanged and do not conflate ordinary clear refraction, opacity cutouts, and diffuse light transport. Acceptance: same probe changes native backlit output for nonzero SSS without changing unrelated output maps; compare thin warm gypsum slab and leaf/wax under equal physical lights, and rerun all frozen 512/2048 fingerprints. This is a material preview/semantic feature, not a full spectral solver or new mesh request.

## Material-by-material stress-test log

Update this log as every new material is reviewed and approved; record a new issue only if evidence supports it. Older issues can be re-tested and closed against newer engine releases. Failed art directions are not engine defects.

| Approved material | Review | Engine feedback / outcome |
|---|---:|---|
| Cream Travertine | 8.5 | MDL-01 field-driven thresholds; procedural stratification verified |
| Rubber Coin Flooring | 8.5 | MDL-04 physical placement; MDL-06 lighting |
| Hexagon Stone Pavers | 8.3 | MDL-04, MDL-08 seam-metric comparison |
| Cork Board | 8.5 | MDL-07 compression/packing control |
| Crackled Fish Scale Tiles | 8.5 | MDL-02/03 scallop construction, MDL-05 preview workflow |
| Burlap Fabric | 8.2 | Positive: actual 2K opacity and deterministic export |
| Recycled Kraft Paper | 8.3 | MDL-09 sub-percent micro-flecks |
| Galvanized Steel | 8.1 | MDL-10 stable crystal regions; nearest-source workaround |
| Old Red Brick | 8.2 | MDL-08 reaffirmed (joint-edge comparison); no new confirmed defect |
| Cream Terrazzo | 8.1 | MDL-11 measured polygon-mask cost; MDL-07/08 packing and near-uniform AO evidence; 12/12 new regression hashes verified |
| Lime Plaster | 8.2 | No new engine defect; six 2K maps, clean repeat, 12/12 new regression hashes matched |
| Brushed Stainless Steel | 8.0 | MDL-13 anisotropy export/render gap; physically restrained scalar-BSDF approximation, 12/12 hashes verified |
| Weathered Asphalt | 8.3 | Positive: compacted mixed aggregate with clean visual repeat, all six 2K maps and 12/12 new fingerprints; no new confirmed issue |
| Natural Tan Leather | 8.2 | Positive: fine hide grain, 2K clean repeat and 12/12 regression; stretched Hide unsuitable for this target, not a node bug |
| Lichen-Covered Granite | 8.2 | Positive: thin crustose areoles, nested permanent masks, clean periodic join, six 2K maps and 12/12 new fingerprints; no confirmed defect |
| Rippled Sand | 8.2 | Positive: native @WindRipples at actual shallow relief (4.235mm), 12-degree grazing light reveals realistic morphology (MDL-06); six 2K maps and 12/12 new fingerprints matched, no new confirmed defect |
| Black Slate | 8.1 | Positive: physically stepped slate terraces, clean 2K repeat; MDL-08 ratio vs absolute edge differences, 12/12 new fingerprints verified |
| Cast Iron | 8.2 | Positive: actual sub-mm cast texture and 117µm height range; MDL-08 ratio vs tiny AO edge differences, 12/12 new fingerprints verified; no new confirmed bug |
| Green Zellige Tiles | 8.1 | Positive: smooth hand-glazed face separated from irregular edges, native tile repeat; MDL-08 actual boundary matches joints; six 2K maps, 12/12 new hashes verified |
| Aerated Concrete | 8.1 | Positive: variable millimeter-scale cellular cavities, coherent physical 2K repeat, normalized field radius workaround (MDL-01); 12/12 new hashes verified |
| Rusty Steel | 8.2 | Positive: restrained 171µm oxide relief; fully oxidized surface nonmetallic with near-uniform AO; six 2K maps and 12/12 new fingerprints verified |
| Old Whitewashed Plaster | 8.1 | Positive: actual thin coating loss and differentiated substrate relief, continuous 2K repeats; 12/12 new hashes verified, no new confirmed defect |
| Green Linoleum | 8.0 | Positive: fine pigment mixing on physically flat satin sheet, 60µm relief; six 2K maps and 12/12 new hashes verified, no new confirmed defect |
| Ochre Star Tiles | 8.1 | Positive: original flat geometric cement pigment and periodic joints; MDL-08 true boundary effect, 12/12 new fingerprints verified |
| Blue-Fleck Rubber Flooring | 8.0 | Positive: compressed granulate with true embedded color chips and 0.151mm relief, MDL-07 authoring; 12/12 new fingerprints verified; no new confirmed bug |
| Poured Concrete | 8.2 | Positive: varied sparse air cavity openings with smooth cement paste; six 2K maps and 12/12 new hashes, no new confirmed defect |
| Frosted Glass | 8.3 | Positive: genuine 2K transmission; physical 5mm glass proof shows correct diffuse privacy blur; MDL-16 native preview fixture, 14/14 new exact fingerprints |

| Old Clay Roof | 8.0 | MDL-08 actual boundary agrees with course joints; V4 smoothed overlap lips; mid-distance heightfield only; 12/12 new exact hashes |
| Corrugated Cardboard | 8.1 | MDL-17 isolated fast sphere discontinuity; native final sphere clean; true 6.4mm flute pitch, 2.543mm relief, 12/12 new exact hashes |

| White Subway Tiles | 8.1 | MDL-17 minor fast sphere triangles; native final sphere smooth. MDL-08 joint comparison; six 2K maps, 12/12 new hashes |
| Polished Gray Granite | 8.1 | Positive: fine intergrown angular crystals and 15.89µm polished relief; six 2K maps, 12/12 new exact hashes; no new confirmed defect |

| Steel Diamond Plate | 8.1 | Positive: physically sized raised rolled studs and differential surface wear; six 2K maps, 12/12 new exact hashes; no new confirmed defect |

| Bamboo Slat Mat | 8.2 | Positive: genuine 2K opacity with 9.43% fully open gaps; MDL-17 fast sphere artifact rerendered cleanly with final; 14/14 new exact fingerprints |

| Woven Wire Mesh | 8.2 | Positive: actual 65.89% opening matches 66% physical reference; V2 corrected graph depth headroom, opacity + 14/14 exact hashes; native final sphere and wall, no new engine defect |

| White Marble | 8.0 | Positive: varied asymmetrical fine vein clusters and 8.55µm polished relief; 12/12 new exact hashes, no new confirmed engine defect |

| Black Powder Coat | 8.4 | Positive: measured 56.39µm fine cured dielectric coating; six 2K maps and 12/12 new hashes; no new confirmed defect |

| Terracotta Floor Tiles | 8.0 | Positive: old-style lightly weathered clay, 4.44mm actual relief; MDL-08 joint edge comparison; 12/12 new hashes official and candidate 9eda84f |

| Gray Wool Felt | 8.0 | Positive: nonwoven dense subtle fibers, 75.36µm actual relief; 12/12 new hashes official and candidate 9eda84f. No new confirmed defect |

| Concrete Block Wall | 8.2 | Positive: authentic pressed dense aggregate, physical 390x190mm block + 10mm mortar; 6.35mm relief; 12/12 new hashes public and candidate 9eda84f |

| Corrugated Metal | 8.1 | Positive: true 76×18mm rounded profile and continuous zinc crystal bands; V3 reduced edge deltas, 12/12 new hashes public and candidate 9eda84f. Material surface only. |

| Sandstone Pavers | 8.1 | Positive: slab-local sedimentary lamination, fine quartz grain, 600×300mm pitch, 3.59mm relief; 12/12 new hashes on release and candidate. No new defect. |

| Orange Peel Paint | 8.2 | Positive: coalesced multiscale spray droplets under continuous latex, 0.636mm relief; exact 12/12 new fingerprints on release and candidate. Native grazing-light render useful; sphere highlight clipping is existing MDL-06. No new defect. |

| Old Laid Paper | 8.1 | Positive: 1mm laid wire and 25mm chain-line shallow impressions; native grazing reveals distinction, 66.53µm relief; exact 12/12 new fingerprints. No new defect. |

| Asphalt Roof Shingles | 8.2 | Positive: three-tab 305mm by 127mm exposure, bonded dense ceramic granules and 3.98mm shallow lap relief, exact 12/12 new hashes. No defect. |

| Acoustic Ceiling Tiles | 8.3 | Positive: 600mm panels and 24mm grid, fine irregular fissures, 3.31mm maximum relief; exact 12/12 new hashes. Material surface only; no new defect. |

| Reeded Glass | 8.5 | Positive: actual 12.7mm parallel curved ribs, 1.190mm profile, seven maps incl transmission 1. Explicit DCC optical proof and native candidate --light chart corroborate directional refraction (MDL-16 positive retest); 14/14 new fingerprints. No new defect. |

| White Penny Tiles | 8.2 | Positive: 19.05mm porcelain discs and ~3mm grout on hex stagger, 0.691mm relief; 12/12 new fingerprints. No new defect. |

| Expanded Metal | 8.1 | Positive: 20×10mm pitch, 2mm nominal continuous bonds, 60.108% measured open area via opacity; 14/14 exact new fingerprints. Material only; no new defect. |

| Hardboard Pegboard | 8.2 | Positive: compact brown fibre face, 7.14mm holes/25.4mm pitch, 6.214% measured open area verified by opacity, 14/14 new fingerprints. Front material only; no new defect. |

| Birch Plywood Edge | 8.2 | Positive: 13 alternating ~1.38mm veneers per 18mm edge, distinct side/end grain, native single-edge proof, 63.43µm relief. 12/12 exact new fingerprints; no defect. |

| Cane Webbing | 8.2 | Positive: six-way octagonal cane lattice with 12.7mm pitch, 2.1–2.4mm ribbons, 30.636% alpha-weighted open area and 1.652mm encoded height. Seven maps at 512 and 2048, 14/14 exact new fingerprints on reference and candidate. No new defect; no mesh or reverse-side claim. |

| Tactile Paving | 8.2 | Positive: molded 6×6 shallow blisters on 400mm buff concrete slabs, 4.870mm measured mean crown rise, 8.595mm total relief. At 512 a normal edge ratio 4.09 comes from intended tile joint (edge 13.974 vs center joint 13.867); 2K normal edge lower than global interior. Exact 12/12 new fingerprints. No defect or accessibility certification. |

| Aged Brass | 8.0 | Positive: light satin chemical tarnish and fine cross-burnishing; 11.526µm measured relief. Single-layer effective metallic approximation, not independent lacquer coat. Pathtraced sphere on studio light distinguishes known MDL-06 quick-view pink environmental reflection. Exact 12/12 new release and candidate fingerprints. No new defect. |

| Acoustic Foam | 8.1 | Positive: 304.8mm foam panels, eight triangular ridges each, 16.842mm interior relief span and cellular microtexture. 512 normal seam ratio 14.26 expected from panel joints (edge 78.48 vs center 78.80); 2K absolute edge lower than center joint. 12/12 exact new fingerprints. Front surface only; side/end geometry and acoustic performance not claimed. No new defect. |

| Peeling Red Paint | 8.1 | Positive: shallow faded red adhesion failure, coherent irregular dark rust-loss islands, localized blister edges. 1.892mm measured range; uses @Peeling, @RustBloom and localized oxide. Exact 12/12 new fingerprints; no heavy detached curl geometry and no defect. |

| Woven Plastic Sack | 8.3 | Positive: 40×36 flattened tape interlace, optional green warp marker, actual 0.4575% open alpha and 0.479mm height. Seven maps, 14/14 exact new fingerprints. Neutral native pathtrace avoids MDL-06 overexposure. No new defect or separate optical transmission claim. |

| Embossed Wallpaper | 8.2 | Positive: original double-lozenge and petal emboss, 0.394mm actual relief, fine matte paper coating. Exact 12/12 new fingerprints; no defect. |

A fresh independent second-pass [quality audit](QUALITY_AUDIT_2027-01-02.md) retained 44/55 and flagged 11 historically approved materials for artistic improvement. Distinguish art rework from confirmed engine defects. The regression gate now supports frozen originals and separately identified new authoring revisions; no reset of old output hashes.

| Lichen-Covered Granite revision 2 | 8.0 | Second-pass quality improvement: original fresh score ~7.6, rework V3 adds dark prothallus, varying angular chartreuse areoles and dark puncta, refined granite. Both original and revision 512/2048 pass reference and candidate 24/24. 12 new revision fingerprints, original immutable; not a new material family. No new engine defect. |

| Aerated Concrete revision 2 | 8.1 | Second-pass improvement: original 7.6, internal V4 irregular partly connected openings and rough darker cavity interior, reduced symmetric rim. ~1.15mm measured total range. Original+new 24/24 reference/candidate maps; 12 new revision fingerprints, original immutable. No new defect. |

| Old Whitewashed Plaster revision 2 | 8.0 | Second-pass improvement: original ~7.6, feathered and fragmented chalk residue, aged exposed earth, localized cracks and 2.666mm measured relief. Both original and new recipes pass 24/24 on release/candidate; 12 additional revision maps, no new family or defect. |

| Lava Stone | 8.0 | Positive: honed vesicular volcanic stone, repeated 6 asymmetric/connected pore stamp variants, 2.060mm total encoded relief. 12/12 exact new fingerprints. Heightfield does not represent undercut through cavities; no new defect. |
| End Grain Oak Floor | 8.0 | V3 corrected growth rings, dotted earlywood vessels and radial rays; actual 0.957mm relief. Grid seam ratios high but equivalent 512 midpoint joints within 0.21 sample on normal; 2×2 visually clean. Voronoi periods currently limited to 1024, known constraint, no new confirmed defect. 12/12 exact reference and candidate. |
| Crocodile Embossed Leather | 8.1 | V4 unified compressed cell lattice, shallow 0.309mm relief and recessed grain in brown cowhide. 512 AO x seam ratio 3.05 but actual step 0.0703 equals center joint; tiling visually clean. 12/12 exact reference/candidate. No new confirmed defect. |
| Knockdown Plaster | 8.0 | V3 distinct flat knife-pressed caps with granular rounded spray between, 1.141mm actual relief, 512 maximum seam ratio 1.190; 12/12 maps exact both engines. No new confirmed defect. |
| Board Formed Concrete | 8.1 | V7 natural variable sandblasted wood grain transfer, cathedral/knot areas, intermittent positive flash; 152mm courses, 6.583mm total encoded relief. 512 y base seam ratio 5.71 expected course joint, actual step 10.21 vs midpoint 11.66; 12/12 exact both engines, no new confirmed defect. |
| Cotton Canvas | 8.0 | V7 true paired warp / single-fill max-union crimp geometry after six morphologic iterations, nominal 76×28 threads/in, .105mm encoded relief, 512 seam max 1.134 and 12/12 exact both engines. Demonstrates custom paired plain weave graph, no new confirmed defect. |
| Exposed Aggregate Concrete (deferred) | 7.8 best | V1–V8; native aggregate overlap creates shell-like rings; V6 flatter packed masks 7.2, V7 merges clusters. Standalone probe exact on both engines; optional MDL-21 owner-consistent exposure mode, no new approved recipe/baseline. |
| Tin Ceiling Tiles | 8.2 | Original geometric pressed steel with 24in panels, 10.155mm actual relief and path-traced metallic response. 512 normal x/y edge ratios ~9.86 match real panel joint (22.68/22.69 vs equivalent center 22.68/22.69). 12/12 exact both engines. No new defect. |
| Leaded Stained Glass | 8.1 | Native colored transmissive fields and opaque lead, 90.469% transmission coverage, 2.299mm total relief. Actual independent closed-pane optical proof from exported maps (tinted/distorted checker and opaque lead). 512 normal seam steps 9.650/9.689 match center lead 9.485/9.499. Seven maps, 14/14 exact both engines. No new confirmed defect. |
| Suede Leather (deferred) | 7.9 best | Short dense nap V3 corrects felt-like wisps, but no native fiber grazing sheen; generic sheen 0/1 exact no-op on both engines. Optional MDL-22, no new approved recipe/baseline. |
| Painted Beadboard | 8.4 | Actual rounded bead and V-joint on 63.5mm wall boards, 2.203mm relief, 512 normal x outer step 16.771 vs interior 16.554–17.383; 12/12 exact both engines. No new defect. |
| Venetian Plaster (deferred) | 7.8 best | Fine polished marmorino: V1 7.5, V2 7.7, V3 7.5, V4 7.7, V5 7.8. At 1m repeat, smooth mineral surface and variable polishing are plausible, but localized trowel-transfer/compression detail remains too diffuse or repeatedly stamped. V5 deterministic at 512; seed and polish affect intended maps; no confirmed engine defect or new approved baseline. |
| Expanded Polystyrene Foam | 8.0 | Molded EPS face, nominal 0.9–3.7mm packed soft elliptical beads fused along contacts; actual 0.146mm relief and 1.068 maximum seam ratio; 12/12 exact both engines. No confirmed engine defect; public shade is a scalar, integer random IDs require quantization. |
| Perforated Metal | 8.2 | Black powder-coated punched round-hole front face; 3mm holes, 5mm 60° pitch, actual opacity weighted open area 32.640%, 0.084mm opaque face relief, 7 maps and 14/14 exact both engines. Actual native path-traced sphere and checker alpha proof; thickness not represented. No new defect. |
| Sandpaper | 8.2 | Brown P120-style resin-coated aluminum oxide, photographed macro/SEM, 12.5mm physical tile with nominal 81–206µm particles and 0.103mm relief; 12/12 exact both engines, max seam 1.096. AO min radius .1mm observed and documented; no new confirmed defect. |
| Fluted Ceramic Tiles | 8.1 | Teal/sage gloss, 300×100mm tile, 20 molded vertical ribs at 15mm pitch, 2mm grout, 4.514mm relief. 512 normal outer MAE 42.461/54.420 vs equivalent internal 41.889/53.119, 2048 1.227/1.263 vs 1.232/1.279; expected grout. 12/12 exact both engines; no new defect. |
| Tartan Fabric (deferred) | 7.8 best | Original 160×160 yarn-dyed 2/2 twill; V4 public diagonal crimp improved but overly regular flat fibers. Actual development @SpunCloth candidate 7.2 (orthogonal ribbons and crinkled noise). Reinforces MDL-15 continuous rounded twill and coherent fiber/yarn ownership. No new approved baseline. |
| Basketball Cover | 8.1 | Matte molded orange rubber, 2.5mm staggered pitch, tapered irregular domed pebbles, 0.453mm relief. 512 y outer normal MAE 11.260 vs equivalent internal 11.642/11.551/11.770; 12/12 exact both engines. Surface only, no channels. No confirmed defect. |
| Woven Wicker | 8.0 | Buff stripped willow open randed surface, 24mm upright pitch / 4mm weavers, 8.517% true alpha gaps; 3.393mm relief. 512 y normal outer 32.154 vs same phase interiors 23.583–50.758, opacity 56.795 vs 48.363–137.775; intentional row gaps. 14/14 exact both engines; no confirmed defect. |
| Tire Tread | 8.0 | Generic black rubber, original non-branded groove/sipe layout, contact scuffs, actual 6.276mm relief. Native steep-wall striation is existing MDL-18 heightfield scope, not a new defect. 12/12 exact both engines, max seam ratio 1.039; visual surface only, no real tire engineering. |
| Fossil Limestone | 8.0 | Four iterations against real Petit Granit/honed fossil limestone. Replaced regular dots and polygon stamps with dense irregular bioclasts and partially dissolved fossil cross-sections. 0.03475mm relief, max seam 1.041; 12/12 exact both engines. No new confirmed engine defect. |
| Rammed Earth | 8.2 | Actual Sinai earth wall refs, nine uneven compacted soil lifts, quartz grit, optional shallow shutter seam; 3.658mm relief. Intentional 512 x normal seam ratio 5.163 becomes 0.877 with formwork=0; at 2048 1.126/0.967. 12/12 exact both engines; no confirmed defect. |
| Herringbone Brick Pavers | 8.1 | Mixed ironspot fired clay, 200×100mm nominal pavers, 4.2mm recessed sand joint, aligned wirecut pits; 7.370mm height range. 512 wrap normal 48.090/47.876 vs internal equivalent joints 47.236–48.849/48.229–48.697. 12/12 exact both engines; no confirmed defect. |
| Green Soapstone | 8.1 | Fine green-gray honed talc-rich matrix, elongated tapered carbonate vein paths, local brighter intersections; 0.02203mm relief, max seam 1.144. 12/12 exact both engines; no defect. |
| Cotton Corduroy | 8.1 | Medium 8-wale 3.175mm pitch cotton with actual woven valley and 63k candidate tapered fiber stamps; 0.73022mm relief, max seam 1.126. Native 2048 export 5.50s reference / 5.46s candidate (single local regression case; not a benchmark). 12/12 exact both; MDL-22 optional textile sheen existing, no new confirmed defect. |
| Octagon Dot Mosaic | 8.5 | Original matte ivory octagonal pressed ceramic with gloss black dot accents, shallow gray cement and realistic small arrises; 1.270mm relief, max seam 1.047. 12/12 exact both; no defect. |
| Wind Packed Snow | 8.1 | Shallow directional wind crests, compact fine granules; actual 14.303mm relief, max seam 1.079. Native finals with adjusted exposure/raking light show real high-albedo surface, no baked shadows/SSS or volume. 12/12 exact both engines; no confirmed defect. |
| Polished Concrete | 8.2 | Salt and pepper light grind, flush fine aggregate, rare larger cross-sections with patchy exposure, 0.1888mm relief, max seam 1.047. Native 2048 reference 11.14s/candidate 8.97s single local regression case, not benchmark. 12/12 exact both; no confirmed defect. |
| Prismatic Acrylic | 8.2 | Original 45-degree 4.7625mm female conical prism lattice, 1.216mm relief, seven maps incl transmission=1. Actual closed acrylic optical diagnostic and candidate MDL16 chart show fine image breakup, no photometric claim or mesh deliverable. 14/14 exact both; max seam 1.073, no confirmed defect. |
| Perforated Leather | 8.3 | Real black upholstery reference, 1mm apertures on 3mm staggered pitch, 10.0788% actual open opacity, opaque-region relief .0831mm, max seam 1.024. Native final shows actual rear through holes; separate backing/sidewalls belong to DCC. 14/14 exact both engines; no confirmed defect. |
| Speckled Enamel | 8.4 | Actual vintage and manufacturer pot reference, dark glossy vitreous coating with fine irregular pale droplets, .02666mm relief max seam 1.256; native pathtraced sphere avoids known quick-view rim response. 12/12 exact both, no new defect. |
| Portuguese Stone Paving | 8.0 | Original unequal curved bands of whole cream limestone and dark basalt setts, 46mm nominal pieces; periodic shared coordinate warp preserves owner colors and produces irregular hand-cut footprints. 5.884mm actual height, max seam 1.043, 12/12 exact both. No confirmed defect. |
| Natural Salt Crust | 8.1 | Dry white halite playa, 1–2m irregular cells and raised uneven ridges, 1–3cm clots. 47.479mm actual relief. 512 AO/normal Y seam ratio 1.525/1.425, at 2048 absolute Y steps within ordinary interior rows (6.833/11.548). Visual 2×2 clean; 12/12 exact both engines. No confirmed defect. |
| Flint Spar Dash | 8.1 | Crushed 3–8mm flint in exterior mortar, native @Chippings 7200 candidates and smaller fragments, 3.6165mm actual encoded relief. Seed and embedment vary all five variable maps; max seam ratio 1.153; 12/12 exact both engines. No confirmed defect. |
| Natural Slate Roof | 8.1 | Nominal 500×250mm slate, 205mm courses with 5mm side joints, 11.257mm actual total height relief (not thickness). V1 naive seam Y height 27.81 due legitimate periodic nosing; V2 shared layout phase puts raster edge inside slabs, max seam 1.154 and 2×2 clean. Native raking pathtrace confirms overlap. 12/12 exact both engines. No confirmed defect. |
| Raw MDF | 8.2 | Factory-sanded compressed wood fibers, 0.046661mm face relief, optional cut-edge 0.207996mm. @Felt cap correctly enforced. Max seam 1.071; face AO nearly white at 512 (253–255 at 2048), not a defect. 12/12 exact default and separate 12/12 edge=1 candidate check. Board proof uses actual native exports. |
| Copper Standing Seam Roof | 8.1 | Three 530mm pans, 26.444mm total encoded rib/settlement height. Mature green patina default metallic=0, fresh mode mean metallic 99.84% at 2048. 12/12 exact default and separate 12/12 age=0 both engines; max seam 1.251. Expected oxidation constant warning at mature default, no confirmed defect; genuine structural undercut out of material scope. |
| Natural Coir Mat | 8.1 | 125k native cut bristles + 23k bent fibers, 2.416mm surface relief instead of full 17mm thickness; dense mask saturation expected. Max seam 1.060. 12/12 exact both; one local 2048 case public 22.88s vs candidate 22.54s (not general benchmark). Heightfield micro-webbing is known limitation, no confirmed defect. |
| Charred Wood (Yakisugi) | 8.0 | Narrow interrupted checks and continuous native split wood grain, moderate burn, 3.877mm total encoded surface/board joints. 512 seam peak 1.745; all 2048 absolute wrap jumps below interior P99, visual 2x2 clean. 12/12 exact both engines. No confirmed defect. |
| Natural Pumice | 8.0 | Pale weathered vesicular stone: irregular shallower cavities, mineral flecks and tan weathering, 2.4405mm total encoded relief, max seam 1.027. 12/12 exact both; one local 2048 case public 17.61s vs candidate 8.05s (not general benchmark). Residual steep pore wall stretch is heightfield scope, no confirmed defect. |
| Polished Chrome | 8.8 | Measured Cr visible F0 .555, true mirror proof with reflected checker. Actual 0.17874µm surface relief, seed/wear change height/normal/roughness; base/metallic/AO constant physically appropriate. Max seam 1.045. 12/12 default, 12/12 wear=.82 and one 16bit RGB normal exact using FFmpeg decode (range X 32735–32798), default 8bit only 127–128 due real microscopic slope. Quantization observation, no engine defect. |
| Oil Spot Glaze | 8.3 | Iron-rich glossy ceramic with inner crystal domains and static blue-gray rims, 0.07093mm relief, max seam 0.872. 12/12 exact both; local 2048 one case public 23.74s candidate 9.70s (not general benchmark). Real view-dependent spectral iridescence would require an advanced optical material, not falsely baked; no confirmed defect. |
| Bead Blasted Aluminum | 8.2 | Real 90–150µm glass bead medium-fine satin finish, measured approximate Al F0 .906/.915/.922, 10.937µm total relief, areal mean abs height 1.197µm and roughness mean .431. Max seam 1.140. 12/12 exact both engines, no confirmed defect. |
| Buff Firebrick | 8.3 | Clean/new buff refractory face nominal 228.6x63.5mm with 2.5mm near-flush joints, 1.628mm actual relief, max seam .881. Soot is context-free adjustable stain, not airflow-aware actual aged firebox; default approved only. 12/12 exact both engines; no confirmed defect. |
| Gypsum Board | 8.2 | Native face paper and cut core as independent PBR modes; 0.059mm and 0.675mm measured encoded relief, 1.024 maximum seam ratio. Separate Blender board application proof; no engine defect. Core=1 independently exact at both resolutions. |
| Wood Wool Board | 8.1 | V3 pressed angular mineral-coated shavings correct loose tubular V1/V2; 2.671mm relief, 1.162 max seam. No true undercuts or acoustic performance claim; no confirmed engine defect. |
| Roman Stone Mosaic | 8.2 | Whole 11mm tesserae original motif; 1.854mm relief. V2 aligned course seam 3.338; V3 periodic phase 1.153 and 2048 edges below interior p99. No confirmed engine defect. |
| Black Breccia | 8.2 | V4 three-scale angular calcite cement and crushed clast zones, 15.694µm relief, max seam 1.487; 2048 edge means under p99; actual polish parameter response verified. No confirmed engine defect. |
| Tatami Rush | 8.1 | 320 compressed horizontal rushes and 28 warp groups, .379mm relief; 512 y normal outer 16.116 vs same-phase 14.699–21.056, 2048 same-phase 42.336–51.358 vs 45.962 outer. Clean repeat. No confirmed engine defect. |
| Ribbed Clay Block | 8.3 | 375x238mm front, 22 keyed grooves; 5.038mm total relief. V2 aligned bed seam 2.085; V4 phase max 1.515 and 2048 edge means under p99. No confirmed engine defect. |
| Matte Molded Plastic | 8.3 | 18mm tile, actual Sa 2.859µm vs published reference 2.872µm, RMS slope 7.887°; 31.988µm relief. Near-white AO edge mean .0039 LSB at 512/.0181 at 2048; all other seam ratios ≤1.083. No confirmed engine defect. |
| Mottled Bakelite | 8.1 | V3 subdued pigment/filler mottles instead of resin marbling, 14.740µm relief, max seam 1.058. Native final sphere avoids fast-preview halo; no new engine defect. |
| Knurled Brass | 8.3 | 1mm nominal raised diamond, .422mm relief, 512 normal edge 25.449/13.491 matches same-phase 25.166–25.326/13.554–13.665; 2048 likewise. Actual scaled knob proof using normal maps only, no mesh claim. |
| Chain Link Fence | 8.1 | V3 elongated interlocking hooks, 89.724% real opacity open; opaque 3.800mm relief, 1.132 max seam. Seven maps incl opacity. Front face alpha only, no wire volume or new confirmed defect. |
| Diamond Quilted Fabric | 8.2 | V2 continuous seam depressions and asymmetric padded chambers; 35mm pitch, 2.5mm stitch spacing, 3.183mm relief, 0.921 max seam. Native @Cloth repeats capped at 256, authored explicit 540 repeats; consider high-frequency cloth convenience with antialiasing, no confirmed defect. |
| Hammered Copper | 8.1 | V3 broad overlapping shallow original hammer facets with soft shoulders, 12.7mm nominal pitch and .803mm relief; 1.308 max seam, 2048 wrap means below p99. No new confirmed defect. |
| Peeling White Wood | 8.0 | V5 longer grain-aligned interrupted checks and local paint losses, doubled underlying grain contrast, nonuniform raised film margins. Six 120mm boards, 2.972mm relief, max seam1.149; 2048 wrap means below p99. No confirmed defect. |
| Crazy Flagstone Paving | 8.0 | V3 selective two-scale shared fracture field, angular individual slabs and smaller fillers, width-varied joints, 16.369mm relief, maximum 512 seam1.257; 2048 wrap below p99. Heightfield sidewall limitation only; no confirmed defect. |
| Ostrich Leather | 8.0 | V4 original asymmetric follicle tissue, offset narrow slit, tapered irregular quill profile and fine creases; 200mm tile, 1.600mm relief and 1.169 max seam. Native surface only, no provenance or confirmed defect. |
| Blue Anodized Aluminum | 8.3 | V2 actual chemically etched grains and rare inclusion pits, effective dyed-metal PBR, 32mm tile, 5.582µm relief, Sa .515µm, max seam1.159 and 2048 wrap below p99. Dye parameter changes base_color only. Native layer spectral optics optional semantic, no confirmed defect. |
| Honed Green Serpentine | 8.2 | V7 two angular generations of cross-cut filled faults with abrupt displacement and ~5–10mm green mineral ownership; 1.6m tile, 17.943µm relief, seam1.240, 2048 absolute edge below p99. No confirmed defect. |
| Hand-Laid Gold Leaf | 8.0 | V5 nominal 80mm leaf repeats, sparse tapered/forked folds and discontinuous overlapping edges, 1.877% weighted exposed bole, 188.721µm substrate/crease relief (not leaf thickness), max seam1.006. Texture-only; loose flaps outside scope, no confirmed engine defect. |
| Epoxy Flake Garage Floor | 8.5 | V2 physically thin 2–7mm torn polymer chip flakes in effective resin sealer, 9400 total buried/surface candidates with shared top ownership. .2034mm relief, max seam1.200, 2048 below p99. Optional separate clearcoat semantic not confirmed bug. |
| Wheel-Thrown Terracotta | 8.3 | V3 shallow circumferential hand-pull and pressure traces on unglazed fired clay, .42×.18m UV (134mm vessel diameter); .6735mm relief, AO seam1.431 at 512, 2048 abs edges below p99. Native maps used in actual scaled vessel proof. No mesh deliverable or confirmed defect. |
| Painted Woodchip Wallpaper | 8.1 | V3 950 main/1900 fine candidate hidden wood slivers, softened paper drape, .629mm relief, max seam1.334 and 2048 wrap below p99. Native wall/raking actual proof. No confirmed engine defect. |
| Silver Duct Tape | 8.0 | V3 closed PE film over subtle 52×48 scrim imprint, 50mm tile, 60.008µm relief, max seam 1.116, actual 2K wrap below p99. Physically mapped wrapped-swatch proof, no adhesive side or mesh, no confirmed defect. |
| Speckled Stoneware Glaze | 8.3 | V3 sparse irregular mineral speckle blooms under satin cream glaze, 160mm tile, .152mm actual relief, max seam 1.023 at 512 and absolute 2K wrap means below interior p99. Actual native-map vessel proof, no confirmed defect. |
| Hot-Rolled Steel | 8.2 | V3 adherent blue-gray mill scale and local exposed metal, 200mm tile, 30.402µm actual relief, max seam 1.009; 2K wrap means below p99. Effective single-layer oxide/metal PBR, no new engine defect. |
| Broom-Finished Concrete | 8.0 | V2 fine/medium cured masonry finish, irregular parallel bristle strokes in paste, 500mm repeat, 1.643mm total encoded relief, max seam 1.005 and 2K wrap below p99. Coarse variant would need more broken grooves/grit. No confirmed defect. |
| Natural Mica Schist | 8.1 | V5 folded natural split foliation, aligned mica and quartz lenses, 220mm tile, 2.922mm relief; max seam 1.158 512, 2K wraps below p99. Slightly softened extreme microfacets; no new confirmed defect. |
| Sintered Bronze | 8.1 | V4 compact fused rounded powder grains with visible recessed pores, 12mm tile, 161.18µm actual relief, max seam1.290 AO; 2K wrap below p99. True undercut/interconnected voids require geometry; visual surface only, no filtration claim. |
| Weathered Lead Sheet | 8.3 | V3 mature matte pale gray patina with irregular runoff and droplet traces, 360mm tile, 98.874µm true relief, max seam1.077; all 2K wraps below p99. Effective single-layer surface only, no seams or chemical simulation. No confirmed defect. |
| White Quartzite | 8.1 | V4 fused pale angular quartz crystals with subtle relict bedding, tile145mm, 1.3465mm true relief, max seam1.265 and all 2K wrap means below p99. No loose-grain binder, no confirmed defect. |
| Molded Paper Pulp | 8.0 | V3 irregular lightly compressed clumps with short embedded cellulose and sparse recycling fragments, tile100mm, .476352mm actual relief; max seam1.168 AO and 2K wrap below p99. No packaging geometry, no confirmed defect. |
| Black EPDM Roofing | 8.1 | V3 homogeneous matte charcoal rubber membrane with fine calender texture and subtle scuffs; 500mm repeat 82.48µm actual relief, max seam1.029, all 2K wraps below p99. No roof seams or waterproofing claim. No confirmed defect. |
| Red Porphyry | 8.6 | V3 dense small altered feldspar cross sections in deep wine-red igneous matrix, 150mm repeat, 35.38µm actual relief; non-AO seam max1.147 512/1.174 2K, near-constant AO absolute wrap <.008/255. No confirmed defect. |
| Dry Silty Clay | 8.0 | V6 new fine settled playa crust scope after previous deep/rim hold; wider fissures and softly rounded downward shoulders, 550mm tile, 4.3679mm actual relief, max seam1.378 AO, all 2K wraps below p99. Deep curled mud remains outside scope; no confirmed engine defect. |
| Aged Fiberglass FRP | 8.1 | V3 chopped glass strands embedded in continuous translucent aged amber polyester, 120mm tile, 12.44µm actual relief, 7 maps incl varying transmission, max seam1.074 and 2K wraps below p99. 2mm optical proof; effective transmission/roughness only, no volumetric scattering or optical-rating claim. No confirmed defect. |
| Banana Leaf | 8.1 | V2 parallel lateral veins and fine lamina tissue, 180mm tile 185.088µm true relief, seven native maps incl varying transmission, max seam .990; sparse near-white AO absolute wrap <.055/255. Actual modeled leaf UV proof uses effective diffuse translucency, no delivered geometry/optical spec. No confirmed defect. |
| Expanded Polyethylene Foam | 8.0 | V4 continuous rounded extruded closed-cell skin, 36mm tile, 65.28µm skin/96.13µm cut relief, 7 maps incl transmission; max seam1.287 AO, all 2K wraps below p99. Separate cut=1 14 fingerprints, metric sheet proof, no modeled 3D foam voids. No confirmed defect. |
| Polished Malachite | 8.2 | V9 varied coalescent mineral growth nuclei and smooth local precipitation transitions, 120mm specimen tile, .02373mm relief; max seam1.279 512/1.329 2K, absolute wraps below p99. Visible large-area motif repeat, ornamental scale. No confirmed defect. |
| Greaseproof Wax Paper | 8.1 | V2 almost uniform off-white wax satin and faint compressed pulp, 45mm tile, 3.691µm actual relief, seven maps incl effective transmission, max seam1.110 and all 2K wraps below p99. Nominal 50µm diagnostic optical proof, no measured transmittance or certification. No confirmed engine defect. |
| Lemon Peel | 8.1 | V3 irregular turgid oil-gland surface with sparse shallow pits, 50mm tile, .204724mm actual relief, max seam1.116, 2K wraps below p99. Actual-scale diagnostic fruit model, no geometry delivery. No confirmed defect. |
| Petrified Wood | 8.1 | V4 polished local fossil wood cross-cut sector, disrupted growth/ray structures and irregular silica healed checks, 320mm tile, .02940mm relief, max seam1.0702 512/1.1111 2K, absolute wrap below p99. Visible large-area periodicity, no new confirmed defect. |
| Black Seat Belt Webbing | 8.2 | V2 dense polyester warp-faced staggered floats and fine weft; 48mm repeat 56.11µm relief, max seam1.252, 2K absolute below p99. Metric strap sample, appearance only not safety rating. No confirmed defect. |
| Netted Melon Rind | 8.2 | V3 rounded connected medium-thick cork growth web over living olive rind, 80mm tile, .885975mm actual relief, max seam1.033, all 2K wraps below p99. actual-scale 150mm specimen proof, no geometry delivery. No confirmed defect. |
| Translucent Alabaster | 8.3 | V3 fine ivory gypsum domains, subtle warm wisps, 420mm tile14.88µm relief, seven native maps incl transmission; max seam1.1135 at512, 2K wraps below p99. 8mm actual-map diffuse slab proof; MDL-23 native subsurface preview gap separately reproduced, no default regression. |
| White Cotton Gauze | 8.1 | V3 soft spun cotton with true open rectangles,40mm tile,40 warp/28 weft,217.73µm actual relief,31% exactly clear,7 maps incl opacity. Max seam.989, 2K wraps below p99; actual single-vs-four layer proof. No confirmed defect. |
| Weathered Bronze Patina | 8.0 | V3 localized green mineral and muted bronze wear over dark cast matrix, 180mm tile126.59µm relief, max seam1.155 512/1.182 2K, all 2K wraps below p99. Geometry-dependent runoff/recess masking remains scene-specific. No confirmed defect. |
| Natural Graphite | 8.1 | V4 dark massive lamellar graphite with broad cleavage plates and fine broken edges,120mm tile2.3915mm relief; max seam1.1194 512/1.1229 2K and absolute wraps below p99. Scalar effective conductive PBR not calibrated graphite optical constants. No confirmed defect. |

| Old Clay Roof revision 2 | 8.2 | Second-pass improvement: original ~7.8; varied fired clay hue, localized mineral weathering, overlap lip, preserved intended shallow surface scope. 86.38mm total height; equivalent course-joint seam MAE within ~1.014× internal. |
| Black Slate revision 2 | 8.2 | Original 7.8; refined angular directional laminae, 2.52mm actual relief, max seam ratio 1.161. |
| Burlap Fabric revision 2 | 8.0 | Original 7.6; fine irregular bundled jute fibers and loose interlacing, 1.123mm range. Opacity equivalent-phase outer/max internal 1.156/.992; visual repeat continuous. |
| White Marble revision 2 | 8.0 | Original 7.7; anchored directional Carrara-style veins, 8.86µm relief; fewer closed loops. |
| Aged Brass revision 2 | 8.0 | Original 7.6; improved olive-gray chemical zones, warm alloy and granular transitions, 11.38µm relief; no clearcoat claim. |

All five revisions have independent secondary PASS, original and new families together match **124/124** decoded map fingerprints at 512/2048 on reference and candidate. 62 new version hashes added; all 61 previous recipe records unchanged. The audit now resolved 8 of 11 weak recipes; zinc, corrugated zinc and stainless remain deferred for actual growth anatomy/official stable IDs or anisotropy. No new engine defect from these five revisions.

## Compatibility regression gate — 2027-01-01

Pixel SHA-256 baselines for every approved graph at 512 and 2048 are recorded in [regression-baseline.json](../qa/regression-baseline.json). Native v0.7.0 re-export: **110/110 maps matched, 18/18 graph/resolution cases passed**. A deliberately modified single 16-bit height pixel (one sample increment) correctly failed, identifying the map and pixel delta with exit 1; baseline unchanged. See [regression contract](REGRESSION.md) and [verification proof](../qa/regression-proof.json). Record new approved materials alongside their graph and review; never silently refresh old hashes. The library workflow checks official public binaries; the engine maintainer can invoke the same suite from the existing pre-release check script on a freshly built candidate.

Current baseline: **1856 pixel fingerprints** across 143 approved material families (151 recipe versions incl frozen originals) (512 + 2048), including opacity and transmission. Previous 1792/1792 matched on [hosted GitHub Actions](https://github.com/abdlrhmanmoh/matdesk-materials-library/actions/runs/53275708958) using v0.7.0; 64 new fingerprints independently checked locally. Separately built development candidate 9eda84f matched **1856/1856 exact samples across 302/302 recipe/resolution cases**, with zero new candidate baselines; [452-map proof](../qa/candidate-9eda84f-452-proof.json) plus [incremental proof](../qa/candidate-9eda84f-incremental.json). Nondefault proofs separately add [Raw MDF edge=1 12/12](../materials/wood/raw-mdf/edge-regression.json), [Copper Roof age=0 12/12](../materials/roofing/copper-standing-seam-roof/fresh-regression.json), [Polished Chrome wear=.82 12/12](../materials/metal/polished-chrome/wear-regression.json), [Chrome 16-bit normal 1/1](../materials/metal/polished-chrome/normal16-regression.json), [Gypsum Board core=1 12/12](../materials/construction/gypsum-board/core-regression.json), and [Expanded Polyethylene Foam cut=1 14/14](../materials/plastic/expanded-polyethylene-foam/cut-regression.json), not part of primary count. The reference remains public v0.7.0.

~~**Deferred study:** Quartersawn white oak~~ V5 (7.8/10) was not published; the ray anatomy remained too graphic. MDL-12 records the verified continuous-surface limitation and a proposed timber anatomy extension, not an art failure labeled as a bug.
> **Tool gap closed:** see MDL-12, `@QuarterSawn`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.

~~**Deferred study:** pressed OSB~~ V5 (7.7/10) remains too graphic; no promotion. MDL-14 documents oriented/pressed wood anatomy request and measured pile-evaluation cost; not an engine defect.
> **Tool gap closed:** see MDL-14, `@WoodStrands`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.


~~**Deferred study:** clear hammered glass~~ V5 (7.8/10) improved V3 isolated dimples and V4 prismatic corners, but showed overly broad interstitial high skeleton and pressed-ice/petal lens distortion. Authentic 2K transmission exported, seed/height/roughness/normal checks passed in V4, and actual exported height/roughness drove a 5mm closed Blender pane with true optical distortion. This validates useful transmission support; artistic morphology insufficient for hammered glass. No confirmed engine defect. Future authoring: broad blended variable-radius lens profiles with narrow continuous saddles.
> **Tool gap closed:** added `@HammeredGlass`: broad hollows of mixed sizes that meet in thin soft ridges. Example: `hammered_window`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.


~~**Deferred study:** Wool herringbone~~ V4 (7.5/10; V3 better at 7.7). Qualitatively too coarse/synthetic versus real fuzzy Harris-type tweed. MDL-15 documents proposed textile broken-twill and spun-yarn loft extension; not a defect.
> **Tool gap closed:** see MDL-15, `@SpunCloth`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.


~~**Deferred study:** dry silty clay~~ desiccation V2 7.8/10 and V3 7.6/10. Coherent polygon hierarchy and physical scale, but regular doubled borders, overly uniform carved sidewall, and inadequate asymmetric curling. Actual artistic mismatch, not confirmed engine defect; do not promote as photoreal mud. Investigate side-specific curling and heterogeneous fine fracture cross-section in future. **Resolved for a narrower fine settled playa scope in V6 (independent 8.0);** see [approved Dry Silty Clay](../materials/ground/dry-silty-clay/review.md). Earlier deep curled variants remain rejected.
> **Tool gap closed:** added `@CurledMud`: plates of very different size that lift on one side, with broken walls. Example: `sunbaked_mud`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.


~~**Deferred study:** Scots pine upper bark~~ V4 7.6/10 (V3 also 7.6); recognizable palette but nested polygon layers still resembled cracked paint instead of naturally overlapping curled papery laminae. A different directional-flake placement approach with true overlap/occlusion would be useful; no confirmed engine defect.
> **Tool gap closed:** added `@BarkFlakes`: thin flakes that overlap and come loose on one side. Example: `pine_bark`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.


~~**Deferred study — weathered blue-painted timber:**~~ V3 7.7, V4 7.8. Actual marine exterior door references show fine irregular latewood/growth-band ridges, intermittent split fibers and selectively lifted paint edges. `@SplitWood` and additional multi-frequency analytic grain gave attractive longitudinal wear, but exposed wood still reads uniformly smeared/ribbed at actual 150mm crop. Reinforces MDL-12 grain anatomy and continuity, particularly independent coherent early/latewood bands, axial fiber-level texture, and direction-dependent weathering rather than larger noise amplitude. The engine exported correctly; no new confirmed defect.
> **Tool gap closed:** `@QuarterSawn(weathered=1)` now gives the ridged, split wood below; the paint on it stays a matter of authoring. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.

~~**Deferred study — raw indigo denim:**~~ V2 7.4, V3 7.6. Actual 3/1, 152×152 yarn repeat at 63.5×96.5mm (≈61 ends/in and 40 picks/in per https://cottonworks.com/learning-hub/denim/denim-basics/). Native `@DenimWeave` V1 overly graphic white flecks; `@Cloth(over=3,under=1,step=1)` V2/V3 had correct twill but synthetic-looking isolated warp floats and over-regular pale weft. Adding narrow warp mask and short fuzz did not meet photographed raw denim in https://benzakdenimdevelopers.com/pages/fabric-guide and https://nakedandfamousdenim.com/pages/raw-denim. Reinforces MDL-15: crowding/overlap and asymmetric warp/weft diameter/pitch, physically coherent fibril/twist, and natural slub variation, not another superficial color tweak. These are qualitative authoring lessons, not a broken supported export.
> **Tool gap closed:** see MDL-15, `@SpunCloth(over=3,under=1,turn=0,crowd=.8)`. Example: `raw_denim`. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.


**Deferred study — natural cotton canvas:** V2 7.6/10, V3 7.8/10. Real #12 raw cotton duck reference 44×32 yarn count and 10s/2 warp/fill from https://www.trivantage.com/itemfiles/pdfs/tds/Midwest_Cotton_Duck_No_12_120_Specifications.pdf . Native @Cloth plain weave V2 too rectangular and stippled. V3 explicit 88×64 yarns on 2-inch tile, rounded crowns, directional two-ply twist and 84k short fuzz improved visible interlacing but still read as smooth repeated rope pillows rather than irregular tightly compressed cotton fiber bundles under macro. Reinforces MDL-15 coherent spun-yarn/fibril loft, subtle irregular twist and reduced relief. This is an art-specific challenge, not a confirmed engine defect; no recipe or baseline promoted.
> **Open, partly helped.** `@SpunCloth(repeats=44,over=1,under=1,turn=0,loft=.12,nap=.03,crowd=.3)` gives irregular slubby yarn that reads as canvas from a normal distance. In macro the weave still melts together, so this is not crossed out. In matdesk on branch `agents/library-backlog` (9eda84f), built and tested, not in a public release yet.

**Deferred study — mixed river gravel:** V2 7.7, V4 7.8. See MDL-18 for actual heightfield vs reduced relief proof. No approved material or regression hash added; real rounded stone reference and side-profile quality not yet met.
> **Documented limitation.** MDL-18 is out of scope; no engine change required.

**Deferred study — green/star moss:** V2 7.0/10. Actual photographed and botanical Syntrichia star moss leaves are individual narrow pointed radial leaves 4–6mm on 1–2cm turf (https://www.bibsbryology.org/wp-content/uploads/2020/12/Syntrichia-ruralis-subsp.-ruralis.pdf). Native @MossClumps V2 with larger radial shoots and golden-green pigment looked curled broad coral-like stars and smooth green mounds instead. A different botanical tapered leaf construction, layered rosette silhouettes, center, older basal leaves and actual geometry cards for overlap/hairpoints would improve it; reinforces MDL-18 documented heightfield limitation; actual plant geometry belongs outside Matdesk. No confirmed engine defect, not approved.

**Deferred study — split-faced buff limestone wall:** V3 7.6, V5 7.5, V6 7.7/10 after independent reviews against genuine Stone Curators Golden Buff limestone and Oakfield Stonegate split faces. Six original coursed ashlar variants, credible dimensions and mortar, but fine roughness too uniform and molded-concrete-like versus large coherent angular cleavage planes, flatter faces and irregular calcitic mineral variation. Early polygonal fractures looked like stamped scratches; V6 removes them and uses continuous intersecting plane fields. This is an authoring and art-direction limitation, not confirmed engine defect or mesh request. No promoted recipe or baseline.

**Deferred study — crumpled aluminium foil:** V2 7.7/10 closed-cell crease network too hammered; V3 7.8 continuous shared vertex triangular folds more convincing but secondary crease clusters look stamped; V4 7.6 larger straight triangulation and repetitive smooth patches. Metallic optical response plausible. Reference household bright rolled foil (https://www.reynoldsbrands.com/products/aluminum-foil/heavy-duty-foil/1-roll-30-sq-ft) has tightly compressed irregular pointed ridges and broad variable planes. Keep V3 as private prototype. Not a confirmed engine bug; actual folded sheet overlap and silhouette outside material scope, no new mesh feature or frozen fingerprint.

**Deferred study — dark loamy topsoil:** V4 7.7/10 and V7 still below acceptance. Actual screened-loam photographs: https://parklandscapingsupplies.ca/products/screened-topsoil and https://fsbulk.com/products/screened-topsoil . V4 blended multiple procedural grain scales but read as compacted earth; V7 authored 53k fine, 12.1k medium and 720 potential irregular clod stamps with sparse mineral flecks. In close view the smooth continuous matrix still bridges the crumb aggregates and resembles crusted moist earth, not loose friable loam. V5 @StonePile alternative also read as crusted. Controlled one-run 512×512 height-only, v0.7.0, four worker threads, same machine: V5 45.561s vs V7 2.811s. Different recipes, not a general node benchmark or established regression; useful authoring performance observation for high-density @StonePile (count=2400,small=9000,chips=18000,size=.033). A more efficient fine-crumb morphology with coherent rounded forms at all scales and intergranular cavities would help; do not equate material heightfield limits with bugs or add a mesh feature. No approved recipe or new baseline.


**Deferred study — polished Venetian plaster:** V5 7.8/10 independent review. Reference manufacturer actual Marmorino Fine sample and installation https://stuccoitaliano.com/mineral-wall-plasters/marmorino-fine/ and installer photographs https://iwvenetian.com/polished-marmorino/ ; fine-grain (60µm) lime/marble powder. V1 polygonal appearance; V2 soft clouding; V3 repeated crescent transfers; V4/V5 mixed 3 irregular blade profiles with localized edge transfer and directional powder streaks. V5 0.172mm actual encoded relief, varied roughness, six native 2K maps, consistent 512 decoded output and maximum seam ratio 1.068. V5 still lacks differentiated fine directional compression along individual partial blade transfers. Consider a procedural per-stroke pressure/edge/tone output with shape and localized directional microtexture variation; this is an optional authoring extension, not a verified engine defect. No approved recipe or new regression hash.


**Deferred study — yarn-dyed tartan:** Original symmetric 160-warp/160-weft 2/2 twill on 100mm repeat (16 ends/cm), no named tartan copied. Actual macro photographs https://commons.wikimedia.org/wiki/File:Tartan_cloth_closeup.jpg and https://commons.wikimedia.org/wiki/File:Tartan_Plaid_-_Macro_(49852164907).jpg ; actual worsted fabric ruler/zoom/fold https://fabworks.co.uk/products/yorkshire-100-wool-twill-macewan-muted-tartan . V2 7.4/10 rectangular ribbon-like yarns, V3 7.3 too flat/printed, V4 7.8 improved continuous diagonal crimp with exact 2/2 crossing centers but macro still overly regular. Candidate 9eda84f native @SpunCloth(repeats=40,over=2,under=2,step=1,turn=0,loft=.62,nap=.22,neps=.07,crowd=.04) with the same original yarn color sett and its warp output scored only 7.2/10 on independent review: isolated orthogonal strips, broken cream L shapes and crinkled stochastic fiber rather than continuous diagonal twill floats. Reinforces MDL-15 future coherent compressed rounded yarn cross-section, taper/crimp and yarn ownership at actual fiber scale, not a confirmed regression. No approved public graph or new baseline.

**Deferred study — silver birch bark:** V1 7.1, V2 7.5, V3 7.6, V4 7.3, V5 7.8/10 best. Actual photographs https://commons.wikimedia.org/wiki/File:Silver_birch_closeup.jpg ; https://commons.wikimedia.org/wiki/File:Silver_Birch_Bark.JPG ; https://commons.wikimedia.org/wiki/File:Betula_pendula_bark.jpg ; https://commons.wikimedia.org/wiki/File:Betula_pendula_Roth_kora_stabla.jpg . Original pale mid-stem bark, staggered tapered dark horizontal lenticels, papery exposed layers and asymmetric dark wound masks. V5 narrowed stylized diamond pores and warmed exposed paper, but broad wound silhouettes remain repeated stamps, raised papery ridges not co-owned with the scar, and boundary color halos too flat. Improve unique asymmetrical wound morphology, coherent attached torn bark edges and physically correlated directional rough core/field of lenticels. Authoring limitation, not confirmed engine defect; detached paper geometry outside material scope. No approved graph or frozen regression additions.

**Deferred study — crumpled brown kraft paper:** V8 definitive 7.9/10 after independent review of native pathtraced ground; real reference [crumpled brown paper macro](https://commons.wikimedia.org/wiki/File:Crinkled_Wrinkled_Brown_Paper_Bag_Wallpaper_Texture_Free_High_Resolution_Creative_Commons_%288077072070%29.jpg). V8 authored original irregular periodic shared-vertex barycentric triangulation with adaptive local center splits, smoothly bowed surfaces and coherent warp; 23.490mm encoded relief, maximum 512 seam 1.688 and all 2048 wrap means below corresponding interior p99. Technical local fingerprints exact both engines, but regular triangular vertices and zigzag columns remain visible, unlike actual highly localized uneven crease clusters with quiet faces and tapered/terminating folds. Consider native nonuniform constrained crease-network authoring as optional operator convenience, not a confirmed defect or mesh request. No approved graph or new frozen baseline.

**Deferred study — dry carbon fiber 3K 2/2 twill:** V1 7.1, V3 native 7.5, V4 controlled destination-renderer test 7.6/10 HOLD. Actual real carbon fabric scans [1](https://commons.wikimedia.org/wiki/File:Carbon_fabric_yc_3k_240_twill.jpg) and [2](https://commons.wikimedia.org/wiki/File:Woven_carbon_fiber_fabric.jpg) exhibit strong orientation-dependent brightness and fine flattened filament bundles. Original 24×24 balanced twill, 40mm tile, independently varied fine directional grooves; native 0.7.0 ground still reads as dark polymer ribbon because boundaries dominate and directional optical contrast is not physically represented. V4 explicitly outputs anisotropy=.75×tow mask and anisotropy_rotation=.25×visible tow ownership; both named nodes export manually, not standard PBR channel export or native preview scattering (existing MDL-13). [Actual fixed-camera Blender comparison](../qa/carbon-fiber-anisotropy-controlled.webp): identical scene, material and light, left isotropic, right with native exported strength and rotation connected to Principled and UV tangent, identically cropped. Appearance changes but defining bright/dark directional contrast remains insufficient; need better compressed tow morphology and tangent-aware anisotropic response, validated across grazing orientations. No additional confirmed engine defect, no approved public graph or frozen regression baseline.

**Deferred study — loop pile carpet:** V1 6.8, V2 7.0, V3 7.3, V4 7.5, V5 7.6, V6 7.9/10 HOLD. Actual [Berber carpet macro](https://commons.wikimedia.org/wiki/File:Berber_Carpet_(macro).jpg) and [1/10-inch gauge commercial 3mm nylon level-loop carpet](https://paragon-carpets.co.uk/products/loop-pile-carpet-tiles/workspace-loop/) photographed sample. Original 50×62 tuft crowns within 127mm repeat, explicit continuous asymmetric U-shaped projected tube path with signed-distance curved fine filaments, 115k fine overlay fibers and 150k lower backing hair candidates. V6 has 0.999mm top encoded relief, six 2048 maps, 512 deterministic, 1.597 max seam ratio and all 2048 absolute wrap edges below interior p99. Native ground/detail has densely packed genuinely carpet-like surface and little exposed backing, but close inspection still shows fused short fuzzy lumps rather than coherent elongated twisted loop arches and finer contrasting filaments. Potential authoring convenience: true continuous projected tuft-loop path with taper, twist, fiber direction/owner and compressed crown, plus efficient interlocking low backing fiber representation; actual loop undercuts outside simple heightfield. No confirmed engine defect or added approved graph/fingerprint.

**Deferred study — raw three-layer particleboard cross-section:** V4 independent 7.5, V5 rejected (cork-like exaggerated pits), V6 definitive 7.8/10 HOLD. Actual [manufacturer three-layer cut-section photo](https://www.cuziparticleboard.com/assets/img/three-layer-particle-board-structure.jpg?v=200), [real cross-section scan](https://commons.wikimedia.org/wiki/File:Particle_board-cross_section_scan.jpg), [EGGER raw board structure](https://www.egger.com/en/furniture-interior-design/range/products/rawpb188). Original 72×18mm default cross-section, ~3mm compacted outer strata, small tapered ~0.6–3.5mm coarse core and smaller chips, optional section=0 fine pressed face. Actual 284.07µm edge/38.43µm face relief; deterministic native outputs, max 512 seam1.283 and all 2048 wrap means below interior p99. [Actual Blender 108×72×18mm board proof](../qa/particleboard-edge-v6-proof.webp) from exported native edge/face maps; sphere is auxiliary due to aspect ratio. V6 improved grain and strata, but still looks too printed/mottled at actual scale, with broad wood islands in pale matrix instead of short interlocked angular splinters and dark packed crevices/pits. Need coherent irregular short particle ownership and actual cavity microshadow while maintaining dense pressed skins and not turning into OSB. Authoring/morphology limitation; no confirmed engine defect or new default/optional regression baseline.
