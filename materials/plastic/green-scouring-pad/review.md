# Green Scouring Pad — V3 candidate
Original generic CC0 nonwoven green abrasive pad, visual surface only, no brand or product-performance claims.
Actual photographs observed before authorship:
- https://www.enchant-chao.com.tw/product-detail.php?Key=1095 (physical 3M green roll closeup: fine random crimped pale green filaments on dark interior)
- https://www.walmart.ca/en/ip/Cleaning-sponge-dishwashing-sponge-kitchen-sponge-double-sided-cleaning-sponge-stain-remover-scouring-sponge-20-pieces/0ZRF2YQ4G1TG (macro of green abrasive web edge and individual bent filaments, on foam; foam not represented here)
- https://www.aircraftspruce.com/catalog/cspages/scotchbrite09-05366.php (actual dark green open standalone pad photo)
- https://www.hardypackaging.co.nz/products/86-scotch-brite-pads (actual dark green rectangular scouring pad, hairy edge)
Technical basis:
- https://multimedia.3m.com/mws/media/2418554O?fn=scotch-brite-86-tds-205-heavy-duty-scouring-pad.pdf (manufacturer dark green nylon fibre, mineral, polymer resin; 158×224×12mm example)
- https://www.webstaurantstore.com/documents/specsheets/39986_specsheet.pdf (3M technical sheet, synthetic crimped fibers, open web, abrasive particles and bonding resin)
- https://patents.google.com/patent/US5363604A/en (representative nonwoven abrasive fiber diameter 25–250µm, finely divided abrasive particles ~45µm or finer in kitchen pad example)
40mm tile; visible 6.8–10mm projected sections of longer crimped synthetic filaments, widths ~58–74µm. 1050µm depth budget, actual 2048 relief 611.56µm. Multiple genuinely layered random fiber piles generated in graph, not regular cells, painted lines, grass, velvet or cotton fuzz. Fine abrasive plus resin contact region fields bound only to projected fibers; not a chemical recipe. Mean roughness .662, AO .784; dark underlying web fills deeper gaps. Actual thick pad photos do not show background through whole thickness; default opacity intentionally omitted rather than creating transparent holes. No volume geometry, border fray geometry, sponge backing, or actual abrasive/cleaning performance modeled. V1 projected sparse thin strands too long/spiky; V2 shorter denser crimped network and substantially reduced apparent relief. Practical 100×65×6mm pad shape uses native PBR maps on surface only and is diagnostic, not a mesh deliverable.
## V3 heightfield refinement
V2 appeared convincingly fibrous on ground and practical pad, but close native heightfield stretched deep openings into vertical membranes. V3 retains exactly the same layered web distribution, dye and grit while substantially reducing physical relief budget to 380µm and gently softening height transitions. This represents only projected top few fibre crossings rather than actual thick web volume. The deeper interior remains represented by darker fiber colors, not transparent holes or tall walls. Native and practical proofs re-rendered using actual V3 maps.


## Final independent review — 2027-01-02
Independent V3 **8.0/10 PASS** for material-only projected surface. True irregular crimped filament web and practical scale proof. Extreme macro still has broad flattened crossings/dark backing, no true open 3D tangle or frayed edge. Six deterministic maps, 512 max seam1.18182, 2K max1.1548. V3 reduced prior vertical stretching. Native surface only, not actual abrasive performance.
