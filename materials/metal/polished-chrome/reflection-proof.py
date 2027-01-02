# Independent application proof: ordinary real scene geometry and Matdesk exported maps.
# No reflection is baked in the procedural graph.
import bpy,pathlib,sys,math
from mathutils import Vector
root=pathlib.Path(__file__).resolve().parent
if '--' in sys.argv:root=pathlib.Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,folder):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
 for f,target,cs in [('base_color','Base Color','sRGB'),('roughness','Roughness','Non-Color'),('metallic','Metallic','Non-Color')]:
  t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(root/folder/(f+'.png')),check_existing=True);t.image.colorspace_settings.name=cs;l.new(t.outputs['Color'],p.inputs[target])
 tex=n.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(root/folder/'normal.png'),check_existing=True);tex.image.colorspace_settings.name='Non-Color';nm=n.new('ShaderNodeNormalMap');l.new(tex.outputs['Color'],nm.inputs['Color']);l.new(nm.outputs['Normal'],p.inputs['Normal'])
 return m
for x,folder,name in [(-.045,'maps','Default wear .22'),(.045,'worn-maps','Wear .82')]:
 bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=.037,location=(x,0,.037));o=bpy.context.object;o.name=name;o.data.materials.append(mat(name,folder))
 for p in o.data.polygons:p.use_smooth=True
 for uv in o.data.uv_layers.active.data:uv.uv=(uv.uv.x*1.94,uv.uv.y*.97)
bpy.ops.mesh.primitive_plane_add(size=2);o=bpy.context.object;m=bpy.data.materials.new('Dark grey stage');m.diffuse_color=(.06,.065,.075,1);o.data.materials.append(m)
# A checker light card physically behind the camera: reflected by the spheres, never baked.
def panel(center,w,h,cols,rows):
 m=bpy.data.materials.new('Reflection check chart');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();out=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');tex=n.new('ShaderNodeTexChecker');coord=n.new('ShaderNodeTexCoord');mapping=n.new('ShaderNodeMapping');mapping.inputs['Scale'].default_value=(cols,rows,1);tex.inputs['Scale'].default_value=1;tex.inputs['Color1'].default_value=(.012,.012,.012,1);tex.inputs['Color2'].default_value=(.82,.82,.82,1);e.inputs['Strength'].default_value=1.6;l.new(coord.outputs['UV'],mapping.inputs['Vector']);l.new(mapping.outputs['Vector'],tex.inputs['Vector']);l.new(tex.outputs['Color'],e.inputs['Color']);l.new(e.outputs[0],out.inputs['Surface'])
 bpy.ops.mesh.primitive_plane_add(size=1,location=center,rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(w,h,1);o.data.materials.append(m)
panel((0,-.26,.13),.36,.22,12,7)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(0,-.19,.12));cam=bpy.context.object;aim(cam,(0,0,.037));cam.data.type='ORTHO';cam.data.ortho_scale=.192;bpy.context.scene.camera=cam
for loc,power,sx,sy in [((-.14,-.06,.20),3.1,.08,.18),((.16,.09,.18),2.2,.07,.16)]:
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.shape='RECTANGLE';o.data.size=sx;o.data.size_y=sy;aim(o,(0,0,.037))
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=48;sc.cycles.use_denoising=False;sc.render.resolution_x=1152;sc.render.resolution_y=768;sc.render.resolution_percentage=100;sc.view_settings.view_transform='AgX';sc.world.color=(.06,.06,.06);sc.render.image_settings.file_format='PNG';sc.render.filepath=str(root/'reflection-proof.png');bpy.ops.render.render(write_still=True)
