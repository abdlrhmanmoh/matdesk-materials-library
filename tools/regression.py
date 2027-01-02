#!/usr/bin/env python3
"""Strict pixel regressions for approved Matdesk materials (Linux x86-64).

Record only new, independently approved graph IDs. Existing hashes are never
rewritten by this tool. Check never modifies the baseline. Requires Pillow/numpy.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import time

import numpy as np
from PIL import Image

SCHEMA = 1
SIZES = (512, 2048)
THREADS = 2
STANDARD_MAPS = {"base_color", "roughness", "height", "normal", "ao", "metallic"}
IGNORED_PNGS = {"preview.png"}  # renderer output, not a material map
ENGINE_FLAGS = ["--threads", str(THREADS), "--target", "blender", "--normals", "opengl"]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_write(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def engine_info(path: Path) -> dict:
    if not path.is_file():
        raise ValueError(f"Engine not found: {path}")
    p = subprocess.run([str(path), "--version"], check=True, capture_output=True, text=True, timeout=30)
    return {"version": p.stdout.strip(), "binary_sha256": digest(path.read_bytes())}


def pixels(path: Path):
    # Hash decoded sample values, not the PNG compression, chunk order or metadata.
    with path.open("rb") as f:
        header = f.read(29)
    if len(header) != 29 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError(f"Not a valid PNG IHDR: {path.name}")
    bit_depth, color_type = header[24], header[25]
    if bit_depth not in (8, 16) or color_type not in (0, 2, 4, 6):
        raise ValueError(f"Unsupported output encoding: {path.name} {bit_depth=}, {color_type=}")
    with Image.open(path) as im:
        array = np.asarray(im)
        width, height = im.size
    # Pillow does not retain all 16-bit multi-channel PNG samples. Refuse
    # unsupported precision instead of silently hashing a truncated result.
    if bit_depth == 16 and array.dtype.itemsize < 2:
        raise ValueError(f"Decoder lost 16-bit samples: {path.name}")
    arr = np.ascontiguousarray(array, dtype=np.dtype("<u2" if bit_depth == 16 else "u1"))
    channels = 1 if arr.ndim == 2 else arr.shape[2]
    expected_channels = {0: 1, 2: 3, 4: 2, 6: 4}[color_type]
    if channels != expected_channels or arr.shape[:2] != (height, width):
        raise ValueError(f"Unexpected decoded channel layout: {path.name}")
    meta = {
        "width": width, "height": height, "channels": channels,
        "bit_depth": bit_depth, "png_color_type": color_type,
        "pixel_sha256": digest(arr.tobytes(order="C")),
    }
    return meta, arr


def material_maps(folder: Path, expected: set[str], size: int) -> dict:
    actual = {p.stem for p in folder.glob("*.png") if p.name not in IGNORED_PNGS}
    if actual != expected:
        raise ValueError(f"Map set mismatch: missing={sorted(expected-actual)}, extra={sorted(actual-expected)}")
    result = {}
    for name in sorted(expected):
        info, _ = pixels(folder / f"{name}.png")
        if info["width"] != size or info["height"] != size:
            raise ValueError(f"{name}: expected {size}x{size}, got {info['width']}x{info['height']}")
        result[name] = info
    return result


def render(engine: Path, graph: Path, size: int, out: Path, timeout: int) -> float:
    start = time.monotonic()
    cmd = [str(engine), *ENGINE_FLAGS, str(graph), "--pbr", str(size), str(size), str(out)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError(f"matdesk exited {p.returncode}: {(p.stderr or p.stdout)[-4000:]}")
    return round(time.monotonic() - start, 3)


def pixel_delta(baseline: Path, candidate: Path) -> dict:
    _, a = pixels(baseline)
    _, b = pixels(candidate)
    if a.shape != b.shape:
        return {"shape_changed": True}
    d = np.abs(a.astype(np.int64) - b.astype(np.int64))
    changed = np.any(d != 0, axis=-1) if d.ndim == 3 else d != 0
    return {"mean_abs_sample_diff": round(float(d.mean()), 8),
            "max_abs_sample_diff": int(d.max()),
            "changed_pixel_fraction": round(float(changed.mean()), 8)}


def load_catalog(root: Path) -> dict:
    active = json.loads((root / "approved-catalog.json").read_text(encoding="utf-8"))
    families = [e["id"] for e in active]
    if len(families) != len(set(families)):
        raise ValueError("Duplicate active material family ID")
    legacy_path = root / "qa/frozen-revisions.json"
    frozen = json.loads(legacy_path.read_text(encoding="utf-8")) if legacy_path.exists() else []
    # Family IDs remain stable for discovery. Frozen recipes keep their exact
    # original path and key; intentional new art revisions get new regression IDs.
    cat = {}
    for e in active + frozen:
        if e.get("status") != "approved":
            raise ValueError(f"Nonapproved recipe in regression catalogs: {e.get('id')}")
        family = e["id"]
        if family not in families:
            raise ValueError(f"Frozen recipe has no active family: {family}")
        mid = e.get("regression_id", family)
        if not isinstance(mid, str) or (mid != family and not re.fullmatch(re.escape(family) + r"@v(?:[2-9]|[1-9][0-9]+)", mid)):
            raise ValueError(f"Invalid regression ID for {family}: {mid}")
        if mid in cat:
            raise ValueError(f"Duplicate material ID: {mid}")
        graph = (root / e["path"] / e["graph"]).resolve()
        if not graph.is_relative_to(root) or not graph.is_file():
            raise ValueError(f"Graph missing or outside repository: {mid}")
        expected = STANDARD_MAPS | set(e.get("additional_maps", []))
        cat[mid] = {"graph": graph, "family_id": family, "path": str(graph.relative_to(root)),
                    "graph_sha256": digest(graph.read_bytes()), "map_names": expected}
    if not cat:
        raise ValueError("Approved catalog is empty")
    return cat


def run_case(engine, item, size, expected, reference, timeout):
    with tempfile.TemporaryDirectory(prefix="matdesk-regression-") as tmp:
        base = Path(tmp)
        out = base / "candidate"
        elapsed = render(engine, item["graph"], size, out, timeout)
        actual = material_maps(out, item["map_names"], size)
        failures = []
        if expected is not None:
            for name, wanted in expected.items():
                observed = actual.get(name)
                if observed != wanted:
                    failures.append({"map": name, "expected": wanted, "actual": observed})
            for name in sorted(set(actual) - set(expected)):
                failures.append({"map": name, "expected": None, "actual": actual[name]})
        if failures and reference is not None:
            refout = base / "reference"
            render(reference, item["graph"], size, refout, timeout)
            refmaps = material_maps(refout, item["map_names"], size)
            for f in failures:
                name = f["map"]
                if name in refmaps and refmaps[name] == expected.get(name) and name in actual:
                    f["pixel_delta"] = pixel_delta(refout / f"{name}.png", out / f"{name}.png")
                else:
                    f["reference_reproduced"] = False
        return actual, elapsed, failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, required=True, help="Candidate Matdesk executable")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--baseline", type=Path, default=Path("qa/regression-baseline.json"))
    parser.add_argument("--report", type=Path, default=Path("qa/regression-report.json"))
    parser.add_argument("--size", type=int, choices=SIZES, action="append", help="Optional fast subset; default both sizes")
    parser.add_argument("--material", action="append", help="Optional material ID subset; default all")
    parser.add_argument("--reference-engine", type=Path, help="Optional old executable for numerical delta on mismatches")
    parser.add_argument("--record-new", action="store_true", help="Append only IDs absent from baseline; never refresh existing hashes")
    parser.add_argument("--timeout", type=int, default=600, help="Per graph per resolution timeout (seconds)")
    args = parser.parse_args()
    root = args.root.resolve()
    engine = args.engine.resolve()
    reference = args.reference_engine.resolve() if args.reference_engine else None
    baseline_path = (root / args.baseline).resolve()
    report_path = (root / args.report).resolve()
    if report_path == baseline_path:
        raise ValueError("Report cannot overwrite baseline")
    catalog = load_catalog(root)
    info = engine_info(engine)
    if baseline_path.exists():
        baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
        if baseline["schema"] != SCHEMA or baseline["sizes"] != list(SIZES) or baseline["flags"] != ENGINE_FLAGS:
            raise ValueError("Unsupported baseline schema or render configuration")
    elif args.record_new:
        baseline = {"schema": SCHEMA, "sizes": list(SIZES), "flags": ENGINE_FLAGS,
                    "canonical_pixels": "PNG samples, row-major, uint8 or little-endian uint16; separate encoding metadata",
                    "reference_engine": info, "materials": {}}
    else:
        raise ValueError("No baseline found. Maintainer must record a reviewed reference first with --record-new.")
    records = baseline["materials"]
    # A material family selector checks every retained revision. A qualified
    # regression ID (e.g. stone@v2) checks just that recipe.
    requested = set(catalog) if not args.material else set()
    for selector in args.material or []:
        matches = {k for k, item in catalog.items() if item["family_id"] == selector}
        if matches:
            requested.update(matches)
        elif selector in catalog:
            requested.add(selector)
        else:
            raise ValueError(f"Unknown material(s): {selector}")
    sizes = sorted(set(args.size or SIZES))
    if args.record_new and sizes != list(SIZES):
        raise ValueError("Recording requires both baseline resolutions")

    report = {"engine": info, "baseline_reference_engine": baseline["reference_engine"],
              "sizes": sizes, "material_ids": sorted(requested), "record_new": args.record_new,
              "cases": [], "errors": [], "status": "running"}
    # Graph changes are not silently rebaselined. A changed graph is an
    # intentional authoring revision requiring separately reviewed new hashes.
    for mid in sorted(set(records) - set(catalog)):
        report["errors"].append(f"Missing previously baselined material: {mid}")
    for mid, record in records.items():
        if mid not in catalog:
            continue
        item = catalog[mid]
        if record["graph_sha256"] != item["graph_sha256"] or record["path"] != item["path"]:
            report["errors"].append(f"Graph changed: {mid}; review the graph change separately, do not auto-refresh baseline")
        if set(record["maps"]) != item["map_names"]:
            report["errors"].append(f"Declared map list changed: {mid}")
    missing = sorted(set(catalog) - set(records))
    if not args.record_new:
        for mid in missing:
            report["errors"].append(f"Missing baseline: {mid}; record only after independent approval")
    if args.record_new:
        if info["binary_sha256"] != baseline["reference_engine"]["binary_sha256"]:
            # A different binary cannot create new baselines until it proves
            # all existing graph outputs compatible with the frozen reference.
            verify_existing = set(records)
        else:
            verify_existing = set()
        selected = (requested & set(missing)) | verify_existing
    else:
        selected = requested & set(records)
    new_records = {}
    if not report["errors"]:
        for mid in sorted(selected):
            item = catalog[mid]
            old = records.get(mid)
            new_record = {"path": item["path"], "graph_sha256": item["graph_sha256"],
                          "maps": sorted(item["map_names"]), "recorded_engine": info, "resolutions": {}}
            for size in sizes:
                wanted = old["resolutions"][str(size)] if old else None
                try:
                    actual, elapsed, failures = run_case(engine, item, size, wanted, reference, args.timeout)
                    case = {"id": mid, "size": size, "elapsed_seconds": elapsed,
                            "maps": actual, "failures": failures,
                            "status": "fail" if failures else ("recorded" if old is None else "pass")}
                    report["cases"].append(case)
                    new_record["resolutions"][str(size)] = actual
                    print(f"{case['status'].upper()} {mid} {size}: {len(actual)} maps ({elapsed:.2f}s)", flush=True)
                except Exception as e:
                    report["cases"].append({"id": mid, "size": size, "status": "fail", "error": str(e)})
                    print(f"FAIL {mid} {size}: {e}", file=sys.stderr, flush=True)
            if old is None:
                new_records[mid] = new_record

    failed = bool(report["errors"] or any(c["status"] == "fail" for c in report["cases"]))
    if args.record_new and not failed:
        for mid, record in new_records.items():
            if mid in records:
                raise RuntimeError(f"Refusing to overwrite {mid}")
            records[mid] = record
        json_write(baseline_path, baseline)
        report["new_ids"] = sorted(new_records)
    report["status"] = "fail" if failed else "pass"
    report["summary"] = {
        "cases": len(report["cases"]),
        "passed": sum(c["status"] in {"pass", "recorded"} for c in report["cases"]),
        "failed": sum(c["status"] == "fail" for c in report["cases"]),
        "maps_compared": sum(len(c.get("maps", {})) for c in report["cases"]),
        "new_baselines": len(new_records) if args.record_new and not failed else 0,
    }
    json_write(report_path, report)
    for reason in report["errors"]:
        print(f"FAIL: {reason}", file=sys.stderr)
    print(json.dumps(report["summary"], sort_keys=True))
    print(f"{report['status'].upper()}: report {report_path}")
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError, subprocess.SubprocessError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        raise SystemExit(1)
