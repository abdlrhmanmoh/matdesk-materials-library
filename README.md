# Matdesk Materials Library

A growing, free and open library of **original procedural PBR recipes** for [Matdesk](https://github.com/abdlrhmanmoh/matdesk). Designed for humans and AI agents.

**42 independently art-approved materials · 4 experimental candidates · CC0-1.0 · Matdesk v0.7.0**

> This branch is a workbench for the curated library. Only entries marked approved have passed an independent reference-based visual review. The remaining experimental candidates will be reworked or rejected. Visual quality takes priority over quantity.

Each material includes a standalone editable `.matdesk` graph, machine-readable metadata, a native sphere preview, and a native flat preview. No external textures or bitmap inputs are needed. No 4K image archives are stored in Git.

## Use

Download Matdesk from its [releases](https://github.com/abdlrhmanmoh/matdesk/releases), clone or download this library, then run:

```sh
matdesk materials/stone/honed-travertine/material.matdesk --interface
matdesk materials/stone/honed-travertine/material.matdesk --pbr 2048 2048 travertine
matdesk --set porosity=.5 --set seed=28 materials/stone/honed-travertine/material.matdesk --pbr 4096 4096 travertine-custom
```

The graphs specify an intended physical tile size and relief depth. Use Matdesk to change colors, wear, scale, or seed and generate maps at the resolution you require.

## Approved materials

| Material | Material | Material |
|---|---|---|
|[Cream Travertine](materials/stone/honed-travertine/material.matdesk)<br><img src="materials/stone/honed-travertine/sphere.webp" width="200" alt="Cream Travertine">|[Crackled Fish Scale Tiles](materials/ceramic/fish-scale-ceramic/material.matdesk)<br><img src="materials/ceramic/fish-scale-ceramic/sphere.webp" width="200" alt="Crackled Fish Scale Tiles">|[Hexagon Stone Pavers](materials/masonry/basalt-hex-setts/material.matdesk)<br><img src="materials/masonry/basalt-hex-setts/sphere.webp" width="200" alt="Hexagon Stone Pavers">|
|[Cork Board](materials/organic/cork-composite/material.matdesk)<br><img src="materials/organic/cork-composite/sphere.webp" width="200" alt="Cork Board">|[Burlap Fabric](materials/fabric/coarse-jute-sacking/material.matdesk)<br><img src="materials/fabric/coarse-jute-sacking/sphere.webp" width="200" alt="Burlap Fabric">|[Recycled Kraft Paper](materials/paper/recycled-paper-pulp/material.matdesk)<br><img src="materials/paper/recycled-paper-pulp/sphere.webp" width="200" alt="Recycled Kraft Paper">|
|[Rubber Coin Flooring](materials/plastic/coin-grip-rubber/material.matdesk)<br><img src="materials/plastic/coin-grip-rubber/sphere.webp" width="200" alt="Rubber Coin Flooring">|[Galvanized Steel](materials/metal/galvanized-spangle/material.matdesk)<br><img src="materials/metal/galvanized-spangle/sphere.webp" width="200" alt="Galvanized Steel">|[Old Red Brick](materials/masonry/reclaimed-red-clay-brick/material.matdesk)<br><img src="materials/masonry/reclaimed-red-clay-brick/sphere.webp" width="200" alt="Old Red Brick">|
|[Cream Terrazzo](materials/stone/cream-marble-terrazzo/material.matdesk)<br><img src="materials/stone/cream-marble-terrazzo/sphere.webp" width="200" alt="Cream Terrazzo">|[Lime Plaster](materials/plaster/fine-sand-lime-plaster/material.matdesk)<br><img src="materials/plaster/fine-sand-lime-plaster/sphere.webp" width="200" alt="Lime Plaster">|[Brushed Stainless Steel](materials/metal/satin-brushed-stainless-steel/material.matdesk)<br><img src="materials/metal/satin-brushed-stainless-steel/sphere.webp" width="200" alt="Brushed Stainless Steel">|
|[Weathered Asphalt](materials/masonry/weathered-dense-asphalt/material.matdesk)<br><img src="materials/masonry/weathered-dense-asphalt/sphere.webp" width="200" alt="Weathered Asphalt">|[Natural Tan Leather](materials/leather/natural-veg-tan-cowhide/material.matdesk)<br><img src="materials/leather/natural-veg-tan-cowhide/sphere.webp" width="200" alt="Natural Tan Leather">|[Lichen-Covered Granite](materials/stone/map-lichen-granite/material.matdesk)<br><img src="materials/stone/map-lichen-granite/sphere.webp" width="200" alt="Lichen-Covered Granite">|
|[Rippled Sand](materials/ground/wind-rippled-dune-sand/material.matdesk)<br><img src="materials/ground/wind-rippled-dune-sand/sphere.webp" width="200" alt="Rippled Sand">|[Black Slate](materials/stone/natural-riven-black-slate/material.matdesk)<br><img src="materials/stone/natural-riven-black-slate/sphere.webp" width="200" alt="Black Slate">|[Cast Iron](materials/metal/clean-sand-cast-gray-iron/material.matdesk)<br><img src="materials/metal/clean-sand-cast-gray-iron/sphere.webp" width="200" alt="Cast Iron">|
|[Green Zellige Tiles](materials/ceramic/green-handmade-zellige/material.matdesk)<br><img src="materials/ceramic/green-handmade-zellige/sphere.webp" width="200" alt="Green Zellige Tiles">|[Aerated Concrete](materials/masonry/pale-low-density-aac/material.matdesk)<br><img src="materials/masonry/pale-low-density-aac/sphere.webp" width="200" alt="Aerated Concrete">|[Rusty Steel](materials/metal/adherent-weathering-steel/material.matdesk)<br><img src="materials/metal/adherent-weathering-steel/sphere.webp" width="200" alt="Rusty Steel">|
|[Old Whitewashed Plaster](materials/plaster/weathered-whitewashed-earthen-plaster/material.matdesk)<br><img src="materials/plaster/weathered-whitewashed-earthen-plaster/sphere.webp" width="200" alt="Old Whitewashed Plaster">|[Green Linoleum](materials/flooring/sage-marbled-linoleum/material.matdesk)<br><img src="materials/flooring/sage-marbled-linoleum/sphere.webp" width="200" alt="Green Linoleum">|[Ochre Star Tiles](materials/ceramic/ochre-star-encaustic-cement/material.matdesk)<br><img src="materials/ceramic/ochre-star-encaustic-cement/sphere.webp" width="200" alt="Ochre Star Tiles">|
|[Blue-Fleck Rubber Flooring](materials/flooring/blue-fleck-sbr-rubber-floor/material.matdesk)<br><img src="materials/flooring/blue-fleck-sbr-rubber-floor/sphere.webp" width="200" alt="Blue-Fleck Rubber Flooring">|[Poured Concrete](materials/masonry/fair-faced-concrete/material.matdesk)<br><img src="materials/masonry/fair-faced-concrete/sphere.webp" width="200" alt="Poured Concrete">|[Frosted Glass](materials/glass/acid-etched-satin-glass/material.matdesk)<br><img src="materials/glass/acid-etched-satin-glass/sphere.webp" width="200" alt="Frosted Glass">|
|[Old Clay Roof](materials/ceramic/mediterranean-barrel-clay-roof/material.matdesk)<br><img src="materials/ceramic/mediterranean-barrel-clay-roof/sphere.webp" width="200" alt="Old Clay Roof">|[Corrugated Cardboard](materials/paper/single-face-b-flute-kraft/material.matdesk)<br><img src="materials/paper/single-face-b-flute-kraft/sphere.webp" width="200" alt="Corrugated Cardboard">|[White Subway Tiles](materials/ceramic/white-subway-tiles/material.matdesk)<br><img src="materials/ceramic/white-subway-tiles/sphere.webp" width="200" alt="White Subway Tiles">|
|[Polished Gray Granite](materials/stone/polished-gray-granite/material.matdesk)<br><img src="materials/stone/polished-gray-granite/sphere.webp" width="200" alt="Polished Gray Granite">|[Steel Diamond Plate](materials/metal/steel-diamond-plate/material.matdesk)<br><img src="materials/metal/steel-diamond-plate/sphere.webp" width="200" alt="Steel Diamond Plate">|[Bamboo Slat Mat](materials/organic/bamboo-slat-mat/material.matdesk)<br><img src="materials/organic/bamboo-slat-mat/sphere.webp" width="200" alt="Bamboo Slat Mat">|
|[Woven Wire Mesh](materials/metal/woven-wire-mesh/material.matdesk)<br><img src="materials/metal/woven-wire-mesh/sphere.webp" width="200" alt="Woven Wire Mesh">|[White Marble](materials/stone/polished-white-marble/material.matdesk)<br><img src="materials/stone/polished-white-marble/sphere.webp" width="200" alt="White Marble">|[Black Powder Coat](materials/metal/black-powder-coat/material.matdesk)<br><img src="materials/metal/black-powder-coat/sphere.webp" width="200" alt="Black Powder Coat">|
|[Terracotta Floor Tiles](materials/ceramic/terracotta-floor-tiles/material.matdesk)<br><img src="materials/ceramic/terracotta-floor-tiles/sphere.webp" width="200" alt="Terracotta Floor Tiles">|[Gray Wool Felt](materials/fabric/gray-wool-felt/material.matdesk)<br><img src="materials/fabric/gray-wool-felt/sphere.webp" width="200" alt="Gray Wool Felt">|[Concrete Block Wall](materials/masonry/concrete-block-wall/material.matdesk)<br><img src="materials/masonry/concrete-block-wall/sphere.webp" width="200" alt="Concrete Block Wall">|
|[Corrugated Metal](materials/metal/corrugated-metal/material.matdesk)<br><img src="materials/metal/corrugated-metal/sphere.webp" width="200" alt="Corrugated Metal">|[Sandstone Pavers](materials/stone/sandstone-pavers/material.matdesk)<br><img src="materials/stone/sandstone-pavers/sphere.webp" width="200" alt="Sandstone Pavers">|[Orange Peel Paint](materials/plaster/orange-peel-painted-wall/material.matdesk)<br><img src="materials/plaster/orange-peel-painted-wall/sphere.webp" width="200" alt="Orange Peel Paint">|

Independent reference and visual review: [Cream Travertine](materials/stone/honed-travertine/review.md) · [Crackled Fish Scale Tiles](materials/ceramic/fish-scale-ceramic/review.md) · [Hexagon Stone Pavers](materials/masonry/basalt-hex-setts/review.md) · [Cork Board](materials/organic/cork-composite/review.md) · [Burlap Fabric](materials/fabric/coarse-jute-sacking/review.md) · [Recycled Kraft Paper](materials/paper/recycled-paper-pulp/review.md) · [Rubber Coin Flooring](materials/plastic/coin-grip-rubber/review.md) · [Galvanized Steel](materials/metal/galvanized-spangle/review.md) · [Old Red Brick](materials/masonry/reclaimed-red-clay-brick/review.md) · [Cream Terrazzo](materials/stone/cream-marble-terrazzo/review.md) · [Lime Plaster](materials/plaster/fine-sand-lime-plaster/review.md) · [Brushed Stainless Steel](materials/metal/satin-brushed-stainless-steel/review.md) · [Weathered Asphalt](materials/masonry/weathered-dense-asphalt/review.md) · [Natural Tan Leather](materials/leather/natural-veg-tan-cowhide/review.md) · [Lichen-Covered Granite](materials/stone/map-lichen-granite/review.md) · [Rippled Sand](materials/ground/wind-rippled-dune-sand/review.md) · [Black Slate](materials/stone/natural-riven-black-slate/review.md) · [Cast Iron](materials/metal/clean-sand-cast-gray-iron/review.md) · [Green Zellige Tiles](materials/ceramic/green-handmade-zellige/review.md) · [Aerated Concrete](materials/masonry/pale-low-density-aac/review.md) · [Rusty Steel](materials/metal/adherent-weathering-steel/review.md) · [Old Whitewashed Plaster](materials/plaster/weathered-whitewashed-earthen-plaster/review.md) · [Green Linoleum](materials/flooring/sage-marbled-linoleum/review.md) · [Ochre Star Tiles](materials/ceramic/ochre-star-encaustic-cement/review.md) · [Blue-Fleck Rubber Flooring](materials/flooring/blue-fleck-sbr-rubber-floor/review.md) · [Poured Concrete](materials/masonry/fair-faced-concrete/review.md) · [Frosted Glass](materials/glass/acid-etched-satin-glass/review.md) ([optical pane proof](materials/glass/acid-etched-satin-glass/optical.webp)) · [Old Clay Roof](materials/ceramic/mediterranean-barrel-clay-roof/review.md) · [Corrugated Cardboard](materials/paper/single-face-b-flute-kraft/review.md) · [White Subway Tiles](materials/ceramic/white-subway-tiles/review.md) · [Polished Gray Granite](materials/stone/polished-gray-granite/review.md) · [Steel Diamond Plate](materials/metal/steel-diamond-plate/review.md) · [Bamboo Slat Mat](materials/organic/bamboo-slat-mat/review.md) · [Woven Wire Mesh](materials/metal/woven-wire-mesh/review.md) · [White Marble](materials/stone/polished-white-marble/review.md) · [Black Powder Coat](materials/metal/black-powder-coat/review.md) · [Terracotta Floor Tiles](materials/ceramic/terracotta-floor-tiles/review.md) · [Gray Wool Felt](materials/fabric/gray-wool-felt/review.md) · [Concrete Block Wall](materials/masonry/concrete-block-wall/review.md) · [Corrugated Metal](materials/metal/corrugated-metal/review.md) · [Sandstone Pavers](materials/stone/sandstone-pavers/review.md) · [Orange Peel Paint](materials/plaster/orange-peel-painted-wall/review.md). Native sphere thumbnails in the gallery; each material also includes pathtraced surface detail, flat and oblique renders.

## Experimental preview gallery (not approved)

| Material | Material | Material |
|---|---|---|
|[Hammered Bronze](materials/metal/hammered-bronze/material.matdesk)<br><img src="materials/metal/hammered-bronze/preview.webp" width="200" alt="Hammered Bronze">|[Verdigris Copper](materials/metal/verdigris-copper/material.matdesk)<br><img src="materials/metal/verdigris-copper/preview.webp" width="200" alt="Verdigris Copper">|[Salt-Eroded Sandstone](materials/stone/salt-eroded-sandstone/material.matdesk)<br><img src="materials/stone/salt-eroded-sandstone/preview.webp" width="200" alt="Salt-Eroded Sandstone">|
|[Coquina Limestone](materials/stone/coquina-limestone/material.matdesk)<br><img src="materials/stone/coquina-limestone/preview.webp" width="200" alt="Coquina Limestone">|||

## Agent access

Use [catalog.json](catalog.json) for discovery; filter `status: approved` for release-quality material recipes. [approved-catalog.json](approved-catalog.json) includes only approved entries. Each material directory contains its graph, metadata and previews. Run `matdesk <graph> --interface --json` to inspect available parameter names and types. All recipes are standalone; the only dependency is the Matdesk engine.

## Engine stress-test backlog

[ENGINE_BACKLOG.md](docs/ENGINE_BACKLOG.md) documents reproducible authoring gaps, performance findings, workarounds, proposed fixes and a material-by-material test log. Updated throughout library development.

## Engine compatibility regression

[Regression contract](docs/REGRESSION.md) · [Frozen pixel hashes](qa/regression-baseline.json) · [Initial proof](qa/regression-proof.json). Run `python tools/regression.py --engine /path/to/candidate/matdesk` before releasing an engine update. Every approved material is checked at 512 and 2048, including declared additional maps.

## Quality

Before a recipe is approved: study real photographed material references and physical proportions, render honest PBR previews and details, compare against the references, then obtain an independent visual review. Rework or reject mismatches. Technical tests alone are not a realism pass. Referenced photographs are not redistributed; the procedural assets remain original CC0 recipes.


The initial pipeline's 12 recipes were authored from scratch using Matdesk's documented built-in operations. All passed native PBR export at 1024 × 1024 and native sphere/flat render. Those technical checks refer to the original experimental batch; approved revisions include their own QA and reference review. The full library is a work in progress, not a claim of scanned-material accuracy. All 12 also produced byte-identical 512px exports on repeat, and changed at least four maps when the seed was changed. The measured edge jumps were at most 1.3× mean adjacent-pixel differences for this seed and resolution; this is a numerical seam screen, not a guarantee for every parameter combination. See [QA export results](qa/batch01.json) and [repeat/tiling checks](qa/quality01.json). Generated maps are not stored here.

To reproduce:
```sh
python -m pip install Pillow numpy
python tools/validate.py --engine /path/to/matdesk --size 1024
python tools/quality_checks.py --engine /path/to/matdesk
```

## License

The original library recipes, metadata and generated previews are dedicated to the public domain under [CC0 1.0 Universal](LICENSE). The Matdesk engine itself is separately licensed by its author. These are procedural, AI-assisted materials, not photographs or physical scans.
