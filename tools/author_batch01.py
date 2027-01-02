"""Original procedural recipes; no external textures or borrowed example graphs."""
from pathlib import Path
import json
R=Path(__file__).resolve().parent.parent
catalog=[]
def material(slug, title, cat, description, width, depth, args, body):
    d=R/'materials'/cat/slug
    d.mkdir(parents=True,exist_ok=True)
    name=''.join(x.title() for x in slug.split('-'))
    graph=f'# {title}: {description}\nmatdesk 1\ngraph {name}(\n  seed: int = 17 "Variation",\n  {args.strip()}\n)\nsurface(width={width},height={width},depth={depth})\n{body.strip()}\nout normal = normal(height,$surface.scale,filter=sobel)\nout ao = occlusion(height,.018,$surface.scale)\n'
    (d/'material.matdesk').write_text(graph)
    meta=dict(id=slug,name=title,category=cat,description=description,license='CC0-1.0',engine='matdesk 0.7.0',physical_size_m=[width,width],depth_m=depth,graph='material.matdesk',preview='preview.webp',tags=[cat,'procedural','tileable','pbr'])
    (d/'material.json').write_text(json.dumps(meta,indent=2)+'\n')
    catalog.append(dict(**meta,path=str(d.relative_to(R))))
material('hammered-bronze','Hammered Bronze','metal','Overlapping hand-planished dents, fine abrasion and darker recesses in warm bronze.',.35,.002,'''
  hammer: number 0..1 = .66 "Hammer depth",
  tarnish: number 0..1 = .34 "Oxide on the surface",
  metal: color = srgb(181,132,72) "Bronze"
''','''
a = fractal($seed,12,octaves=4)
b = fractal($seed+1,19,octaves=4)
d = voronoi($seed+2,20,jitter=.85,output=near) | warp(a-.5,b-.5,.019)
dimples = 1-smoothstep(d,.06,.71)
tool = fractal($seed+5,120,octaves=4)
abrasion = @Scratches(seed=$seed+6,count=170,length=.1,spread=360,deep=.3)
oxide = smoothstep(fractal($seed+9,5,octaves=5)*.72+dimples*.28,.43,.64)*$tarnish
out height = clamp(.72-dimples*.46*$hammer+(tool-.5)*.023-abrasion*.02,0,1)
out base_color = blend(blend(metal,srgb(224,193,132),clamp((1-dimples)*.28+abrasion*.13,0,1)),srgb(70,49,27),oxide)
out roughness = clamp(.31+oxide*.5+(tool-.5)*.12+abrasion*.11,.08,.95)
out metallic = 1-oxide*.75
''')
material('verdigris-copper','Verdigris Copper','metal','Layered blue-green carbonate patina with surviving warm sheet copper and powdery crust.',.8,.0018,'''
  oxidation: number 0..1 = .68 "Coverage of verdigris",
  crystal: number 0..1 = .6 "Mineral granularity",
  copper: color = srgb(198,117,72) "Exposed copper"
''','''
cloud = fractal($seed,4,octaves=7,roughness=.65)
speck = fractal($seed+2,58,octaves=5,style=billow)
mask = smoothstep(cloud*.72+speck*.28+( $oxidation-.5 )*.7,.39,.57)
powder = voronoi($seed+3,125,output=shade)*.35+fractal($seed+4,99,octaves=5)*.65
dark = gradient_stops(cloud*.6+powder*.4,.18,srgb(33,59,43),.43,srgb(51,114,99),.66,srgb(88,161,141),.87,srgb(166,200,174))
fleck = smoothstep(powder,.56,.78)*mask
out height = clamp(.34+mask*.26+mask*(powder-.5)*$crystal*.38+(speck-.5)*.03,0,1)
out base_color = blend(blend(copper,srgb(82,56,35),cloud*.42),blend(dark,srgb(182,211,180),fleck*.5),mask)
out roughness = blend(.31+speck*.13,.71+powder*.23,mask)
out metallic = 1-mask
''')
material('honed-travertine','Honed Travertine','stone','Cut cream limestone with irregular horizontal sediment and elongated open pores.',1.15,.004,'''
  pores: number 0..1 = .68 "Open vugs",
  strata: number 0..1 = .58 "Sedimentary bands",
  stone: color = srgb(207,184,150) "Warm limestone"
''','''
w = fractal($seed,4,5,octaves=4)
layers = fractal($seed+1,3,43,octaves=6) | warp(w-.5,w-.5,.045)
fine = fractal($seed+2,105,octaves=5)
p = voronoi($seed+3,19,83,output=near)
cluster = smoothstep(layers*.6+w*.4,.38,.75)
vug = (1-smoothstep(p+fine*.09,.07,.24))*smoothstep(cluster*$pores,.16,.40)
out height = clamp(.71+($strata*(layers-.5))*.13+(fine-.5)*.025-vug*.59,0,1)
tone = blend(blend(stone,srgb(157,135,112),smoothstep(layers,.25,.65)*$strata*.6),srgb(236,220,192),smoothstep(w,.46,.75)*.4)
out base_color = blend(tone,srgb(104,82,56),vug*.84)
out roughness = clamp(.45+vug*.44+(fine-.5)*.13,.25,.96)
out metallic = 0
''')
material('salt-eroded-sandstone','Salt-Eroded Sandstone','stone','Honeycomb tafoni cavities, dry quartz grains and pale salt deposits on ochre sandstone.',.9,.027,'''
  erosion: number 0..1 = .77 "Cavity depth",
  scale_buildup: number 0..1 = .45 "Salt crust",
  sand: color = srgb(189,142,83) "Sandstone"
''','''
a = fractal($seed,7,octaves=6)
b = fractal($seed+1,9,octaves=5)
r = voronoi($seed+2,13,output=near) | warp(a-.5,b-.5,.065)
cell = voronoi($seed+2,13,output=shade) | warp(a-.5,b-.5,.065)
grit = fractal($seed+3,195,octaves=4,roughness=.75)
hole = (1-smoothstep(r+grit*.08,.06,.37))*smoothstep(cell,.08,.65)
rind = smoothstep(hole,.06,.22)*(1-smoothstep(hole,.28,.64))
salt = rind*smoothstep(b+grit*.25,.37,.77)*$scale_buildup
out height = clamp(.69-hole*$erosion*.77+(grit-.5)*.07+(a-.5)*.14+salt*.08,0,1)
body = blend(sand,srgb(224,192,136),a*.46+grit*.17)
out base_color = blend(blend(body,srgb(115,84,52),hole*.6),srgb(230,225,205),salt*.88)
out roughness = clamp(.83+(grit-.5)*.15+salt*.1,.65,1)
out metallic = 0
''')
material('fish-scale-ceramic','Fish Scale Ceramic','ceramic','Overlapping scalloped ceramic relief with a porcelain glaze that pools at the edge.',.75,.009,'''
  glaze: color = srgb(44,120,108) "Glaze",
  pooling: number 0..1 = .7 "Glaze pooling",
  irregular: number 0..1 = .35 "Kiln irregularity"
''','''
vv = fract(v()+.037)
row = floor(vv*8)
x = fract(u()*6+modulo(row,2)*.5)-.5
y = fract(vv*8)
d = sqrt(x*x+(y-.13)*(y-.13)*.55)
rim = abs(d-.49)
n = fractal($seed,16,octaves=5)
micro = fractal($seed+3,160,octaves=3)
joint = 1-smoothstep(rim+(n-.5)*.014*$irregular,.007,.025)
q = clamp(d/.5,0,1)
bulge = 4*q*(1-q)
shade = random(modulo(floor(u()*6+modulo(row,2)*.5),6),row,$seed)
out height = clamp(.62+bulge*.19-joint*.54+(n-.5)*.05*$irregular+(micro-.5)*.016,0,1)
coat = blend(glaze,srgb(10,38,43),joint*.75*$pooling+shade*.17)
out base_color = blend(coat,srgb(145,128,103),joint*joint*.74)
out roughness = blend(.14+(1-bulge)*.09+micro*.07,.82,joint*.72)
out metallic = 0
''')
material('basalt-hex-setts','Basalt Hex Setts','masonry','Dark hexagonal volcanic pavers with porous faces and sand-filled joints.',1.8,.022,'''
  joints: number .01...2 = .065 "Joint width",
  chips: number 0..1 = .48 "Edge fragmentation",
  basalt: color = srgb(69,77,78) "Basalt"
''','''
p = @Hexagons(columns=9,pairs=5,joint=$joints)
cloud = fractal($seed,18,octaves=5)
grain = fractal($seed+2,176,octaves=4,roughness=.75)
edge = p.edge+(cloud-.5)*.055*$chips
face = smoothstep(edge,-.006,.022)
bevel = smoothstep(edge,-.006,.095)
vesicle = (1-smoothstep(voronoi($seed+4,97,output=near),.04,.19))*smoothstep(voronoi($seed+4,97,output=shade),.63,.92)
tone = random(p.id,0,$seed)
out height = blend(.14+grain*.1,.55+tone*.19+cloud*.08-vesicle*.22+grain*.04,bevel)
stone = blend(basalt,srgb(114,118,112),tone*.35+cloud*.24)
out base_color = blend(blend(srgb(106,94,75),srgb(144,133,107),grain),blend(stone,srgb(33,38,39),vesicle*.7),face)
out roughness = blend(.96,.74+grain*.17+vesicle*.08,face)
out metallic = 0
''')
material('cork-composite','Cork Composite','organic','Pressed tan cork granules with irregular dark boundaries and medium-sized pores.',.5,.004,'''
  compression: number 0..1 = .6 "Packing pressure",
  bark: color = srgb(178,125,65) "Cork",
  dark: color = srgb(79,52,29) "Cork boundary"
''','''
a = fractal($seed,42,octaves=5)
b = fractal($seed+1,37,octaves=5)
edge = voronoi($seed+2,54,output=border) | warp(a-.5,b-.5,.011)
id = voronoi($seed+2,54,output=shade) | warp(a-.5,b-.5,.011)
pore = fractal($seed+4,180,octaves=4,style=billow)
seam = 1-smoothstep(edge,.01,.06+$compression*.05)
grain = fractal($seed+5,98,octaves=4)
out height = clamp(.52+id*.16+(grain-.5)*.17-seam*.25*(1-$compression*.65)-pore*.08,0,1)
out base_color = blend(blend(bark,srgb(224,180,106),id*.46+grain*.12),dark,clamp(seam*.75+smoothstep(pore,.6,.83)*.35,0,1))
out roughness = clamp(.81+grain*.15+seam*.07,0,1)
out metallic = 0
''')
material('coarse-jute-sacking','Coarse Jute Sacking','fabric','Loose uneven plant-fiber warp and weft with dark holes and frayed microfibers.',.23,.0025,'''
  density: int 15..90 = 38 "Threads across",
  fuzz: number 0..1 = .7 "Hairiness",
  yarn: color = srgb(161,129,78) "Jute"
''','''
cloth = @Cloth(seed=$seed,repeats=$density,over=1,under=1,step=1,slub=.85,fuzz=$fuzz)
wx = abs(fract(u()*$density)-.5)
wy = abs(fract(v()*$density)-.5)
b = fractal($seed+2,32,octaves=5)
hole = smoothstep(min(wx,wy)+(b-.5)*.07,.31,.43)
fine = fractal($seed+3,175,octaves=4)
out height = clamp(cloth.height*.92-hole*.47+(fine-.5)*.025,0,1)
thread = blend(yarn,srgb(209,179,115),cloth.tone*.55+cloth.fiber*.12)
out base_color = blend(thread,srgb(45,35,20),hole*.87)
out roughness = clamp(.86+(cloth.fiber-.5)*.13+hole*.09,.65,1)
out metallic = 0
''')
material('recycled-paper-pulp','Recycled Paper Pulp','paper','Unglazed recycled paper with subtle crosslaid fiber and small dark inclusions.',.31,.0006,'''
  inclusions: number 0..1 = .5 "Recycled fragments",
  fiber_strength: number 0..1 = .7 "Surface fiber",
  paper: color = srgb(202,193,174) "Pulp"
''','''
a = fractal($seed,7,octaves=5)
fiber = fractal($seed+1,112,19,octaves=5)
cross = fractal($seed+2,21,111,octaves=5)
fleck = smoothstep(voronoi($seed+3,115,output=shade)*.55+fractal($seed+4,130,octaves=3)*.45,.77,.86)*$inclusions
grain = fractal($seed+5,184,octaves=4)
out height = clamp(.55+(fiber+cross-1)*.09*$fiber_strength+(grain-.5)*.03+fleck*.03,0,1)
out base_color = blend(blend(paper,srgb(233,225,209),a*.44),srgb(86,76,58),fleck*.84+(fiber+cross-1)*.09)
out roughness = clamp(.86+(grain-.5)*.13+fleck*.1,.72,1)
out metallic = 0
''')
material('coin-grip-rubber','Coin Grip Rubber','plastic','Molded industrial flooring with circular raised grips and scuffed rubber peaks.',.6,.004,'''
  coins: int 3..20 = 8 "Discs per side",
  wear: number 0..1 = .45 "Footfall wear",
  rubber: color = srgb(47,49,47) "Rubber"
''','''
x = fract(u()*$coins)-.5
y = fract(v()*$coins)-.5
d = sqrt(x*x+y*y)
disc = 1-smoothstep(d,.35,.41)
crown = 1-smoothstep(d,.04,.37)
noise_ = fractal($seed,87,octaves=5)
scuffs = @Scratches(seed=$seed+1,count=540,length=.11,spread=70,deep=.55)
path = smoothstep(fractal($seed+2,4,octaves=5),.3,.69)*$wear
out height = clamp(.18+disc*(.57+crown*.09-path*.10)+(noise_-.5)*.027-scuffs*disc*.03,0,1)
out base_color = blend(blend(rubber,srgb(89,91,83),path*.27+scuffs*.16),srgb(23,24,23),(1-disc)*.18)
out roughness = clamp(.72-path*.32*disc+noise_*.15+scuffs*.07,.22,.96)
out metallic = 0
''')
material('galvanized-spangle','Galvanized Spangle','metal','Metallic zinc coating with crystalline spangle facets and lightly rolled sheet texture.',.42,.0004,'''
  spangle: int 4..48 = 17 "Crystallite density",
  sheen: number 0..1 = .7 "Surface sheen",
  zinc: color = srgb(163,174,176) "Zinc"
''','''
a = fractal($seed,22,octaves=4)
d = voronoi($seed+2,$spangle,output=border) | warp(a-.5,0,.014)
id = voronoi($seed+2,$spangle,output=shade) | warp(a-.5,0,.014)
facet = voronoi($seed+2,$spangle,output=facet) | warp(a-.5,0,.014)
seam = 1-smoothstep(d,.008,.07)
roll = fractal($seed+3,8,182,octaves=5)
grain = fractal($seed+4,145,octaves=3)
out height = clamp(.55+(facet-.5)*.04-seam*.03+(roll-.5)*.012+(grain-.5)*.014,0,1)
out base_color = blend(blend(zinc,srgb(215,222,223),id*.5+facet*.13),srgb(105,114,119),seam*.31)
out roughness = clamp(.52-$sheen*.26+id*.16+roll*.12+seam*.14,.1,.85)
out metallic = 1
''')
material('coquina-limestone','Coquina Limestone','stone','Fossil-rich beach limestone with pale shell inclusions embedded in porous sandy matrix.',.65,.006,'''
  shell_amount: number 0..1 = .6 "Abundance of shell fragments",
  matrix: color = srgb(174,145,109) "Cemented sand",
  shell: color = srgb(229,214,187) "Calcareous fragments"
''','''
p = voronoi($seed,25,jitter=.9,output=near)
id = voronoi($seed,25,jitter=.9,output=shade)
a = fractal($seed+2,65,octaves=5)
shard = (1-smoothstep(abs(p-.22)+(a-.5)*.14,.015,.085))*smoothstep(a,.32,.62)
patch = smoothstep(id+.55*$shell_amount,.49,.66)
shells = shard*patch*smoothstep(fractal($seed+8,39,octaves=5),.27,.61)
sand = fractal($seed+4,185,octaves=5,roughness=.8)
void = (1-smoothstep(voronoi($seed+5,92,output=near),.04,.22))*(1-shells)
tone = fractal($seed+6,7,octaves=4)
out height = clamp(.56+shells*.22+(sand-.5)*.14-void*.30+(tone-.5)*.06,0,1)
out base_color = blend(blend(blend(matrix,srgb(209,183,139),sand*.38+tone*.2),srgb(103,84,58),void*.64),shell,shells*.91)
out roughness = blend(.84+sand*.11,.56+sand*.19,shells)
out metallic = 0
''')
(R/'catalog.json').write_text(json.dumps(catalog,indent=2)+'\n')
print(f'Authored {len(catalog)} independent recipes.')
