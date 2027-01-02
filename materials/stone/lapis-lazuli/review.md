# Lapis Lazuli — polished natural lazurite-rich rock

Original procedural candidate intended CC0 upon independent acceptance. No specimen imagery or reference pixels sampled.

## Physical reference sources actually examined visually
* Zuhl Geological Collection, New Mexico State University, specimen 2158 Lapis Lazuli Small Slab polished and photographed with scale ruler: https://digitalcommons.nmsu.edu/zuhlcollection/1567/ (local ../zuhl.jpg). Deep blue/indigo host, very few pale thin mineral veins, glossy slab.
* Oxford Bodleian Libraries, grades of real lapis lazuli: https://www.bodleian.ox.ac.uk/about/libraries/our-work/conservation/exploring-ultramarine (local ../ox.jpg). Dense deep-blue fine mineral aggregate with small metallic pyrite clusters; lower grades have white-gray host.
* GIA Gems & Gemology Spring 2000, actual photographed specimens and graded slabs of Coquimbo lapis, page 8–9 of PDF: https://www.gia.edu/dam/migrated-assets/docs/doc1/Lapis-Lazuli-from-the-Coquimbo-Region-Chile.pdf (local ../gia-08.jpg, ../gia-09.jpg). Second-quality slab 19×11cm, third-quality 18×9cm, fourth-quality 21×13cm; high-quality dark saturated ultramarine with finely disseminated pyrite and minor calcite. Actual medium-quality slabs show variable granular lazurite, irregular calcite patches and minor bands.
* GIA official lapis description and actual polished gemstone/specimen photographs: https://www.gia.edu/lapis-lazuli-description-v1?limit=all (local ../gia-samples.jpg, ../gia-13990.jpg, ../gia-11840.jpg etc). Natural pyrite as very small brass-yellow glints/irregular mineral blebs and localized aggregates, white calcite on blue intergrowths and veins rather than uniform gold confetti.
* Smithsonian Blue Flame Lapis Lazuli collection context: https://naturalhistory.si.edu/explore/collections/geogallery/10026651 (supporting compositional metadata).

## Design and limitations
12cm seamless polished ornamental stone, predominantly rich blue lazurite with heterogeneous finer indigo/royal-ultramarine grain structure. Irregular sparse gray/white calcite-rich blebs and thin healed fractures; local pale-blue intergrowths. Three scales of tiny angular pyrite inclusions, mainly submillimeter with a few ~1–1.7mm sections, locally grouped rather than evenly painted glitter. Effective metallic output only at pyrite mask. Matrix and calcite are nonmetallic; golden pyrite color is effective conductor reflectance rather than a painted light highlight. Near-flush polished mineral cross section; no actual optical material spectral measurements or mineral chemical identification beyond reference-informed visual approximation. Tile represents selected moderately rich decorative stone, not exact historical specimen or geological assay. No mesh or bulk slab outline.
V1 pyrite was too large and confetti-like, V2 reduced pyrite size/increased local grouping but calcite too diffuse, V3 sharpens fragmented calcite-rich mineral interfaces and adds very fine spatially restricted pyrite clusters. 

V4 control-only correction makes zero pyrite exactly nonmetallic, including the finest pyrite population near calcite. Formula normalizes by original default .65. All six default 2048 maps and native preview are byte-identical with V3, verified individually; final physical render proofs rendered natively from those exact same exported map bytes are reused without change. 


## Final independent review — 2027-01-02
Independent V4 **8.4/10 PASS**. Native sphere, ground, detail and 2K crop compared to actual Oxford/GIA/Zuhl specimens. Some pyrite still more evenly spread than certain specimens, calcite margins slightly wispy. V4 fixed zero-pyrite controls, identical six default map bytes from V3; zero metallic max 0. 512 sparse metallic ratio1.77; 2K max1.306; at 2K metallic absolute wrap .731/1.389 levels versus p99=34, all maps below p99. No visible seam or engine defect.
