import bpy, math
from pathlib import Path
from mathutils import Vector
from array import array
# Actual exported maps for a full 500mm leaded glass panel; nominal 5mm glass thickness and independently modeled flat rear. Diagnostic only. Generate maps: matdesk material.matdesk --pbr 2048 2048 maps
p=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
im=bpy.data.images.load(str(p/'maps/height.png'));im.colorspace_settings.name='Non-Color'
w,h=im.size;px=array('f',[0])*(w*h*4);im.pixels.foreach_get(px)
def height(u,v):
 ix=max(0,min(w-1,round(u*(w-1))));iy=max(0,min(h-1,round(v*(h-1))));return float(px[4*(iy*w+ix)])
N=384;size=.50;verts=[];faces=[]
for j in range(N+1):
 for i in range(N+1):
  u=i/N;v=j/N;x=(u-.5)*size+.0;z=.03+v*size
  y=-.0025-(height(u,v)-.25)*.0038
  verts.append((x,y,z))
for j in range(N):
 for i in range(N):
  k=j*(N+1)+i;faces.append((k,k+1,k+N+2,k+N+1))
# flat rear and closed edge faces
rear0=len(verts)
for j in range(N+1):
 for i in range(N+1):
  u=i/N;v=j/N;verts.append(((u-.5)*size+.0,.0025,.03+v*size))
for j in range(N):
 for i in range(N):
  k=rear0+j*(N+1)+i;faces.append((k,k+N+1,k+N+2,k+1))
front_faces=N*N
boundary=list(range(0,N+1))+[j*(N+1)+N for j in range(1,N+1)]+[N*(N+1)+i for i in range(N-1,-1,-1)]+[j*(N+1) for j in range(N-1,0,-1)]
for i,k in enumerate(boundary):
 k2=boundary[(i+1)%len(boundary)];faces.append((k,k+rear0,k2+rear0,k2))
mesh=bpy.data.meshes.new('Actual Matdesk height, optical panel');mesh.from_pydata(verts,[],faces);mesh.update()
glass=bpy.data.objects.new('Patterned glass',mesh);bpy.context.collection.objects.link(glass)
def glassmat(name,front):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;bs=n.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=(.98,.99,.985,1);bs.inputs['Transmission Weight'].default_value=1
 bs.inputs['IOR'].default_value=1.50;bs.inputs['Roughness'].default_value=.05
 if front:
  color=n.new('ShaderNodeTexImage');color.image=bpy.data.images.load(str(p/'maps/base_color.png'));l.new(color.outputs['Color'],bs.inputs['Base Color'])
  tex=n.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(p/'maps/roughness.png'));tex.image.colorspace_settings.name='Non-Color';l.new(tex.outputs['Color'],bs.inputs['Roughness'])
  for fname,inputname in [('transmission','Transmission Weight'),('metallic','Metallic')]:
   tx=n.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(str(p/('maps/'+fname+'.png')));tx.image.colorspace_settings.name='Non-Color';l.new(tx.outputs['Color'],bs.inputs[inputname])
 return m
mesh.materials.append(glassmat('Patterned front - actual roughness map',True));mesh.materials.append(glassmat('Clear rear and edges',False))
uv=mesh.uv_layers.new(name='UVMap')
for poly in mesh.polygons:
 poly.material_index=0 if poly.index<front_faces else 1
 poly.use_smooth=poly.index<front_faces
 for lidx in poly.loop_indices:
  v=mesh.vertices[mesh.loops[lidx].vertex_index].co
  uv.data[lidx].uv=((v.x/size+.5),((v.z-.03)/size))
# Colored geometric targets placed behind the pane and continuing to the uncovered area.
def mat(name,color):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);return m
def cube(name,loc,scale,material):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;o.data.materials.append(material);return o
white=mat('warm paper',(.67,.66,.62));black=mat('charcoal',(.05,.055,.06))
for j in range(22):
 for i in range(30):
  cube('checker tile',(-.36+i*.025,.16,.035+j*.024),(.025,.008,.024),white if (i+j)%2==0 else black)
for k,(x,z,col) in enumerate([(-.16,.17,(.48,.10,.065)),(-.06,.36,(.08,.30,.35)),(.07,.15,(.55,.39,.06)),(.17,.40,(.12,.32,.18))]):
 bpy.ops.mesh.primitive_uv_sphere_add(radius=.038,location=(x,.11,z));o=bpy.context.object;o.data.materials.append(mat(f'Colored target {k}',col));bpy.ops.object.shade_smooth()
cube('Studio floor',(0,0,-.011),(1.6,1.3,.02),mat('neutral ground',(.26,.27,.28)))
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(.07,-1.25,.36));cam=bpy.context.object;aim(cam,(.0,.036,.277));cam.data.type='ORTHO';cam.data.ortho_scale=.66;bpy.context.scene.camera=cam
for loc,energy,diam in [((-.35,-.50,.55),55,.45),((.38,-.15,.45),30,.33),((-.12,.42,.55),55,.5)]:
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=energy;o.data.shape='DISK';o.data.size=diam;aim(o,(0,.03,.27))
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=False;sc.cycles.max_bounces=8;sc.cycles.transmission_bounces=8;sc.world.color=(.12,.12,.12)
sc.render.resolution_x=896;sc.render.resolution_y=896;sc.render.resolution_percentage=100;sc.view_settings.view_transform='AgX';sc.render.image_settings.file_format='PNG';sc.render.filepath=str(p/'stained_pane_blender.png')
bpy.ops.render.render(write_still=True)
