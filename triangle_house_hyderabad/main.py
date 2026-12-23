import bpy, os
from config import CFG,PROJECT
import architecture,structure,envelope,interiors,electrical,plumbing,hvac,landscape,presentation,ui
def build():
 bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
 for c in list(bpy.data.collections):
  if c.name!="Collection":
   try:bpy.data.collections.remove(c)
   except:pass
 for mod in (architecture,structure,envelope,interiors,electrical,plumbing,hvac,landscape,presentation):mod.build()
 scene=bpy.context.scene; scene.render.engine="CYCLES"; scene.cycles.samples=CFG["render"]["samples"]
 scene.render.resolution_x=CFG["render"]["x"]; scene.render.resolution_y=CFG["render"]["y"]
 scene.render.image_settings.file_format="PNG"; scene["project"]=PROJECT; scene["status"]="Concept only — not for construction"
 ui.register()
 for o in bpy.data.objects:o["base_z"]=o.location.z
 out=os.path.join(os.path.dirname(__file__),"output"); os.makedirs(out,exist_ok=True)
 bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,"triangle_house_hyderabad.blend"))
 try:bpy.ops.export_scene.gltf(filepath=os.path.join(out,"triangle_house_hyderabad.glb"),export_format="GLB")
 except Exception as e:print("GLB export unavailable:",e)
 print("Created concept model at",out)
if __name__=="__main__":build()
