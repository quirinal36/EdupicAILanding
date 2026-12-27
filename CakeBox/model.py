import bpy as b,os,math
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
sc.render.engine='CYCLES';sc.cycles.samples=10;sc.cycles.use_denoising=True
sc.render.resolution_x=1200;sc.render.resolution_y=1000;sc.render.resolution_percentage=100
sc.view_settings.view_transform='Standard';sc.view_settings.exposure=-1.32
world=b.data.worlds.new('Studio');world.use_nodes=True;sc.world=world;world.node_tree.nodes['Background'].inputs[0].default_value=(.68,.64,.59,1);world.node_tree.nodes['Background'].inputs[1].default_value=.48
def mat(n,c,file=None):
 m=b.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;bs=nt.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*c,1);bs.inputs['Roughness'].default_value=.73
 if file:
  tex=nt.nodes.new('ShaderNodeTexImage');tex.image=b.data.images.load(os.path.abspath(file));tex.extension='EXTEND';nt.links.new(tex.outputs[0],bs.inputs[0])
 return m
stock=mat('Board',(.98,.87,.69));wine=mat('Wine',(.29,.018,.04))
def part(n,w,h,z,lid):
 parent=b.data.objects.new(n,None);sc.collection.objects.link(parent);parent.location.z=z*.001
 top,side=[mat(n+k,(1,1,1),n+'-'+k+'.png') for k in ('top','side')]
 def panel(idx,dim,loc):
  b.ops.mesh.primitive_cube_add(size=1);o=b.context.object;o.name=n+str(idx);o.parent=parent;o.location=Vector(loc)*.001;o.dimensions=Vector(dim)*.001;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
  if idx>=0:o.rotation_euler.z=idx*math.pi/2
  o.data.materials.append(wine if lid and idx>=0 else stock);o.data.materials.append(side if idx>=0 else top)
  for f in o.data.polygons:
   if (idx>=0 and f.normal.y<-.9) or (idx<0 and f.normal.z*(1 if lid else -1)>.9):
    f.material_index=1
    for i in f.loop_indices:
     x,y,v=o.data.vertices[o.data.loops[i].vertex_index].co*1000
     o.data.uv_layers.active.data[i].uv=(.5+x/dim[0],.5+(v/h if idx>=0 else y/w*(1 if lid else -1)))
  bevel=o.modifiers.new('Paper edge','BEVEL');bevel.width=.00024;bevel.segments=3
 panel(-1,(w,w,.6),(0,0,h-.3 if lid else .3))
 r=w/2-.3
 for i,(x,y) in enumerate([(0,-r),(r,0),(0,r),(-r,0)]):panel(i,(w-(1.2 if i%2 else 0),.6,h-.6),(x,y,h/2+(-.3 if lid else .3)))
 return parent
base=part('base',200,150,0,False);lid=part('lid',204,55,96,True)
b.ops.object.select_all(action='SELECT')
b.ops.export_scene.gltf(filepath=os.path.abspath('Hanbit.glb'),export_format='GLB',use_selection=True,export_apply=True)
b.ops.mesh.primitive_plane_add(size=20,location=(0,0,-.0001));b.context.object.data.materials.append(mat('Rose paper',(.69,.47,.40)))
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
for xyz,power,size in [((-.33,-.38,.65),9,.46),((.35,-.1,.43),3,.33),((.13,.35,.45),5,.24)]:
 b.ops.object.light_add(type='AREA',location=xyz);o=b.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;aim(o,(0,0,.07))
b.ops.object.camera_add(location=(.31,-.55,.54));cam=b.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.397;aim(cam,(0,0,.077))
b.ops.file.pack_all();sc.render.filepath='//closed.png';b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hanbit.blend'));b.ops.render.render(write_still=True)
lid.location.z=.22;cam.data.ortho_scale=.505;aim(cam,(0,0,.14));sc.render.filepath='//open.png';b.ops.render.render(write_still=True)

