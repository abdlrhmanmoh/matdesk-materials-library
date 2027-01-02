# Matdesk output compatibility contract

A material graph is a recipe. An engine upgrade must not silently change the result of an unchanged, approved recipe.

## What is frozen

`qa/regression-baseline.json` records each independently approved graph's exact source SHA-256 plus **decoded pixel SHA-256** for each PBR output at **512×512 and 2048×2048**. We also compare dimensions, channel count, bit depth, PNG color type and the exact set of maps. The standard output set is base color, roughness, height, normal, metallic and AO; additional declared maps (e.g. opacity) are checked too. PNG compression, metadata and renderer-only preview images are not part of the material compatibility hash. Each material records the engine version and executable SHA-256 used to freeze it.

The reference is the official Linux x86-64 Matdesk v0.7.0 executable. Fixed render flags: `--threads 2 --target blender --normals opengl`. Default graph parameters including seed are part of the frozen graph text. Exactness is required for these known configurations, not an assertion that all possible parameter combinations, platforms, or resolutions have already been tested.

## Test every engine change before release

From the library checkout, with the current candidate binary built locally:

```sh
python -m pip install Pillow numpy
python tools/regression.py --engine /absolute/path/to/new/matdesk
```

Exit code 0 = all approved materials and both resolutions pass; nonzero = block the release and inspect `qa/regression-report.json`. The report identifies material, resolution and failing channel. A faster developer iteration is possible with `--size 512` or `--material <id>`; those are only subsets, not a full release gate.

To report numerical pixel differences for a failed channel, provide the original executable too:

```sh
python tools/regression.py --engine /path/to/candidate --reference-engine /path/to/reference
```

This regenerates the old map for failed cases and only computes a delta if it reproduces the recorded baseline hash. No silently accepted epsilon, no automatically rewritten baselines. If a graph change is deliberate, retain the old recipe and its existing hashes and record a separate versioned revision as described below. Do not reset hashes merely to obtain a green check.

## Add an independently approved material

Once the material has passed reference-based visual review and the usual export checks, add it to `approved-catalog.json` and record the new graph's exact outputs:

```sh
python tools/regression.py --engine /path/to/verified/reference/matdesk --record-new
```

This appends missing approved IDs only, requires both resolutions, refuses changed or removed existing graph IDs, and never overwrites old hashes. If the provided executable differs from the reference executable, it checks all previously recorded graph outputs before recording newly approved materials. Commit the material graph, reference/QA notes, manifest, baseline and the per-material update to the [engine backlog](ENGINE_BACKLOG.md) together.


## Intentional artistic revisions after second-pass review

An improvement to a recipe is not an engine regression. Preserve the original graph in its original repository path, including any previous revision paths, and preserve every existing baseline record unchanged. Keep the active material family ID stable and point its catalog graph and preview metadata at an independently approved new subdirectory such as revisions/v2/material.matdesk; provide regression_id such as family-id@v2. Add the old catalog entry (original graph path, original regression ID, additional_maps, status: approved) to qa/frozen-revisions.json. This archive is not another material in the approved discovery catalog.

The full regression gate automatically checks active and frozen recipes together at both resolutions. --material family-id checks all retained versions of that family; --material family-id@v2 checks only that precise revision. --record-new appends just new recipe records. It continues to fail if any previously frozen graph path, SHA, map set or hash is missing or changes, even when invoked for a single revision. Do not count revised recipes as additional unique materials.

Before merge, compare old and new previews with actual references, require a separate independent approval and meaningful improvement, verify both recipe versions on the existing official reference and candidate engine, and update catalog/README pointers and regression summaries atomically. Old direct graph and image links intentionally keep their original meaning.

## Continuous integration

The library's GitHub Actions workflow checks both resolutions on relevant main-branch and PR changes (PR synchronization replaces duplicate feature-branch push runs) and supports selecting an official Matdesk release tag manually. Its scheduled check downloads the latest published release and verifies the vendor checksum before running the regression suite; the schedule only becomes active when merged to the repository default branch. The two reports are uploaded even when a comparison fails. This monitors published release binaries; it does **not** by itself block an engine source commit or every unpublished build.

For a true pre-release gate in the engine's own CI, check out this library in that pipeline after building the candidate binary, install Pillow/numpy, and invoke the full command above. Make the command's exit code required before publication. The engine repository's CI is not modified by this library change. Any known-good intentional compatibility changes need explicit review.

Cross-platform or CPU/floating-point implementation differences may legitimately trip exact hashes; investigate them, document the cause, and decide whether engine behavior or the supported compatibility contract needs adjustment. Do not silently loosen the test.

The engine already has its own pre-release `scripts/check.sh` and frozen tests, including CPU/platform consistency checks. The external library regression is complementary: it covers the growing curated real-world graph set and should be called by that existing check script on the freshly built release executable (not the previous downloaded version). Keep the library checkout current, and treat missing baseline/dependencies as a failed release gate rather than a pass.


## Development candidate preflight — 2027-01-01

Independently built the public engine development branch `agents/library-backlog` at exact commit `9eda84fc003be878a30a290c5eba6c4354d92714`, Rust 1.100.0, with `cargo build --release --locked`. Compiled binary SHA-256 `5a11f61235e0f546c9343c3fc759f47b41b5b3aedd667ac3450350a8ec2c1062`. Ran the complete 36-material / 440-map gate, plus the newly accepted 37th material / 12-map gate on the same binary. Verified every actual decoded sample digest against the unchanged 37-material baseline: **74/74 graph/resolution cases, 452/452 PBR maps, zero failures, zero new baselines in candidate testing.** [Full machine-readable proof](../qa/candidate-9eda84f-452-proof.json). Separately verified MDL-01 field-threshold acceptance and visually confirmed MDL-17's old sphere discontinuity is gone in the candidate [actual comparison](../qa/diagnostics/mdl17-candidate-before-after.webp). This is proof for the exact source commit and binary, not a guarantee for any future build. Re-run against the official release executable when published.
