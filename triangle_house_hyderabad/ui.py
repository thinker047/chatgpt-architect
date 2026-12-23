import bpy
SYSTEMS=["01_ARCHITECTURE","02_STRUCTURE","03_ENVELOPE","04_INTERIORS","05_ELECTRICAL","06_PLUMBING_DRAINAGE","07_HVAC_VENTILATION","08_LANDSCAPE","09_PRESENTATION"]
def visible(name,on):
 c=bpy.data.collections.get(name)
 if c:c.hide_viewport=not on; c.hide_render=not on
class TH_PT_explorer(bpy.types.Panel):
 bl_label="Triangle House Explorer"; bl_idname="TH_PT_explorer"; bl_space_type="VIEW_3D"; bl_region_type="UI"; bl_category="Triangle House"
 def draw(self,ctx):
  l=self.layout
  for name in SYSTEMS:
   r=l.row(align=True); r.operator("th.show",text=name).system=name; r.operator("th.hide",text="Hide").system=name
  l.operator("th.all",text="Show all"); l.operator("th.cut",text="Interior cutaway"); l.operator("th.explode",text="Exploded systems"); l.operator("th.reset",text="Reset transforms"); l.operator("th.orbit",text="Play 360 orbit")
class TH_OT_show(bpy.types.Operator):
 bl_idname="th.show"; bl_label="Show"; system:bpy.props.StringProperty()
 def execute(self,c):visible(self.system,True);return {'FINISHED'}
class TH_OT_hide(bpy.types.Operator):
 bl_idname="th.hide"; bl_label="Hide"; system:bpy.props.StringProperty()
 def execute(self,c):visible(self.system,False);return {'FINISHED'}
class TH_OT_all(bpy.types.Operator):
 bl_idname="th.all"; bl_label="Show all"
 def execute(self,c):
  for s in SYSTEMS:visible(s,True)
  return {'FINISHED'}
class TH_OT_cut(bpy.types.Operator):
 bl_idname="th.cut"; bl_label="Cutaway"
 def execute(self,c):
  for s in SYSTEMS:visible(s,True)
  o=bpy.data.objects.get("ROOF_MASS_HIDE_FOR_CUTAWAY")
  if o:o.hide_set(True)
  return {'FINISHED'}
class TH_OT_explode(bpy.types.Operator):
 bl_idname="th.explode"; bl_label="Exploded"
 def execute(self,c):
  offsets={"02_STRUCTURE":-.8,"03_ENVELOPE":1.0,"05_ELECTRICAL":1.6,"06_PLUMBING_DRAINAGE":-1.4,"07_HVAC_VENTILATION":2.0}
  for key,off in offsets.items():
   col=bpy.data.collections.get(key)
   if col:
    for o in col.objects:o.location.z+=off
  return {'FINISHED'}
class TH_OT_reset(bpy.types.Operator):
 bl_idname="th.reset"; bl_label="Reset"
 def execute(self,c):
  for o in bpy.data.objects:
   if "base_z" in o:o.location.z=o["base_z"]
  return {'FINISHED'}
class TH_OT_orbit(bpy.types.Operator):
 bl_idname="th.orbit"; bl_label="Orbit"
 def execute(self,c):c.scene.frame_set(1);bpy.ops.screen.animation_play();return {'FINISHED'}
CLASSES=(TH_PT_explorer,TH_OT_show,TH_OT_hide,TH_OT_all,TH_OT_cut,TH_OT_explode,TH_OT_reset,TH_OT_orbit)
def register():
 for cls in CLASSES:
  try:bpy.utils.register_class(cls)
  except:pass
