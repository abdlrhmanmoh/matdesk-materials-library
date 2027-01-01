# Material studies · development build

**Left** is the catalog graph. **Right** is the proposed revision. Top row shows the lit tile, bottom row the sphere. Both columns use identical Matdesk settings at 512 px with the default front light. Open a comparison at full size to see fine changes. The reference links lead to outside sources. No reference pixels enter a graph or the gallery.

These are editable CC0 studies in catalog order. Each needs independent visual review. The approved graphs, catalog status and frozen maps stay separate. The comparisons are rendered with [Matdesk development commit 9eda84f](https://github.com/abdlrhmanmoh/matdesk/commit/9eda84fc003be878a30a290c5eba6c4354d92714). Build that revision with Rust 1.100.0 and `cargo build --release --locked`. The binary still reports 0.7.0.

Run these commands from the library root with that build on PATH. For an individual test, append a study ID to the last command.

```sh
matdesk materials/metal/hammered-bronze/material.matdesk --batch original flat=512 sphere=512
matdesk studies/hammered-bronze/material.matdesk --batch revision flat=512 sphere=512
python -m pip install Pillow
python studies/check.py "$(command -v matdesk)"
```

[Measured results](checks.json) cover a 1024 px PBR export, matching repeat exports at 256 px, an alternate seed at 256 px and the native seam check at 512 px. The checker compares PNG bytes between repeat runs. WebP comparisons are for viewing. Neither the studies nor these checks change the approved compatibility gate.

## 01 · Hammered Bronze

[Comparison](hammered-bronze/compare.webp) · [Study](hammered-bronze/material.matdesk) · [Original](../materials/metal/hammered-bronze/material.matdesk) · [Reference](<https://www.verob.plus/surfaces/hammered-dark-bronze>)

The dark planished sheet has bright, narrow worn crests around overlapping, uneven tool faces. Separate polished ridges from oxidized bowls and interrupt the highlights with fine abrasion.

<img src="hammered-bronze/compare.webp" width="720" alt="Hammered Bronze — original left, study right">

## 02 · Verdigris Copper

[Comparison](verdigris-copper/compare.webp) · [Study](verdigris-copper/material.matdesk) · [Original](../materials/metal/verdigris-copper/material.matdesk) · [Reference](<https://basiccopper.com/verde-heavyweight-22-mil-24-gauge-copper-sheet/>)

The reference has broad copper islands with ochre transition bands, deep green centers and broken turquoise blooms. Grow oxide and carbonate separately so only exposed copper stays metallic.

<img src="verdigris-copper/compare.webp" width="720" alt="Verdigris Copper — original left, study right">

## 03 · Cream Travertine

[Comparison](honed-travertine/compare.webp) · [Study](honed-travertine/material.matdesk) · [Original](../materials/stone/honed-travertine/material.matdesk) · [Reference](<https://www.mineral-pierre-naturelle.fr/products/travertin-romain-vein-cut-adouci-non-rebouche>)

The slab shows pale calcite ribbons and irregular dark trains of connected pores. Widen only the poorly cemented beds, vary cavity shoulders and keep the honed face planar.

<img src="honed-travertine/compare.webp" width="720" alt="Cream Travertine — original left, study right">

## 04 · Salt-Eroded Sandstone

[Comparison](salt-eroded-sandstone/compare.webp) · [Study](salt-eroded-sandstone/material.matdesk) · [Original](../materials/stone/salt-eroded-sandstone/material.matdesk) · [Reference](<https://en.wikipedia.org/wiki/Tafoni>)

Replace isolated punched pits with communicating chambers, rounded septa and satellite pores following bedding. Warm sand and pale deposits remain separate from occlusion.

<img src="salt-eroded-sandstone/compare.webp" width="720" alt="Salt-Eroded Sandstone — original left, study right">

## 05 · Crackled Fish Scale Tiles

[Comparison](fish-scale-ceramic/compare.webp) · [Study](fish-scale-ceramic/material.matdesk) · [Original](../materials/ceramic/fish-scale-ceramic/material.matdesk) · [Reference](<https://www.cerames.eu/fish-scale-mosaic-marlin-29906.html>)

Bring back the bright clay outline and distinct cobalt, green and turquoise glaze pools seen in the mosaic. Use the development scallop placement with shared edge distortion.

<img src="fish-scale-ceramic/compare.webp" width="720" alt="Crackled Fish Scale Tiles — original left, study right">

## 06 · Hexagon Stone Pavers

[Comparison](basalt-hex-setts/compare.webp) · [Study](basalt-hex-setts/material.matdesk) · [Original](../materials/masonry/basalt-hex-setts/material.matdesk) · [Reference](<https://www.arizonatile.com/products/tile/basalt/>)

The cut paving has charcoal faces against slender light joints. Bring out the saw lines on intact faces and leave the vesicles matte.

<img src="basalt-hex-setts/compare.webp" width="720" alt="Hexagon Stone Pavers — original left, study right">

## 07 · Cork Board

[Comparison](cork-composite/compare.webp) · [Study](cork-composite/material.matdesk) · [Original](../materials/organic/cork-composite/material.matdesk) · [Reference](<https://korkowy.pl/korek-mielony-2-3mm.html>)

The loose cork shows scattered dark bark and light cut faces. Vary open cells with the host granule and retain a flat pressed sheet.

<img src="cork-composite/compare.webp" width="720" alt="Cork Board — original left, study right">

## 08 · Burlap Fabric

[Comparison](coarse-jute-sacking/compare.webp) · [Study](coarse-jute-sacking/material.matdesk) · [Original](../materials/fabric/coarse-jute-sacking/material.matdesk) · [Reference](<https://www.eufabrics.com/hessian-fabrics/29-hessian-fabric-10oz-medium-weight.html>)

The photographed hessian shows tight irregular bundles and thin openings. Broaden the yarn, soften crowns and make the diagonal twist complete whole cycles at the repeat.

<img src="coarse-jute-sacking/compare.webp" width="720" alt="Burlap Fabric — original left, study right">

## 09 · Recycled Kraft Paper

[Comparison](recycled-paper-pulp/compare.webp) · [Study](recycled-paper-pulp/material.matdesk) · [Original](../materials/paper/recycled-paper-pulp/material.matdesk) · [Reference](<https://www.fredaldous.co.uk/products/cairn-eco-kraft-a1-280gsm>)

The sheet has visible irregular shives at normal distance. Increase fleck size and contrast in the pulp without embossing a rough card.

<img src="recycled-paper-pulp/compare.webp" width="720" alt="Recycled Kraft Paper — original left, study right">

## 10 · Rubber Coin Flooring

[Comparison](coin-grip-rubber/compare.webp) · [Study](coin-grip-rubber/material.matdesk) · [Original](../materials/plastic/coin-grip-rubber/material.matdesk) · [Reference](<https://m.made-in-china.com/product/Coin-Design-Penny-Round-Rubber-Mat-Coin-Stud-Rubber-Floor-Sheet-for-Vans-2047862072.html>)

The mat shows satin disc shoulders and dull fine grain on the flats. Narrow the polished contact ring to the inside edge and add shallow patchy wear on raised tops.

<img src="coin-grip-rubber/compare.webp" width="720" alt="Rubber Coin Flooring — original left, study right">

## 11 · Galvanized Steel

[Comparison](galvanized-spangle/compare.webp) · [Study](galvanized-spangle/material.matdesk) · [Original](../materials/metal/galvanized-spangle/material.matdesk) · [Reference](<https://mono.ipros.com/product/detail/2000800084/>)

Zinc has continuous faceted crystals with directional broken arms. Keep the nucleus ID through the distorted boundary, remove the flood-fill moat and vary branch spacing.

<img src="galvanized-spangle/compare.webp" width="720" alt="Galvanized Steel — original left, study right">

## 12 · Coquina Limestone

[Comparison](coquina-limestone/compare.webp) · [Study](coquina-limestone/material.matdesk) · [Original](../materials/stone/coquina-limestone/material.matdesk) · [Reference](<https://railsback.org/BS/SA02.jpeg>)

The geological photo is densely packed with pale broken shell sections. Use overlapping curved valves, angular fragments and exposed cement pockets in a 240 mm study.

<img src="coquina-limestone/compare.webp" width="720" alt="Coquina Limestone — original left, study right">

## 13 · Old Red Brick

[Comparison](reclaimed-red-clay-brick/compare.webp) · [Study](reclaimed-red-clay-brick/material.matdesk) · [Original](../materials/masonry/reclaimed-red-clay-brick/material.matdesk) · [Reference](<https://www.pointbuilders.co.uk/lime-pointing>)

The reclaimed wall has soot-darkened individual bricks beside cleaner fired reds. Break up the uniform surface lime and deepen selected kiln flashes.

<img src="reclaimed-red-clay-brick/compare.webp" width="720" alt="Old Red Brick — original left, study right">

## 14 · Cream Terrazzo

[Comparison](cream-marble-terrazzo/compare.webp) · [Study](cream-marble-terrazzo/material.matdesk) · [Original](../materials/stone/cream-marble-terrazzo/material.matdesk) · [Reference](<https://terrazzo.nz/tiles>)

The polished terrazzo shows sharp contrasting stone sections in a quiet binder. Distinguish calcite and darker marble faces by grain, vein and gloss while retaining cream cement.

<img src="cream-marble-terrazzo/compare.webp" width="720" alt="Cream Terrazzo — original left, study right">

## 15 · Lime Plaster

[Comparison](fine-sand-lime-plaster/compare.webp) · [Study](fine-sand-lime-plaster/material.matdesk) · [Original](../materials/plaster/fine-sand-lime-plaster/material.matdesk) · [Reference](<https://www.bretagne-materiaux.fr/p/platre-isolation/enduit-parement-de-restauration-parlumiere-fin-blanc-casse-g20-sac-de-25kg-A7812576>)

The fine lime sample is shallow and matte. Let trowel compression locally polish the lime and partly bury the sand, with a little more mineral mottling.

<img src="fine-sand-lime-plaster/compare.webp" width="720" alt="Lime Plaster — original left, study right">

## 16 · Brushed Stainless Steel

[Comparison](satin-brushed-stainless-steel/compare.webp) · [Study](satin-brushed-stainless-steel/material.matdesk) · [Original](../materials/metal/satin-brushed-stainless-steel/material.matdesk) · [Reference](<https://hermessteel.en.made-in-china.com/product/jqBJPcAvLwpX/China-201-304-316-430-Matt-Finish-No-4-Brush-Finished-Stainless-Steel-Brushed-Color-Sheets-for-Decoration.html>)

The sheet stock shows long machining tracks. Stretch reflections across the horizontal brush direction with native anisotropy, leaving the base color free of painted highlights.

<img src="satin-brushed-stainless-steel/compare.webp" width="720" alt="Brushed Stainless Steel — original left, study right">

## 17 · Weathered Asphalt

[Comparison](weathered-dense-asphalt/compare.webp) · [Study](weathered-dense-asphalt/material.matdesk) · [Original](../materials/masonry/weathered-dense-asphalt/material.matdesk) · [Reference](<https://www.photo-ac.com/main/detail/33860155>)

The worn road surface has exposed pale aggregate against darker interstices. Increase face exposure, polish the highest grains and retain rough binder between them.

<img src="weathered-dense-asphalt/compare.webp" width="720" alt="Weathered Asphalt — original left, study right">

## 18 · Natural Tan Leather

[Comparison](natural-veg-tan-cowhide/compare.webp) · [Study](natural-veg-tan-cowhide/material.matdesk) · [Original](../materials/leather/natural-veg-tan-cowhide/material.matdesk) · [Reference](<https://cdn11.bigcommerce.com/s-hagvv3y8fr/images/stencil/500x659/products/2363/2770/virginia-natural__56182.1727816564.jpg>)

The hide should stay smooth at arm’s length. Cluster follicles along the natural grain and shift polish to the compressed zones for a broken satin response.

<img src="natural-veg-tan-cowhide/compare.webp" width="720" alt="Natural Tan Leather — original left, study right">

## 19 · Lichen-Covered Granite

[Comparison](map-lichen-granite/compare.webp) · [Study](map-lichen-granite/material.matdesk) · [Original](../materials/stone/map-lichen-granite/material.matdesk) · [Reference](<https://www.anbg.gov.au/abrs/lichenlist/images/BB_Rhizocarpon_geographicum.jpg>)

The yellow-green areoles sit like islands on a dark prothallus. Widen gaps, vary raised centers and leave more exposed granite between colonies.

<img src="map-lichen-granite/compare.webp" width="720" alt="Lichen-Covered Granite — original left, study right">

## 20 · Rippled Sand

[Comparison](wind-rippled-dune-sand/compare.webp) · [Study](wind-rippled-dune-sand/material.matdesk) · [Original](../materials/ground/wind-rippled-dune-sand/material.matdesk) · [Reference](<https://commons.wikimedia.org/wiki/File:Beach_Waves_In_The_Sand_(Unsplash).jpg>)

The photograph shows warm sand and sinuous branching crests. Add crest-dependent grain sorting, vary relief with local wind exposure and soften the sharpest lee slopes.

<img src="wind-rippled-dune-sand/compare.webp" width="720" alt="Rippled Sand — original left, study right">

## 21 · Black Slate

[Comparison](natural-riven-black-slate/compare.webp) · [Study](natural-riven-black-slate/material.matdesk) · [Original](../materials/stone/natural-riven-black-slate/material.matdesk) · [Reference](<https://mrs-stone-store.com/products/brazilian-natural-riven-slate-paving>)

Cleft slate catches light along thin shelves. Sharpen the broken layer transitions, darken the body and vary sheen along fresh cleavages.

<img src="natural-riven-black-slate/compare.webp" width="720" alt="Black Slate — original left, study right">

## 22 · Cast Iron

[Comparison](clean-sand-cast-gray-iron/compare.webp) · [Study](clean-sand-cast-gray-iron/material.matdesk) · [Original](../materials/metal/clean-sand-cast-gray-iron/material.matdesk) · [Reference](<https://ja.nc-net.or.jp/company/79101/product/detail/247564/>)

Sand casting shows a broad soft highlight broken into grain. Couple the mold texture to roughness and scatter darker fine pits over a warmer gray alloy.

<img src="clean-sand-cast-gray-iron/compare.webp" width="720" alt="Cast Iron — original left, study right">

## 23 · Green Zellige Tiles

[Comparison](green-handmade-zellige/compare.webp) · [Study](green-handmade-zellige/material.matdesk) · [Original](../materials/ceramic/green-handmade-zellige/material.matdesk) · [Reference](<https://www.tilesofezra.com/products/ezr1010-dark-green-zellige>)

The square samples are deep bottle green with uneven face reflections and tiny clay breaks. Darken the pooled glaze, tilt individual faces and uncover occasional pale pinholes.

<img src="green-handmade-zellige/compare.webp" width="720" alt="Green Zellige Tiles — original left, study right">

## 24 · Aerated Concrete

[Comparison](pale-low-density-aac/compare.webp) · [Study](pale-low-density-aac/material.matdesk) · [Original](../materials/masonry/pale-low-density-aac/material.matdesk) · [Reference](<https://www.stif-idf.fr/tout-savoir-sur-le-beton-cellulaire/>)

The cut aerated block reads pale around open cells, with smaller pores filling the gaps. Keep more solid web between large bubbles and roughen exposed pore walls.

<img src="pale-low-density-aac/compare.webp" width="720" alt="Aerated Concrete — original left, study right">

## 25 · Rusty Steel

[Comparison](adherent-weathering-steel/compare.webp) · [Study](adherent-weathering-steel/material.matdesk) · [Original](../materials/metal/adherent-weathering-steel/material.matdesk) · [Reference](<https://www.gescosteel.com/news/cortena-weathering-steel-plate-introduction-what-is-weathering-steel-plate-161723.html>)

The steel sheet shows broad dark oxide zones and local orange blooms. Tie bright grains and subtle roughness changes to the maturity of the oxide.

<img src="adherent-weathering-steel/compare.webp" width="720" alt="Rusty Steel — original left, study right">

## 26 · Old Whitewashed Plaster

[Comparison](weathered-whitewashed-earthen-plaster/compare.webp) · [Study](weathered-whitewashed-earthen-plaster/material.matdesk) · [Original](../materials/plaster/weathered-whitewashed-earthen-plaster/material.matdesk) · [Reference](<https://www.housedigest.com/1786022/disadvantages-lime-wash-home-wall-exterior/>)

A softly brushed lime finish survives between the damaged patches. Preserve the chalky wash, break the raised perimeter and let damp reach into exposed earth.

<img src="weathered-whitewashed-earthen-plaster/compare.webp" width="720" alt="Old Whitewashed Plaster — original left, study right">

## 27 · Green Linoleum

[Comparison](sage-marbled-linoleum/compare.webp) · [Study](sage-marbled-linoleum/material.matdesk) · [Original](../materials/flooring/sage-marbled-linoleum/material.matdesk) · [Reference](<https://www.baumuster.ch/de/Linoleum__18/getProdInfos_-_2221/getProdInfos_-_2221/>)

Pressed linoleum has buff and cool flecks within the sage ground. Bring out the two scales of embedded pigment and reduce relief in the calendered sheet.

<img src="sage-marbled-linoleum/compare.webp" width="720" alt="Green Linoleum — original left, study right">

## 28 · Ochre Star Tiles

[Comparison](ochre-star-encaustic-cement/compare.webp) · [Study](ochre-star-encaustic-cement/material.matdesk) · [Original](../materials/ceramic/ochre-star-encaustic-cement/material.matdesk) · [Reference](<https://brickandstone.it/products/cementine-con-rombo>)

Reclaimed cement tiles have warm ochre and deep charcoal inlays with dulled traffic wear. Use scuffs to interrupt polish across the flush pigment boundary.

<img src="ochre-star-encaustic-cement/compare.webp" width="720" alt="Ochre Star Tiles — original left, study right">

## 29 · Blue-Fleck Rubber Flooring

[Comparison](blue-fleck-sbr-rubber-floor/compare.webp) · [Study](blue-fleck-sbr-rubber-floor/material.matdesk) · [Original](../materials/flooring/blue-fleck-sbr-rubber-floor/material.matdesk) · [Reference](<https://metropolitana.com.uy/pisos-de-goma/piso-de-goma-metrofit-3mm-deportivo-y-fitness>)

The flooring sample has a mix of bright and muted blue chips over a compressed black backing. Vary the tone by chip, with smoother colored rubber and lower binder.

<img src="blue-fleck-sbr-rubber-floor/compare.webp" width="720" alt="Blue-Fleck Rubber Flooring — original left, study right">
