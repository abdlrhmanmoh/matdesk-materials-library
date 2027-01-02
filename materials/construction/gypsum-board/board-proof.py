# Independent application preview using actual Matdesk face and exposed core maps.
# Simple sample geometry for verification only; not a mesh deliverable.
import bpy,pathlib,sys
from mathutils import Vector
root=pathlib.Path(__file__).resolve().parent
if '--' in sys.argv:root=pathlib.Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,folder):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
 for f,target,cs in [('base_color','Base Color','sRGB'),('roughness','Roughness','Non-Color')]:
  t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(root/folder/(f+'.png')),check_existing=True);t.image.colorspace_settings.name=cs;l.new(t.outputs['Color'],p.inputs[target])
 tex=n.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(root/folder/'normal.png'),check_existing=True);tex.image.colorspace_settings.name='Non-Color';nm=n.new('ShaderNodeNormalMap');l.new(tex.outputs['Color'],nm.inputs['Color']);l.new(nm.outputs['Normal'],p.inputs['Normal'])
 return m
paper=mat('Matdesk gypsum face paper','maps');core=mat('Matdesk exposed aerated gypsum','core-maps')
# 12.5 mm illustrative sample: thin facers surrounding substantially thicker core.
def slab(name,thick,z,m,x=0,y=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.name=name;o.dimensions=(.1,.1,thick);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
 uv=o.data.uv_layers.active
 for poly in o.data.polygons:
  top=abs(poly.normal.z)>.5
  for idx in poly.loop_indices:
   v=o.data.vertices[o.data.loops[idx].vertex_index].co
   uv.data[idx].uv=((v.x/.1+.5,v.y/.1+.5) if top else ((v.x if abs(poly.normal.y)>.5 else v.y)/.1+.5,v.z/.1+.5))
 b=o.modifiers.new('Tiny cut edge bevel','BEVEL');b.width=min(.00008,thick*.18);b.segments=2
for x,y,z in [(0,0,0),(.013,.008,.0125)]:
 slab('Paper bottom liner',.00030,z+.00015,paper,x,y);slab('Gypsum core',.01190,z+.00625,core,x,y);slab('Paper top liner',.00030,z+.01235,paper,x,y)
bpy.ops.mesh.primitive_plane_add(size=2);g=bpy.context.object;m=bpy.data.materials.new('Neutral backdrop');m.diffuse_color=(.07,.08,.09,1);g.data.materials.append(m)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(.16,-.24,.16));cam=bpy.context.object;aim(cam,(.007,.004,.013));cam.data.type='ORTHO';cam.data.ortho_scale=.175;bpy.context.scene.camera=cam
for loc,power,size in [((-.18,-.14,.23),4,.22),((.14,.18,.17),1.4,.15)]:
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;aim(o,(0,0,.01))
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.resolution_x=896;s.render.resolution_y=896;s.render.resolution_percentage=100;s.view_settings.view_transform='AgX';s.world.color=(.05,.05,.05);s.render.image_settings.file_format='PNG';s.render.filepath=str(root/'board-proof.png');bpy.ops.render.render(write_still=True)
