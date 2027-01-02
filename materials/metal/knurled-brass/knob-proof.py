# Generic material application preview only, not a mesh deliverable.
import bpy,math,pathlib,sys
from mathutils import Vector
root=pathlib.Path(__file__).resolve().parent
if '--' in sys.argv:root=pathlib.Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def material(name,maps):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
 if maps:
  for f,s,cs in [('base_color','Base Color','sRGB'),('roughness','Roughness','Non-Color'),('metallic','Metallic','Non-Color')]:
   t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(root/'maps'/(f+'.png')),check_existing=True);t.image.colorspace_settings.name=cs;l.new(t.outputs['Color'],p.inputs[s])
  t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(root/'maps'/'normal.png'),check_existing=True);t.image.colorspace_settings.name='Non-Color';nm=n.new('ShaderNodeNormalMap');l.new(t.outputs['Color'],nm.inputs['Color']);l.new(nm.outputs['Normal'],p.inputs['Normal'])
 else:
  p.inputs['Base Color'].default_value=(.78,.55,.24,1);p.inputs['Metallic'].default_value=1;p.inputs['Roughness'].default_value=.28
 return m
br=material('Matdesk native knurled brass PBR',True);plain=material('Plain brass collars',False)
# Three horizontal repeats match circumference 3*23.094mm, height 24mm = one vertical repeat.
R=.02309401077*3/(2*math.pi);H=.024;n=192
verts=[(R*math.cos(i*2*math.pi/n),R*math.sin(i*2*math.pi/n),z) for z in [.002,.002+H] for i in range(n)]
faces=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
mesh=bpy.data.meshes.new('Generic sample cylinder');mesh.from_pydata(verts,[],faces);mesh.update();o=bpy.data.objects.new('Applied knurl test',mesh);bpy.context.collection.objects.link(o);o.data.materials.append(br);o.data.materials.append(plain)
uv=mesh.uv_layers.new(name='Physical wrap')
for i,p in enumerate(mesh.polygons):
 if i<n:
  p.use_smooth=True
  coords=[(3*i/n,0),(3*(i+1)/n,0),(3*(i+1)/n,1),(3*i/n,1)]
  for k,j in enumerate(p.loop_indices):uv.data[j].uv=coords[k]
 else:p.material_index=1
for z in [.001,.027]:
 bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=R+.00012,depth=.002,location=(0,0,z));c=bpy.context.object;c.data.materials.append(plain);b=c.modifiers.new('Small polished edge','BEVEL');b.width=.00025;b.segments=3
 for p in c.data.polygons:p.use_smooth=abs(p.normal.z)<.5
bpy.ops.mesh.primitive_plane_add(size=.5);g=bpy.context.object;background=bpy.data.materials.new('Neutral backdrop');background.diffuse_color=(.07,.075,.08,1);g.data.materials.append(background)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(.042,-.065,.048));cam=bpy.context.object;aim(cam,(0,0,.014));cam.data.type='ORTHO';cam.data.ortho_scale=.043;cam.data.clip_start=.001;cam.data.clip_end=10;bpy.context.scene.camera=cam
for loc,power,size in [((-.035,-.032,.075),.42,.045),((.032,.014,.055),.32,.032),((.035,-.015,.015),.08,.025)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=size;aim(l,(0,0,.014))
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.resolution_x=896;s.render.resolution_y=896;s.render.resolution_percentage=100;s.view_settings.view_transform='AgX';s.world.color=(.04,.04,.04);s.render.image_settings.file_format='PNG';s.render.filepath=str(root/'knob-proof.png');bpy.ops.render.render(write_still=True)
