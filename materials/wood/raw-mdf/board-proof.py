import bpy, pathlib, sys
from mathutils import Vector
root=pathlib.Path(__file__).resolve().parent
if '--' in sys.argv:root=pathlib.Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,folder):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
 for f,target,cs in [('base_color','Base Color','sRGB'),('roughness','Roughness','Non-Color')]:
  t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(root/folder/(f+'.png')),check_existing=True);t.image.colorspace_settings.name=cs;l.new(t.outputs['Color'],p.inputs[target])
 t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(root/folder/'normal.png'),check_existing=True);t.image.colorspace_settings.name='Non-Color';nm=n.new('ShaderNodeNormalMap');l.new(t.outputs['Color'],nm.inputs['Color']);l.new(nm.outputs['Normal'],p.inputs['Normal'])
 return m
face=mat('Matdesk MDF face','maps');edge=mat('Matdesk MDF edge=1','edge-maps')
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.009));ob=bpy.context.object;ob.dimensions=(.1,.1,.018);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);ob.data.materials.append(face);ob.data.materials.append(edge)
u=ob.data.uv_layers.active
for poly in ob.data.polygons:
 top=abs(poly.normal.z)>.5;poly.material_index=0 if top else 1
 for idx in poly.loop_indices:
  v=ob.data.vertices[ob.data.loops[idx].vertex_index].co
  u.data[idx].uv=((v.x/.1+.5,v.y/.1+.5) if top else ((v.x if abs(poly.normal.y)>.5 else v.y)/.1+.5,v.z/.1+.5))
b=ob.modifiers.new('Machined edge microbevel','BEVEL');b.width=.00015;b.segments=2
bpy.ops.mesh.primitive_plane_add(size=2);g=bpy.context.object;m=bpy.data.materials.new('Neutral dark backdrop');m.diffuse_color=(.035,.045,.055,1);g.data.materials.append(m)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(.155,-.21,.18));cam=bpy.context.object;aim(cam,(0,0,.009));cam.data.type='ORTHO';cam.data.ortho_scale=.163;bpy.context.scene.camera=cam
for loc,power,size in [((-.18,-.14,.26),4,.22),((.14,.18,.19),1.5,.16)]:
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;aim(o,(0,0,0))
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.resolution_x=896;s.render.resolution_y=896;s.render.resolution_percentage=100;s.view_settings.view_transform='AgX';s.world.color=(.05,.05,.05);s.render.image_settings.file_format='PNG';s.render.filepath=str(root/'board-proof.png');bpy.ops.render.render(write_still=True)
