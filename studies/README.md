# Material studies · development build

**Left** is the catalog graph. **Right** is the proposed revision. Top row shows the lit tile, bottom row the sphere. Both columns use identical Matdesk settings at 512 px with the default front light. Open a comparison at full size to see fine changes. The links lead to visual references. Where a source was unavailable, I used a related specimen, including the Salt Point tafoni photograph for sandstone. No reference pixels enter a graph or the gallery.

These 49 editable CC0 studies follow the [catalog at 388cc4e](https://github.com/abdlrhmanmoh/matdesk-materials-library/blob/388cc4e/catalog.json). Each needs independent visual review. The approved graphs, catalog status and frozen maps stay separate. The comparisons are rendered with [Matdesk development commit 9eda84f](https://github.com/abdlrhmanmoh/matdesk/commit/9eda84fc003be878a30a290c5eba6c4354d92714). Build that revision with Rust 1.100.0 and `cargo build --release --locked`. The binary still reports 0.7.0.

Run these commands from the library root with that build on PATH. For an individual test, append a study ID to the last command.

```sh
matdesk materials/metal/hammered-bronze/material.matdesk --batch original flat=512 sphere=512
matdesk studies/hammered-bronze/material.matdesk --batch revision flat=512 sphere=512
python -m pip install Pillow
python studies/check.py "$(command -v matdesk)"
```

[Measured results](checks.json) cover a 1024 px PBR export, matching repeat exports at 256 px, an alternate seed at 256 px, a numeric control edit at 512 px and the native seam check at 512 px. The checker compares PNG bytes between repeat runs. WebP comparisons are for viewing. Neither the studies nor these checks change the approved compatibility gate.

### Review notes

The four early experiments have broader changes. The bronze emphasizes polished crests around dark hammered faces. Copper separates metal from multiple oxide layers. Sandstone uses a deeper 59 mm height range to model linked cavities, and coquina shows a smaller 240 mm repeat to resolve broken valves. The other studies keep the original scale. Highlights on brushed steel and wire mesh use two extra material maps.

The 49 studies exported 302 maps at 1024 px. The native seam check reported no cuts at 512 px. This describes the tested settings only. [MDL-21](../docs/ENGINE_BACKLOG.md#mdl-21--detect-lost-mask-coverage-in-low-resolution-previews-p2-authoring) documents undersampling in the bamboo gaps, paver joints and shingle lips at 192 px. Fine relief on polished stone, glass and linoleum is subtle at small sizes.

### Quick links

[01 Hammered Bronze](#study-1) · [02 Verdigris Copper](#study-2) · [03 Cream Travertine](#study-3) · [04 Salt-Eroded Sandstone](#study-4)

[05 Crackled Fish Scale Tiles](#study-5) · [06 Hexagon Stone Pavers](#study-6) · [07 Cork Board](#study-7) · [08 Burlap Fabric](#study-8)

[09 Recycled Kraft Paper](#study-9) · [10 Rubber Coin Flooring](#study-10) · [11 Galvanized Steel](#study-11) · [12 Coquina Limestone](#study-12)

[13 Old Red Brick](#study-13) · [14 Cream Terrazzo](#study-14) · [15 Lime Plaster](#study-15) · [16 Brushed Stainless Steel](#study-16)

[17 Weathered Asphalt](#study-17) · [18 Natural Tan Leather](#study-18) · [19 Lichen-Covered Granite](#study-19) · [20 Rippled Sand](#study-20)

[21 Black Slate](#study-21) · [22 Cast Iron](#study-22) · [23 Green Zellige Tiles](#study-23) · [24 Aerated Concrete](#study-24)

[25 Rusty Steel](#study-25) · [26 Old Whitewashed Plaster](#study-26) · [27 Green Linoleum](#study-27) · [28 Ochre Star Tiles](#study-28)

[29 Blue-Fleck Rubber Flooring](#study-29) · [30 Poured Concrete](#study-30) · [31 Frosted Glass](#study-31) · [32 Old Clay Roof](#study-32)

[33 Corrugated Cardboard](#study-33) · [34 White Subway Tiles](#study-34) · [35 Polished Gray Granite](#study-35) · [36 Steel Diamond Plate](#study-36)

[37 Bamboo Slat Mat](#study-37) · [38 Woven Wire Mesh](#study-38) · [39 White Marble](#study-39) · [40 Black Powder Coat](#study-40)

[41 Terracotta Floor Tiles](#study-41) · [42 Gray Wool Felt](#study-42) · [43 Concrete Block Wall](#study-43) · [44 Corrugated Metal](#study-44)

[45 Sandstone Pavers](#study-45) · [46 Orange Peel Paint](#study-46) · [47 Old Laid Paper](#study-47) · [48 Asphalt Roof Shingles](#study-48)

[49 Acoustic Ceiling Tiles](#study-49)


<a name="study-1"></a>

## 01 · Hammered Bronze

[Comparison](hammered-bronze/compare.webp) · [Study](hammered-bronze/material.matdesk) · [Original](../materials/metal/hammered-bronze/material.matdesk) · [Reference](<https://www.verob.plus/surfaces/hammered-dark-bronze>)

The dark planished sheet has bright, narrow worn crests around overlapping, uneven tool faces. Separate polished ridges from oxidized bowls and interrupt the highlights with fine abrasion.

<img src="hammered-bronze/compare.webp" width="720" alt="Hammered Bronze — original left, study right">


<a name="study-2"></a>

## 02 · Verdigris Copper

[Comparison](verdigris-copper/compare.webp) · [Study](verdigris-copper/material.matdesk) · [Original](../materials/metal/verdigris-copper/material.matdesk) · [Reference](<https://basiccopper.com/verde-heavyweight-22-mil-24-gauge-copper-sheet/>)

The reference has broad copper islands with ochre transition bands, deep green centers and broken turquoise blooms. Grow oxide and carbonate separately so only exposed copper stays metallic.

<img src="verdigris-copper/compare.webp" width="720" alt="Verdigris Copper — original left, study right">


<a name="study-3"></a>

## 03 · Cream Travertine

[Comparison](honed-travertine/compare.webp) · [Study](honed-travertine/material.matdesk) · [Original](../materials/stone/honed-travertine/material.matdesk) · [Reference](<https://www.mineral-pierre-naturelle.fr/products/travertin-romain-vein-cut-adouci-non-rebouche>)

The slab shows pale calcite ribbons and irregular dark trains of connected pores. Widen only the poorly cemented beds, vary cavity shoulders and keep the honed face planar.

<img src="honed-travertine/compare.webp" width="720" alt="Cream Travertine — original left, study right">


<a name="study-4"></a>

## 04 · Salt-Eroded Sandstone

[Comparison](salt-eroded-sandstone/compare.webp) · [Study](salt-eroded-sandstone/material.matdesk) · [Original](../materials/stone/salt-eroded-sandstone/material.matdesk) · [Reference](<https://en.wikipedia.org/wiki/Tafoni>)

Replace isolated punched pits with communicating chambers, rounded septa and satellite pores following bedding. Warm sand and pale deposits remain separate from occlusion.

<img src="salt-eroded-sandstone/compare.webp" width="720" alt="Salt-Eroded Sandstone — original left, study right">


<a name="study-5"></a>

## 05 · Crackled Fish Scale Tiles

[Comparison](fish-scale-ceramic/compare.webp) · [Study](fish-scale-ceramic/material.matdesk) · [Original](../materials/ceramic/fish-scale-ceramic/material.matdesk) · [Reference](<https://www.cerames.eu/fish-scale-mosaic-marlin-29906.html>)

Bring back the bright clay outline and distinct cobalt, green and turquoise glaze pools seen in the mosaic. Use the development scallop placement with shared edge distortion.

<img src="fish-scale-ceramic/compare.webp" width="720" alt="Crackled Fish Scale Tiles — original left, study right">


<a name="study-6"></a>

## 06 · Hexagon Stone Pavers

[Comparison](basalt-hex-setts/compare.webp) · [Study](basalt-hex-setts/material.matdesk) · [Original](../materials/masonry/basalt-hex-setts/material.matdesk) · [Reference](<https://www.arizonatile.com/products/tile/basalt/>)

The cut paving has charcoal faces against slender light joints. Bring out the saw lines on intact faces and leave the vesicles matte.

<img src="basalt-hex-setts/compare.webp" width="720" alt="Hexagon Stone Pavers — original left, study right">


<a name="study-7"></a>

## 07 · Cork Board

[Comparison](cork-composite/compare.webp) · [Study](cork-composite/material.matdesk) · [Original](../materials/organic/cork-composite/material.matdesk) · [Reference](<https://korkowy.pl/korek-mielony-2-3mm.html>)

The loose cork shows scattered dark bark and light cut faces. Vary open cells with the host granule and retain a flat pressed sheet.

<img src="cork-composite/compare.webp" width="720" alt="Cork Board — original left, study right">


<a name="study-8"></a>

## 08 · Burlap Fabric

[Comparison](coarse-jute-sacking/compare.webp) · [Study](coarse-jute-sacking/material.matdesk) · [Original](../materials/fabric/coarse-jute-sacking/material.matdesk) · [Reference](<https://www.eufabrics.com/hessian-fabrics/29-hessian-fabric-10oz-medium-weight.html>)

The photographed hessian shows tight irregular bundles and thin openings. Broaden the yarn, soften crowns and make the diagonal twist complete whole cycles at the repeat.

<img src="coarse-jute-sacking/compare.webp" width="720" alt="Burlap Fabric — original left, study right">


<a name="study-9"></a>

## 09 · Recycled Kraft Paper

[Comparison](recycled-paper-pulp/compare.webp) · [Study](recycled-paper-pulp/material.matdesk) · [Original](../materials/paper/recycled-paper-pulp/material.matdesk) · [Reference](<https://www.fredaldous.co.uk/products/cairn-eco-kraft-a1-280gsm>)

The sheet has visible irregular shives at normal distance. Increase fleck size and contrast in the pulp without embossing a rough card.

<img src="recycled-paper-pulp/compare.webp" width="720" alt="Recycled Kraft Paper — original left, study right">


<a name="study-10"></a>

## 10 · Rubber Coin Flooring

[Comparison](coin-grip-rubber/compare.webp) · [Study](coin-grip-rubber/material.matdesk) · [Original](../materials/plastic/coin-grip-rubber/material.matdesk) · [Reference](<https://m.made-in-china.com/product/Coin-Design-Penny-Round-Rubber-Mat-Coin-Stud-Rubber-Floor-Sheet-for-Vans-2047862072.html>)

The mat shows satin disc shoulders and dull fine grain on the flats. Narrow the polished contact ring to the inside edge and add shallow patchy wear on raised tops.

<img src="coin-grip-rubber/compare.webp" width="720" alt="Rubber Coin Flooring — original left, study right">


<a name="study-11"></a>

## 11 · Galvanized Steel

[Comparison](galvanized-spangle/compare.webp) · [Study](galvanized-spangle/material.matdesk) · [Original](../materials/metal/galvanized-spangle/material.matdesk) · [Reference](<https://mono.ipros.com/product/detail/2000800084/>)

Zinc has continuous faceted crystals with directional broken arms. Keep the nucleus ID through the distorted boundary, remove the flood-fill moat and vary branch spacing.

<img src="galvanized-spangle/compare.webp" width="720" alt="Galvanized Steel — original left, study right">


<a name="study-12"></a>

## 12 · Coquina Limestone

[Comparison](coquina-limestone/compare.webp) · [Study](coquina-limestone/material.matdesk) · [Original](../materials/stone/coquina-limestone/material.matdesk) · [Reference](<https://railsback.org/BS/SA02.jpeg>)

The geological photo is densely packed with pale broken shell sections. Use overlapping curved valves, angular fragments and exposed cement pockets in a 240 mm study.

<img src="coquina-limestone/compare.webp" width="720" alt="Coquina Limestone — original left, study right">


<a name="study-13"></a>

## 13 · Old Red Brick

[Comparison](reclaimed-red-clay-brick/compare.webp) · [Study](reclaimed-red-clay-brick/material.matdesk) · [Original](../materials/masonry/reclaimed-red-clay-brick/material.matdesk) · [Reference](<https://www.pointbuilders.co.uk/lime-pointing>)

The reclaimed wall has soot-darkened individual bricks beside cleaner fired reds. Break up the uniform surface lime and deepen selected kiln flashes.

<img src="reclaimed-red-clay-brick/compare.webp" width="720" alt="Old Red Brick — original left, study right">


<a name="study-14"></a>

## 14 · Cream Terrazzo

[Comparison](cream-marble-terrazzo/compare.webp) · [Study](cream-marble-terrazzo/material.matdesk) · [Original](../materials/stone/cream-marble-terrazzo/material.matdesk) · [Reference](<https://terrazzo.nz/tiles>)

The polished terrazzo shows sharp contrasting stone sections in a quiet binder. Distinguish calcite and darker marble faces by grain, vein and gloss while retaining cream cement.

<img src="cream-marble-terrazzo/compare.webp" width="720" alt="Cream Terrazzo — original left, study right">


<a name="study-15"></a>

## 15 · Lime Plaster

[Comparison](fine-sand-lime-plaster/compare.webp) · [Study](fine-sand-lime-plaster/material.matdesk) · [Original](../materials/plaster/fine-sand-lime-plaster/material.matdesk) · [Reference](<https://www.bretagne-materiaux.fr/p/platre-isolation/enduit-parement-de-restauration-parlumiere-fin-blanc-casse-g20-sac-de-25kg-A7812576>)

The fine lime sample is shallow and matte. Let trowel compression locally polish the lime and partly bury the sand, with a little more mineral mottling.

<img src="fine-sand-lime-plaster/compare.webp" width="720" alt="Lime Plaster — original left, study right">


<a name="study-16"></a>

## 16 · Brushed Stainless Steel

[Comparison](satin-brushed-stainless-steel/compare.webp) · [Study](satin-brushed-stainless-steel/material.matdesk) · [Original](../materials/metal/satin-brushed-stainless-steel/material.matdesk) · [Reference](<https://hermessteel.en.made-in-china.com/product/jqBJPcAvLwpX/China-201-304-316-430-Matt-Finish-No-4-Brush-Finished-Stainless-Steel-Brushed-Color-Sheets-for-Decoration.html>)

The sheet stock shows long machining tracks. Stretch reflections across the horizontal brush direction with native anisotropy, leaving the base color free of painted highlights.

<img src="satin-brushed-stainless-steel/compare.webp" width="720" alt="Brushed Stainless Steel — original left, study right">


<a name="study-17"></a>

## 17 · Weathered Asphalt

[Comparison](weathered-dense-asphalt/compare.webp) · [Study](weathered-dense-asphalt/material.matdesk) · [Original](../materials/masonry/weathered-dense-asphalt/material.matdesk) · [Reference](<https://www.photo-ac.com/main/detail/33860155>)

The worn road surface has exposed pale aggregate against darker interstices. Increase face exposure, polish the highest grains and retain rough binder between them.

<img src="weathered-dense-asphalt/compare.webp" width="720" alt="Weathered Asphalt — original left, study right">


<a name="study-18"></a>

## 18 · Natural Tan Leather

[Comparison](natural-veg-tan-cowhide/compare.webp) · [Study](natural-veg-tan-cowhide/material.matdesk) · [Original](../materials/leather/natural-veg-tan-cowhide/material.matdesk) · [Reference](<https://cdn11.bigcommerce.com/s-hagvv3y8fr/images/stencil/500x659/products/2363/2770/virginia-natural__56182.1727816564.jpg>)

The hide should stay smooth at arm’s length. Cluster follicles along the natural grain and shift polish to the compressed zones for a broken satin response.

<img src="natural-veg-tan-cowhide/compare.webp" width="720" alt="Natural Tan Leather — original left, study right">


<a name="study-19"></a>

## 19 · Lichen-Covered Granite

[Comparison](map-lichen-granite/compare.webp) · [Study](map-lichen-granite/material.matdesk) · [Original](../materials/stone/map-lichen-granite/material.matdesk) · [Reference](<https://www.anbg.gov.au/abrs/lichenlist/images/BB_Rhizocarpon_geographicum.jpg>)

The yellow-green areoles sit like islands on a dark prothallus. Widen gaps, vary raised centers and leave more exposed granite between colonies.

<img src="map-lichen-granite/compare.webp" width="720" alt="Lichen-Covered Granite — original left, study right">


<a name="study-20"></a>

## 20 · Rippled Sand

[Comparison](wind-rippled-dune-sand/compare.webp) · [Study](wind-rippled-dune-sand/material.matdesk) · [Original](../materials/ground/wind-rippled-dune-sand/material.matdesk) · [Reference](<https://commons.wikimedia.org/wiki/File:Beach_Waves_In_The_Sand_(Unsplash).jpg>)

The photograph shows warm sand and sinuous branching crests. Add crest-dependent grain sorting, vary relief with local wind exposure and soften the sharpest lee slopes.

<img src="wind-rippled-dune-sand/compare.webp" width="720" alt="Rippled Sand — original left, study right">

Raking light · [Open comparison](wind-rippled-dune-sand/front-plane.webp)

<img src="wind-rippled-dune-sand/front-plane.webp" width="720" alt="Raking light — original left, study right">

`matdesk FILE --final 480 320 out.png shape=ground maps=1024 yaw=9 pitch=22 zoom=1.25 samples=12 sky=overcast sky_strength=.13 lamp=yaw:162,pitch:7,strength:3.6`


<a name="study-21"></a>

## 21 · Black Slate

[Comparison](natural-riven-black-slate/compare.webp) · [Study](natural-riven-black-slate/material.matdesk) · [Original](../materials/stone/natural-riven-black-slate/material.matdesk) · [Reference](<https://mrs-stone-store.com/products/brazilian-natural-riven-slate-paving>)

Cleft slate catches light along thin shelves. Sharpen the broken layer transitions, darken the body and vary sheen along fresh cleavages.

<img src="natural-riven-black-slate/compare.webp" width="720" alt="Black Slate — original left, study right">


<a name="study-22"></a>

## 22 · Cast Iron

[Comparison](clean-sand-cast-gray-iron/compare.webp) · [Study](clean-sand-cast-gray-iron/material.matdesk) · [Original](../materials/metal/clean-sand-cast-gray-iron/material.matdesk) · [Reference](<https://ja.nc-net.or.jp/company/79101/product/detail/247564/>)

Sand casting shows a broad soft highlight broken into grain. Couple the mold texture to roughness and scatter darker fine pits over a warmer gray alloy.

<img src="clean-sand-cast-gray-iron/compare.webp" width="720" alt="Cast Iron — original left, study right">


<a name="study-23"></a>

## 23 · Green Zellige Tiles

[Comparison](green-handmade-zellige/compare.webp) · [Study](green-handmade-zellige/material.matdesk) · [Original](../materials/ceramic/green-handmade-zellige/material.matdesk) · [Reference](<https://www.tilesofezra.com/products/ezr1010-dark-green-zellige>)

The square samples are deep bottle green with uneven face reflections and tiny clay breaks. Darken the pooled glaze, tilt individual faces and uncover occasional pale pinholes.

<img src="green-handmade-zellige/compare.webp" width="720" alt="Green Zellige Tiles — original left, study right">


<a name="study-24"></a>

## 24 · Aerated Concrete

[Comparison](pale-low-density-aac/compare.webp) · [Study](pale-low-density-aac/material.matdesk) · [Original](../materials/masonry/pale-low-density-aac/material.matdesk) · [Reference](<https://www.stif-idf.fr/tout-savoir-sur-le-beton-cellulaire/>)

The cut aerated block reads pale around open cells, with smaller pores filling the gaps. Keep more solid web between large bubbles and roughen exposed pore walls.

<img src="pale-low-density-aac/compare.webp" width="720" alt="Aerated Concrete — original left, study right">


<a name="study-25"></a>

## 25 · Rusty Steel

[Comparison](adherent-weathering-steel/compare.webp) · [Study](adherent-weathering-steel/material.matdesk) · [Original](../materials/metal/adherent-weathering-steel/material.matdesk) · [Reference](<https://www.gescosteel.com/news/cortena-weathering-steel-plate-introduction-what-is-weathering-steel-plate-161723.html>)

The steel sheet shows broad dark oxide zones and local orange blooms. Tie bright grains and subtle roughness changes to the maturity of the oxide.

<img src="adherent-weathering-steel/compare.webp" width="720" alt="Rusty Steel — original left, study right">


<a name="study-26"></a>

## 26 · Old Whitewashed Plaster

[Comparison](weathered-whitewashed-earthen-plaster/compare.webp) · [Study](weathered-whitewashed-earthen-plaster/material.matdesk) · [Original](../materials/plaster/weathered-whitewashed-earthen-plaster/material.matdesk) · [Reference](<https://www.housedigest.com/1786022/disadvantages-lime-wash-home-wall-exterior/>)

A softly brushed lime finish survives between the damaged patches. Preserve the chalky wash, break the raised perimeter and let damp reach into exposed earth.

<img src="weathered-whitewashed-earthen-plaster/compare.webp" width="720" alt="Old Whitewashed Plaster — original left, study right">


<a name="study-27"></a>

## 27 · Green Linoleum

[Comparison](sage-marbled-linoleum/compare.webp) · [Study](sage-marbled-linoleum/material.matdesk) · [Original](../materials/flooring/sage-marbled-linoleum/material.matdesk) · [Reference](<https://www.baumuster.ch/de/Linoleum__18/getProdInfos_-_2221/getProdInfos_-_2221/>)

Pressed linoleum has buff and cool flecks within the sage ground. Bring out the two scales of embedded pigment and reduce relief in the calendered sheet.

<img src="sage-marbled-linoleum/compare.webp" width="720" alt="Green Linoleum — original left, study right">


<a name="study-28"></a>

## 28 · Ochre Star Tiles

[Comparison](ochre-star-encaustic-cement/compare.webp) · [Study](ochre-star-encaustic-cement/material.matdesk) · [Original](../materials/ceramic/ochre-star-encaustic-cement/material.matdesk) · [Reference](<https://brickandstone.it/products/cementine-con-rombo>)

Reclaimed cement tiles have warm ochre and deep charcoal inlays with dulled traffic wear. Use scuffs to interrupt polish across the flush pigment boundary.

<img src="ochre-star-encaustic-cement/compare.webp" width="720" alt="Ochre Star Tiles — original left, study right">


<a name="study-29"></a>

## 29 · Blue-Fleck Rubber Flooring

[Comparison](blue-fleck-sbr-rubber-floor/compare.webp) · [Study](blue-fleck-sbr-rubber-floor/material.matdesk) · [Original](../materials/flooring/blue-fleck-sbr-rubber-floor/material.matdesk) · [Reference](<https://metropolitana.com.uy/pisos-de-goma/piso-de-goma-metrofit-3mm-deportivo-y-fitness>)

The flooring sample has a mix of bright and muted blue chips over a compressed black backing. Vary the tone by chip, with smoother colored rubber and lower binder.

<img src="blue-fleck-sbr-rubber-floor/compare.webp" width="720" alt="Blue-Fleck Rubber Flooring — original left, study right">


<a name="study-30"></a>

## 30 · Poured Concrete

[Comparison](fair-faced-concrete/compare.webp) · [Study](fair-faced-concrete/material.matdesk) · [Original](../materials/masonry/fair-faced-concrete/material.matdesk) · [Reference](<https://komerco.com.au/blogs/information-hub/bug-holes-in-off-form-concrete>)

The poured panel has a subdued cool cast and small groups of air holes. Increase the spread of void sizes and let the formwork imprint subtly interrupt the finish.

<img src="fair-faced-concrete/compare.webp" width="720" alt="Poured Concrete — original left, study right">


<a name="study-31"></a>

## 31 · Frosted Glass

[Comparison](acid-etched-satin-glass/compare.webp) · [Study](acid-etched-satin-glass/material.matdesk) · [Original](../materials/glass/acid-etched-satin-glass/material.matdesk) · [Reference](<https://www.baumuster.ch/de/Satiniertes_Glas__18/getProdInfos_-_3855/getProdInfos_-_3855/>)

The satin pane has an almost colorless face. Model a 5 mm sheet with IOR 1.5, keep the etch microscopic and soften the frosting for near-object visibility. The chart below shows the change in transmitted blur.

<img src="acid-etched-satin-glass/compare.webp" width="720" alt="Frosted Glass — original left, study right">

Transmission chart · [Open comparison](acid-etched-satin-glass/chart-sphere.webp)

<img src="acid-etched-satin-glass/chart-sphere.webp" width="720" alt="Transmission chart — original left, study right">

`matdesk --light chart FILE --view sphere 640 out.png`


<a name="study-32"></a>

## 32 · Old Clay Roof

[Comparison](mediterranean-barrel-clay-roof/compare.webp) · [Study](mediterranean-barrel-clay-roof/material.matdesk) · [Original](../materials/ceramic/mediterranean-barrel-clay-roof/material.matdesk) · [Reference](<https://tejasborja.com/en/roof-tile/c-40-19/>)

Keep the rounded barrel profile and expose more warm fired clay on caps. Accumulate matte fines along sheltered pans and scuffed lips.

<img src="mediterranean-barrel-clay-roof/compare.webp" width="720" alt="Old Clay Roof — original left, study right">


<a name="study-33"></a>

## 33 · Corrugated Cardboard

[Comparison](single-face-b-flute-kraft/compare.webp) · [Study](single-face-b-flute-kraft/material.matdesk) · [Original](../materials/paper/single-face-b-flute-kraft/material.matdesk) · [Reference](<https://www.couriersupplies.co.nz/products/corrugated-single-face-cardboard-roll-b-flute-3mm-900mm-x-75m>)

The roll combines regular rounded flutes with matte paper fibers. Slightly flatten compressed tips, vary contact sheen and separate long pulp streaks from paper grain.

<img src="single-face-b-flute-kraft/compare.webp" width="720" alt="Corrugated Cardboard — original left, study right">


<a name="study-34"></a>

## 34 · White Subway Tiles

[Comparison](white-subway-tiles/compare.webp) · [Study](white-subway-tiles/material.matdesk) · [Original](../materials/ceramic/white-subway-tiles/material.matdesk) · [Reference](<https://www.sttile.com.tw/portal_c1_cnt_page.php?button_num=c1&chbib_buy_look=&cnt_id=775317&folder_id=76775&owner_num=c1_23837>)

The installed subway wall has a thin joint and a soft roll into the glossy face. Round the bevel transition and let each tile catch a slightly different reflection.

<img src="white-subway-tiles/compare.webp" width="720" alt="White Subway Tiles — original left, study right">


<a name="study-35"></a>

## 35 · Polished Gray Granite

[Comparison](polished-gray-granite/compare.webp) · [Study](polished-gray-granite/material.matdesk) · [Original](../materials/stone/polished-gray-granite/material.matdesk) · [Reference](<https://gbunited.pl/pasy/g603/pasy-2cm-3cm-poler/>)

The granite slab shows dark mica clumps against interlocking gray grains. Darken the body, break up the biotite and leave the polished plane almost level.

<img src="polished-gray-granite/compare.webp" width="720" alt="Polished Gray Granite — original left, study right">


<a name="study-36"></a>

## 36 · Steel Diamond Plate

[Comparison](steel-diamond-plate/compare.webp) · [Study](steel-diamond-plate/material.matdesk) · [Original](../materials/metal/steel-diamond-plate/material.matdesk) · [Reference](<https://www.stockcarsteel.com/Hot-Rolled-Steel-Floor-Plate-Diamond-Tread>)

The pressed diamonds taper into rounded ends. Ease the shoulders, soften the worn plateau and concentrate abrasion on the raised metal.

<img src="steel-diamond-plate/compare.webp" width="720" alt="Steel Diamond Plate — original left, study right">


<a name="study-37"></a>

## 37 · Bamboo Slat Mat

[Comparison](bamboo-slat-mat/compare.webp) · [Study](bamboo-slat-mat/material.matdesk) · [Original](../materials/organic/bamboo-slat-mat/material.matdesk) · [Reference](<https://shop.homu.ch/en/produkte/kitchen-17/tabletop-41/placemat-bamboo-light-362?d=2&p=0>)

The mat has pale narrow bamboo rods with dark binding cord. Accentuate longitudinal fibers, vary the sheen across the rod and reveal the individual cord plies.

<img src="bamboo-slat-mat/compare.webp" width="720" alt="Bamboo Slat Mat — original left, study right">


<a name="study-38"></a>

## 38 · Woven Wire Mesh

[Comparison](woven-wire-mesh/compare.webp) · [Study](woven-wire-mesh/material.matdesk) · [Original](../materials/metal/woven-wire-mesh/material.matdesk) · [Reference](<https://siatkitkane.com.pl/siatka-tkana-nierdzewna-aisi-304-oczko-4mm-drut-12mm-format-14x100cm.html>)

Drawn wire catches an elongated highlight that changes direction at each crossing. Set local anisotropy from the upper wire and retain true openings.

<img src="woven-wire-mesh/compare.webp" width="720" alt="Woven Wire Mesh — original left, study right">


<a name="study-39"></a>

## 39 · White Marble

[Comparison](polished-white-marble/compare.webp) · [Study](polished-white-marble/material.matdesk) · [Original](../materials/stone/polished-white-marble/material.matdesk) · [Reference](<https://www.natursteinhandel.biz/bianco-carrara-c>)

The slab has a fine branching network fading into pale milky fields. Retain quiet white areas between the veins and vary the breadth of their diffuse edges.

<img src="polished-white-marble/compare.webp" width="720" alt="White Marble — original left, study right">


<a name="study-40"></a>

## 40 · Black Powder Coat

[Comparison](black-powder-coat/compare.webp) · [Study](black-powder-coat/material.matdesk) · [Original](../materials/metal/black-powder-coat/material.matdesk) · [Reference](<https://www.hsinda-powdercoating.com/sale-38154904-low-gloss-black-color-ral-9005-matt-texture-powder-coating.html>)

The powder sample has fused low wrinkles of different diameters under a soft highlight. Let local melt flow broaden the grains and spread the gloss response.

<img src="black-powder-coat/compare.webp" width="720" alt="Black Powder Coat — original left, study right">


<a name="study-41"></a>

## 41 · Terracotta Floor Tiles

[Comparison](terracotta-floor-tiles/compare.webp) · [Study](terracotta-floor-tiles/material.matdesk) · [Original](../materials/ceramic/terracotta-floor-tiles/material.matdesk) · [Reference](<https://www.anticuable.com/products/suelo-de-barro-antiguo-20-x-20-cm-1>)

The clay samples range from orange edges to cooler fired patches. Separate kiln tones by tile and keep the pale dusty bloom away from polished traffic zones.

<img src="terracotta-floor-tiles/compare.webp" width="720" alt="Terracotta Floor Tiles — original left, study right">


<a name="study-42"></a>

## 42 · Gray Wool Felt

[Comparison](gray-wool-felt/compare.webp) · [Study](gray-wool-felt/material.matdesk) · [Original](../materials/fabric/gray-wool-felt/material.matdesk) · [Reference](<https://kontakt-sa.pl/filce-i-tkaniny/4178-filc-techniczny-uszczelkowy-3mm-x-1800mm-szary.html>)

Pressed wool shows contrasting short fibers within a dense web and a few longer guard hairs. Increase heathering and let only those loose fibers lift above the mat.

<img src="gray-wool-felt/compare.webp" width="720" alt="Gray Wool Felt — original left, study right">


<a name="study-43"></a>

## 43 · Concrete Block Wall

[Comparison](concrete-block-wall/compare.webp) · [Study](concrete-block-wall/material.matdesk) · [Original](../materials/masonry/concrete-block-wall/material.matdesk) · [Reference](<https://www.renovationettravaux.fr/prix-mur-parpaing-m2>)

The masonry photo shows friable arrises, tonal changes between blocks and uneven mortar squeeze. Break the straight joint locally with cement grain and pick out chips.

<img src="concrete-block-wall/compare.webp" width="720" alt="Concrete Block Wall — original left, study right">


<a name="study-44"></a>

## 44 · Corrugated Metal

[Comparison](corrugated-metal/compare.webp) · [Study](corrugated-metal/material.matdesk) · [Original](../materials/metal/corrugated-metal/material.matdesk) · [Reference](<https://www.cqft.fr/produit/tole-ondulee-galvanisee/>)

The corrugated sheet shows zinc crystals across the ribs. Replace the perimeter fade with full-coverage warped cell IDs and soften the broad metallic glare.

<img src="corrugated-metal/compare.webp" width="720" alt="Corrugated Metal — original left, study right">

Even light · [Open comparison](corrugated-metal/even-plane.webp)

<img src="corrugated-metal/even-plane.webp" width="720" alt="Even light — original left, study right">

`matdesk --light even FILE --view plane 640 out.png 0 -38 1.25`


<a name="study-45"></a>

## 45 · Sandstone Pavers

[Comparison](sandstone-pavers/compare.webp) · [Study](sandstone-pavers/material.matdesk) · [Original](../materials/stone/sandstone-pavers/material.matdesk) · [Reference](<https://nustone.co.uk/product/rippon-buff-indian-sandstone-paving-slabs-sawn-honed-295x295>)

The reference pavement alternates honey, buff and cooler gray slabs. Separate quarry tones and let iron-rich seams enrich only selected bands. Keep a dry finish.

<img src="sandstone-pavers/compare.webp" width="720" alt="Sandstone Pavers — original left, study right">


<a name="study-46"></a>

## 46 · Orange Peel Paint

[Comparison](orange-peel-painted-wall/compare.webp) · [Study](orange-peel-painted-wall/material.matdesk) · [Original](../materials/plaster/orange-peel-painted-wall/material.matdesk) · [Reference](<https://diy.stackexchange.com/questions/130606/how-can-i-duplicate-this-paint-texture>)

The wall has small merged paint islands with broad shallow valleys. Vary droplet coalescence and soften their shoulders while keeping the pigment nearly uniform.

<img src="orange-peel-painted-wall/compare.webp" width="720" alt="Orange Peel Paint — original left, study right">


<a name="study-47"></a>

## 47 · Old Laid Paper

[Comparison](old-laid-paper/compare.webp) · [Study](old-laid-paper/material.matdesk) · [Original](../materials/paper/old-laid-paper/material.matdesk) · [Reference](<https://harvardartmuseums.org/article/understanding-paper-structures-watermarks-and-a-conservator-s-passion>)

Raking light reveals a deep chain impression and many finer, interrupted laid wires among compacted fibers. Vary compression along each impression and soften the foxing perimeter.

<img src="old-laid-paper/compare.webp" width="720" alt="Old Laid Paper — original left, study right">

Raking light · [Open comparison](old-laid-paper/front-plane.webp)

<img src="old-laid-paper/front-plane.webp" width="720" alt="Raking light — original left, study right">

`matdesk FILE --final 480 320 out.png shape=ground maps=1024 yaw=67 pitch=38 zoom=3.1 samples=12 sky=overcast sky_strength=.13 lamp=yaw:162,pitch:7,strength:3.6`


<a name="study-48"></a>

## 48 · Asphalt Roof Shingles

[Comparison](asphalt-roof-shingles/compare.webp) · [Study](asphalt-roof-shingles/material.matdesk) · [Original](../materials/roofing/asphalt-roof-shingles/material.matdesk) · [Reference](<https://www.roof-crafters.com/learn/gaf-royal-sovereign-3-tab-shingle-review-quality-performance>)

Roof courses have a slightly warm mineral blend and subtle value changes between tabs. Add uneven exposed asphalt along the lower cut while keeping the underlying slot and lap geometry.

<img src="asphalt-roof-shingles/compare.webp" width="720" alt="Asphalt Roof Shingles — original left, study right">


<a name="study-49"></a>

## 49 · Acoustic Ceiling Tiles

[Comparison](acoustic-ceiling-panels/compare.webp) · [Study](acoustic-ceiling-panels/material.matdesk) · [Original](../materials/ceiling/acoustic-ceiling-panels/material.matdesk) · [Reference](<https://ceiling-tiles.co.uk/armstrong-fine-fissured-1200mm-x-600mm>)

The macro sample shows dark irregular mineral openings among smaller pinholes. Break their circular outlines, grow short paired slits in porous areas and leave the smooth white grid untouched.

<img src="acoustic-ceiling-panels/compare.webp" width="720" alt="Acoustic Ceiling Tiles — original left, study right">
