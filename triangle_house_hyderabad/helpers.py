import bpy, math
from mathutils import Vector
def coll(name):
 c=bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c); return c
def mat(name,color,rough=.7,metal=0):
 m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 bs=m.node_tree.nodes.get("Principled BSDF")
 if bs: bs.inputs["Base Color"].default_value=(*color,1); bs.inputs["Roughness"].default_value=rough; bs.inputs["Metallic"].default_value=metal
 return m
def put(o,c):
 for old in list(o.users_collection): old.objects.unlink(o)
 c.objects.link(o); return o
def box(name,loc,dim,ma,c,bevel=.01):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=dim
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if ma:o.data.materials.append(ma)
 if bevel:
  b=o.modifiers.new("Edge softening","BEVEL"); b.width=bevel; b.segments=2
 return put(o,c)
def cyl(name,loc,r,depth,ma,c):
 bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=r,depth=depth,location=loc); o=bpy.context.object; o.name=name
 if ma:o.data.materials.append(ma)
 return put(o,c)
def route(name,pts,r,ma,c):
 cu=bpy.data.curves.new(name,"CURVE"); cu.dimensions="3D"; cu.bevel_depth=r; cu.bevel_resolution=3
 s=cu.splines.new("POLY"); s.points.add(len(pts)-1)
 for p,co in zip(s.points,pts):p.co=(*co,1)
 o=bpy.data.objects.new(name,cu); c.objects.link(o)
 if ma:o.data.materials.append(ma)
 return o
def wall(name,a,b,h,t,ma,c):
 dx,dy=b[0]-a[0],b[1]-a[1]; length=math.hypot(dx,dy)
 o=box(name,((a[0]+b[0])/2,(a[1]+b[1])/2,h/2),(length,t,h),ma,c)
 o.rotation_euler[2]=math.atan2(dy,dx); return o
