# Low-profile coin-stud rubber flooring — reference and visual review
Date 2027-01-01. Independent original procedural graph. Target: black molded low-profile stud flooring, not thick stud variants or a complete backing slab.

## Actual photo references inspected before authoring
- https://m.made-in-china.com/product/Coin-Design-Penny-Round-Rubber-Mat-Coin-Stud-Rubber-Floor-Sheet-for-Vans-2047862072.html — technical photograph specifies 25mm diameter, 0.5mm protrusion. Mat width and overall thickness are separate.
- https://www.diy.com/departments/rubber-flooring-matting-1-2m-x-5m-x-3mm-coin-workshop-garage-shed-van-non-slip/5059138034475_BQ.prd — close-up reveals rounded upper lips, broad flat coin faces, subtle texturing.
- https://www.reliantrubber.co.uk/product-page/coin-anti-slip-rubber-flooring — satin edge highlights, black carbon rubber, slightly pebbled microstructure.
- https://shop.toyota.co.za/products/pzn58j0007 — authentic rubber vehicle mat with embossed rounds and subtle micrograin.

No reference bitmap is copied or included. Procedural construction: 12 × 12 regular grid on 384mm tile; 32mm pitch, 25mm default diameter, 0.5mm default raised stud height, rounded lip, almost flat crown, subtle wear and scuff polishing, separate fine debris in low channels, all nonmetal.

## Review
Independent reviewer: **PASS 8.5/10** on revised v2, 2027-01-01. Inspected actual Matdesk native sphere/flat and physical-displacement path-traced close-up, 2x2 repeat, graph and QA. Independently consulted additional actual product photos at https://www.msisurfaces.com/rubber-floor-mats/rubber-mat-coin-pattern-39x394x4mm-roll/ and https://www.therange.co.uk/diy/flooring/carpets/heavy-duty-coin-pattern-flooring, and the photos at https://www.materialesriegos.com/WebRoot/StoreES3/Shops/64472737/MediaGallery/Nueva_carpeta1/suelo-de-goma-circulo.jpg.
Raking light shows credible molded raised discs, satin edges, micropebbles and subtle scuffs; material is intentionally mechanically regular. The 25mm/32mm spacing and low relief match measured reference. No visible hard seams. Nonblocking limitations: edge slightly sharper than heavy rounded-shoulder mat variants; default scuffs understated; lamp reflection causes light gray/brown highlights over black albedo. Use pathtraced ground as primary preview. Not a physical scan.

## QA
Six 2048² maps verified. All 512 outputs byte-identical on repeat. Seed alters five nonmetal maps; changing stud_height_mm from .5 to .3 changes height, normal and AO, leaves color and roughness intact as intended. Max numeric edge/internal difference ratio 1.388. See qa.json.
